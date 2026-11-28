"""Reused serial-study accounting; no new guard framework."""
from pathlib import Path
import ctypes,hashlib,json,os,shutil,time
from research.ppo_close_comparison.io_publish import replace_with_retry
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
OUT=HERE/'run_memory_fixed'
DATA=ROOT/'data/processed/version4.11/BTC_USDT_multi_tf_train.parquet'
TRANSFORM=ROOT/'versions/version4.113_daily_ema_comparison/preflight/transform.parquet'
DATA_SHA='051955e23eaf7d4a441497e63defcef1d78ca127451380c11248c842786318cf'
TRANSFORM_SHA='9dffe2e308d8ef0bc78d33bc9ed20ed877b04de278057b33746de17746f65623'
BLOCKS=[(0,73133),(73325,93061),(93253,112989),(113181,132937)]
def expected_contract(folder):return sha(HERE/'manifest.json')
def check(condition, message):
    if not condition:
        raise RuntimeError(message)

def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for data in iter(lambda: f.read(1048576), b''):
            h.update(data)
    return h.hexdigest()

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def save(path, obj):
    def scalar(x):
        import numpy as np
        if isinstance(x, np.generic): return x.item()
        raise TypeError(type(x).__name__)
    path = Path(path)
    temp = path.with_suffix(path.suffix + '.tmp')
    temp.write_text(json.dumps(obj, indent=2, allow_nan=False, default=scalar) + '\n', encoding='utf-8')
    replace_with_retry(temp, path)

def resource_snapshot():
    import psutil
    class Performance(ctypes.Structure):
        _fields_ = [('cb', ctypes.c_ulong)] + [(x, ctypes.c_size_t) for x in
            ('CommitTotal', 'CommitLimit', 'CommitPeak', 'PhysicalTotal', 'PhysicalAvailable',
             'SystemCache', 'KernelTotal', 'KernelPaged', 'KernelNonpaged', 'PageSize')] + [
             (x, ctypes.c_ulong) for x in ('HandleCount', 'ProcessCount', 'ThreadCount')]
    p = Performance(); p.cb = ctypes.sizeof(p)
    check(ctypes.windll.psapi.GetPerformanceInfo(ctypes.byref(p), p.cb), 'Windows commit query')
    return dict(available=psutil.virtual_memory().available,
                commit_available=(p.CommitLimit-p.CommitTotal)*p.PageSize,
                disk_free=shutil.disk_usage(HERE).free)

def resource_check(pre=False, worker_pid=None):
    import psutil
    r = resource_snapshot(); floor = (6 if pre else 3)*2**30
    if worker_pid:
        m = psutil.Process(worker_pid).memory_info()
        r.update(worker_pid=worker_pid, worker_rss=m.rss, worker_private=getattr(m, 'private', m.rss))
    # Save the actual peak evidence before any guard can raise. Each observer
    # writes its own file, avoiding concurrent JSON writes by parent/child.
    if OUT.exists():
        with (OUT/f'resources_{os.getpid()}.jsonl').open('a', encoding='utf-8') as f:
            f.write(json.dumps(dict(r, timestamp=time.time(), preworker=pre))+'\n')
    check(r['available'] >= floor and r['commit_available'] >= floor, 'Host physical/commit resource floor: '+str(r))
    check(r['disk_free'] >= 6*2**30, 'Disk floor')
    # User removed per-process allocation caps; host availability remains checked.
    return r

def storage_check():
    size = sum(p.stat().st_size for p in HERE.rglob('*') if p.is_file())
    check(size <= 4*2**30, 'Study artifact cap')
    return size

class Clock:
    """Sequential handoff: parent never writes while a worker owns this clock."""
    def __init__(self, folder):
        self.folder = Path(folder); self.path = self.folder/'clock.json'
        self.state = read(self.path) if self.path.exists() else dict(active=0., cooling=0., since_cooling=0., tick=time.monotonic(), memory_wait=0.)
    def flush(self):
        now = time.monotonic(); dt = now-self.state['tick']
        check(dt >= 0, 'Monotonic clock continuity')
        self.state['active'] += dt; self.state['since_cooling'] += dt; self.state['tick'] = now
        save(self.path, self.state)
    def boundary(self):
        self.flush()
        if self.state['since_cooling'] >= 18000:
            start = time.monotonic()
            save(self.folder/'rest.json', dict(start_utc=time.time(), seconds=1200, complete=False))
            while time.monotonic()-start < 1200:
                time.sleep(min(30, 1200-(time.monotonic()-start)))
            elapsed = time.monotonic()-start
            self.state['cooling'] += elapsed; self.state['since_cooling'] = 0.; self.state['tick'] = time.monotonic()
            save(self.path, self.state)
            save(self.folder/'rest.json', dict(complete=True, cumulative_cooling=self.state['cooling']))
        resource_check(worker_pid=os.getpid()); storage_check()

def verify_manifest():
    manifest = read(HERE/'manifest.json')
    for path, digest in manifest['files'].items():
        check(sha(ROOT/path) == digest, 'Changed study source: '+path)
    for path, digest in manifest['runtime_files'].items():
        check(sha(path) == digest, 'Changed library source: '+path)
    return sha(HERE/'manifest.json')

def finish(folder, job, extra=None):
    folder = Path(folder)
    save(folder/'completion.json', dict(job=job, complete=True, manifest=sha(HERE/'manifest.json'),
         files={p.name: sha(p) for p in folder.iterdir() if p.is_file() and p.name not in ('stdout.log', 'completion.json', 'worker.json')}, **(extra or {})))

def verify_job(folder, job):
    r = read(Path(folder)/'completion.json')
    check(r['complete'] and r['job'] == job and r['manifest'] == expected_contract(folder), 'Job contract mismatch')
    for name, digest in r['files'].items():
        check(sha(Path(folder)/name) == digest, 'Job file changed: '+name)
    return r

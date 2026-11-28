"""Serial fresh workers with existing resource/cooling accounting, no retries."""
import argparse,os,subprocess,sys,time,traceback
from research.reward_alignment_execution import common as c,runner as r,adapter as a

def launch_contract():
    a.verify_sources();digest=c.verify_manifest()
    ready=c.read(c.HERE/'launch_ready.json')
    c.check(ready.get('ready') is True and ready.get('manifest')==digest
            and ready.get('data_sha256')==c.DATA_SHA and ready.get('transform_sha256')==c.TRANSFORM_SHA
            and ready.get('all_57_windows_contiguous') is True,'Missing or stale data/implementation readiness')
    return digest

def worker(index):
    launch_contract()
    import torch
    from research.reward_alignment_execution import study
    r.setup_device()
    c.check(type(index) is int and 0<=index<len(r.jobs()),'Registered worker index')
    job=r.jobs()[index];folder=c.OUT/'jobs'/f'{index:03d}'
    c.check(not (folder/'completion.json').exists(),'Completed unit cannot be rerun')
    with (folder/'started.json').open('x') as f:
        import json
        json.dump(dict(pid=os.getpid(),job=job,start=time.time()),f)
    clock=c.Clock(c.OUT);clock.boundary();data=study.load_data()
    if job['kind']=='fit':study.fit(data,job,folder,clock)
    else:study.evaluate(data,job,folder,clock)
    clock.flush();c.finish(folder,job)

def run():
    launch_contract()  # Before output creation, process launch or market reads.
    import psutil
    for p in psutil.process_iter(['pid','cmdline']):
        if p.pid!=os.getpid():
            cmd=' '.join(p.info['cmdline'] or [])
            if 'python' in cmd.lower() and 'research.reward_alignment_execution.controller' in cmd:
                raise RuntimeError('Study worker/controller already active')
    c.OUT.mkdir(exist_ok=False);(c.OUT/'jobs').mkdir()
    clock=c.Clock(c.OUT)
    # Preserve time/cooling already consumed by the CPU and CUDA attempts; no debt reset.
    origin=c.read(c.HERE/'memory_fix_origin.json')['carried_clock']
    for key in ('active','cooling','since_cooling','memory_wait'):clock.state[key]=origin[key]
    clock.flush()
    child=None
    try:
        for job in r.jobs():
            clock=c.Clock(c.OUT);clock.boundary();c.resource_check(pre=True)
            folder=c.OUT/'jobs'/f"{job['index']:03d}";folder.mkdir()
            c.save(c.OUT/'status.json',dict(state='running',job=job))
            print(f"JOB {job['index']+1}/{len(r.jobs())}: {job}",flush=True)
            clock.flush()
            with (folder/'stdout.log').open('w') as log:
                child=subprocess.Popen([sys.executable,'-B','-m','research.reward_alignment_execution.controller','worker',str(job['index'])],cwd=c.ROOT,stdout=log,stderr=subprocess.STDOUT)
                c.save(folder/'worker.json',dict(pid=child.pid,job=job,start=time.time()))
                log_position=0
                while child.poll() is None:
                    try:c.resource_check(worker_pid=child.pid)
                    except psutil.NoSuchProcess:
                        child.wait(timeout=5)
                    c.storage_check()
                    with (folder/'stdout.log').open(errors='replace') as live:
                        live.seek(log_position);chunk=live.read();log_position=live.tell()
                    if chunk:print(chunk,end='',flush=True)
                    time.sleep(5)
                with (folder/'stdout.log').open(errors='replace') as live:
                    live.seek(log_position);chunk=live.read()
                if chunk:print(chunk,end='',flush=True)
                c.check(child.returncode==0,'Worker failed: '+str(job['index']))
            c.verify_job(folder,job);child=None
        from research.reward_alignment_execution.study import readout
        readout();clock=c.Clock(c.OUT);clock.flush()
        c.save(c.OUT/'completion.json',dict(complete=True,manifest=c.sha(c.HERE/'manifest.json'),jobs={str(j['index']):c.sha(c.OUT/'jobs'/f"{j['index']:03d}"/'completion.json') for j in r.jobs()},result=c.sha(c.OUT/'result.json')))
        c.save(c.OUT/'status.json',dict(state='complete_pending_saved_verification'))
        print('ALL TRAINING AND EVALUATIONS COMPLETE. Saved-result verification pending.',flush=True)
    except BaseException as exc:
        if child is not None and child.poll() is None:
            child.terminate();child.wait(timeout=30)
        clock=c.Clock(c.OUT);clock.flush()
        c.save(c.OUT/'failure.json',dict(error=repr(exc),traceback=traceback.format_exc(),owned_worker_stopped=child is None or child.poll() is not None))
        c.save(c.OUT/'status.json',dict(state='failed',error=repr(exc)))
        raise

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('command',choices=['worker','run']);p.add_argument('index',nargs='?',type=int);args=p.parse_args()
    if args.command=='worker':worker(args.index)
    else:run()

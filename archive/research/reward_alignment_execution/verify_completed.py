"""Saved-only verification; no model imports, market replay or immutable writes."""
import ast
import hashlib
import json
import sys
import time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import psutil

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / 'run_memory_fixed'
DEST = HERE / 'final_readout'

def check(ok, message):
    if not ok:
        raise RuntimeError(message)

def read(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))

def sha(p):
    h = hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda: f.read(1024*1024), b''):
            h.update(b)
    return h.hexdigest()

def write(p, obj):
    Path(p).write_text(json.dumps(obj, indent=2, allow_nan=False)+'\n', encoding='utf-8')

def functions_from(path, names, namespace):
    tree = ast.parse(path.read_text(encoding='utf-8'))
    selected = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names]
    check({n.name for n in selected} == set(names), 'Missing pure functions')
    exec(compile(ast.Module(body=selected, type_ignores=[]), str(path), 'exec'), namespace)

def main():
    start = time.perf_counter()
    DEST.mkdir(exist_ok=True)
    check(not (DEST/'verification.json').exists(), 'Completed verifier already exists; reuse it')
    owned = []
    for p in psutil.process_iter(['pid','name']):
        if p.pid == psutil.Process().pid or 'python' not in (p.info['name'] or '').lower():
            continue
        try:
            cmd = p.cmdline()
            if any('research.reward_alignment_execution.controller' in x or
                   'research.reward_alignment_execution.launch' in x for x in cmd):
                owned.append(dict(pid=p.pid, cmd=cmd))
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    check(not owned, 'Owned training/controller still active')
    check(not (OUT/'failure.json').exists(), 'Run has failure receipt')
    digest = sha(HERE/'manifest.json')
    manifest = read(HERE/'manifest.json')
    for p,h in manifest['files'].items(): check(sha(ROOT/p)==h, 'Source changed: '+p)
    for p,h in manifest['runtime_files'].items(): check(sha(p)==h, 'Runtime source changed: '+p)
    for p,h in read(HERE/'source_pins.json').items(): check(sha(ROOT/p)==h, 'Parent source changed: '+p)
    inventories = {}
    for name in ['cpu_attempt_inventory.json','cuda_attempt_inventory.json','cuda2_inventory.json','cuda3_inventory.json','cuda4_inventory.json']:
        inv=read(HERE/name)
        for p,h in inv.items(): check(sha(ROOT/p)==h, 'Old failure changed: '+p)
        inventories[name]=len(inv)
    # Only the already consumed TRAIN bytes and its registered transform; no row decoding.
    sys.path.insert(0,str(ROOT))
    from research_access import require_access
    data=ROOT/'data/processed/version4.11/BTC_USDT_multi_tf_train.parquet'
    require_access(data,'development')
    check(sha(data)=='051955e23eaf7d4a441497e63defcef1d78ca127451380c11248c842786318cf','TRAIN identity')
    check(sha(ROOT/'versions/version4.113_daily_ema_comparison/preflight/transform.parquet')=='9dffe2e308d8ef0bc78d33bc9ed20ed877b04de278057b33746de17746f65623','Transform identity')

    cells=[(42,'D'),(42,'U'),(43,'U'),(43,'D'),(44,'D'),(44,'U')]
    ns=dict(CELLS=cells)
    functions_from(HERE/'runner.py',['jobs'],ns)
    jobs=ns['jobs']()
    comp=read(OUT/'completion.json')
    check(comp['complete'] and comp['manifest']==digest and comp['result']==sha(OUT/'result.json'),'Controller completion')
    check(set(comp['jobs'])=={str(j['index']) for j in jobs} and len(jobs)==102,'Job coverage')
    file_count=0
    def verify_job(folder,job):
        nonlocal file_count
        check(sha(folder/'completion.json')==comp['jobs'][str(job['index'])],'Job receipt hash')
        receipt=read(folder/'completion.json')
        check(receipt['complete'] and receipt['job']==job and receipt['manifest']==digest,'Job identity')
        for name,h in receipt['files'].items():
            check(sha(folder/name)==h,'Job artifact hash: '+str(folder/name));file_count+=1
        return receipt
    captured={}
    def capture(path,obj):
        check(Path(path)==OUT/'result.json','Unexpected readout output')
        captured['result']=obj
    c=SimpleNamespace(OUT=OUT,HERE=HERE,read=read,sha=sha,check=check,save=capture,verify_job=verify_job)
    r=SimpleNamespace(CELLS=cells,FIT_STEPS=1048576,jobs=lambda:jobs)
    pure=dict(np=np,c=c,r=r)
    functions_from(HERE/'study.py',['verify_episode','aggregate','classify','readout'],pure)
    pure['readout']()
    saved=read(OUT/'result.json')
    check(saved==captured['result'],'Saved readout not reproduced')

    fits=[]
    for job in jobs[:6]:
        folder=OUT/'jobs'/f"{job['index']:03d}"
        updates=[json.loads(x) for x in (folder/'updates.jsonl').read_text().splitlines()]
        check(len(updates)==64,'Update count')
        for i,u in enumerate(updates,1):
            check(u['updates']==i and u['steps']==i*16384 and u['transitions']==i*16384,'Update endpoint')
            check(u['adam']<=i*80 and not u['memory']['cudnn_enabled'],'Optimizer/backend')
        count=read(folder/'counts.json')
        for k in count:check(count[k]==updates[-1][k],'Final telemetry differs: '+k)
        fits.append(dict(seed=job['seed'],arm=job['arm'],**count,
            private_first_gib=updates[0]['memory']['private']/2**30,
            private_last_gib=updates[-1]['memory']['private']/2**30,
            private_peak_gib=max(x['memory']['private'] for x in updates)/2**30))
    rows={ast.literal_eval(k):v for k,v in saved['rows'].items()}
    seeds=[]
    for seed in (42,43,44):
        d=[rows[seed,'D',b,0,0] for b in (1,2,3)]
        u=[rows[seed,'U',b,0,0] for b in (1,2,3)]
        delta=[y['mean_log']-x['mean_log'] for x,y in zip(d,u)]
        dd=[y['drawdown']<=x['drawdown']+.01 for x,y in zip(d,u)]
        passed=sum(delta)/3>.0001 and sum(x>.0001 for x in delta)>=2 and all(dd)
        seeds.append(dict(seed=seed,D_net=sum(x['net'] for x in d),U_net=sum(x['net'] for x in u),
            block_log_deltas=delta,mean_log_delta=sum(delta)/3,improved_blocks=sum(x>.0001 for x in delta),dd_pass=all(dd),relative_pass=passed))
    check(all(f['eligible']>=4096 and f['occupied']>=4096 for f in fits),'Training support')
    check(all(rows[s,'U',b,0,0]['trades']>=30 for s in (42,43,44) for b in (1,2,3)),'Evaluation support')
    independent_gate='NO_CONSISTENT_DISCOUNT_IMPROVEMENT' if not all(x['relative_pass'] for x in seeds) else None
    check(independent_gate==saved['decision'],'Separately written relative classification')
    streams=[]
    for key,v in rows.items():
        streams.append(dict(seed=key[0],arm=key[1],block=key[2],cost=key[3],mode=key[4],**v,
            executed_gross=v['net']+v['fees']+v['funding'],
            absolute_pass=v['mean_log']>.0001 and v['net']>v['allowance'] and v['trades']>=30 and v['drawdown']<=.1 and v['full_horizon']))
    families={}
    for arm in ('D','U'):
        rr=[x for x in streams if x['arm']==arm]
        families[arm]=dict(streams=len(rr),positive_net=sum(x['net']>0 for x in rr),
            positive_executed_gross=sum(x['executed_gross']>0 for x in rr),absolute_pass=sum(x['absolute_pass'] for x in rr),
            min_net=min(x['net'] for x in rr),max_net=max(x['net'] for x in rr),
            min_trades=min(x['trades'] for x in rr),max_trades=max(x['trades'] for x in rr),
            worst_mandate_dd=max(x['drawdown'] for x in rr))
    origin=read(HERE/'memory_fix_origin.json');clock=read(OUT/'clock.json')
    check(saved['transitions']==8159232,'Full study endpoint')
    check(saved['transitions']+origin['retained_transition_charge']<=origin['combined_market_transition_ceiling'],'Transition debt')
    check(sum(f['adam'] for f in fits)+origin['retained_adam_upper_bound']<=origin['combined_market_adam_upper_bound'],'Adam debt')
    resources=0
    for path in OUT.glob('resources_*.jsonl'):
        for line in path.read_text().splitlines():
            x=json.loads(line);floor=(6 if x['preworker'] else 3)*2**30
            check(min(x['available'],x['commit_available'])>=floor and x['disk_free']>=6*2**30,'Recorded resource floor')
            resources+=1
    size=sum(p.stat().st_size for p in HERE.rglob('*') if p.is_file())
    check(size<4*2**30,'Artifact size')
    write(DEST/'comparison.json',dict(decision=saved['decision'],seeds=seeds,families=families,streams=streams,fits=fits))
    receipt=dict(passed=True,scope='Primary saved verification; reused pure validators plus separate gate/telemetry checks; no independent reviewer or model replay',
        decision=saved['decision'],source_files=len(manifest['files']),runtime_sources=len(manifest['runtime_files']),
        failed_inventories=inventories,job_artifacts=file_count,jobs=102,fits=6,model_normalizer_pairs=12,
        evaluation_passes=96,unique_policy_streams=72,exact_repeats=18,hold_streams=6,mandate_passes=96*19,
        fit_steps_each=1048576,updates_each=64,adam_total=sum(f['adam'] for f in fits),
        transitions=saved['transitions'],combined_transition_charge=saved['transitions']+origin['retained_transition_charge'],
        combined_adam_upper_bound=sum(f['adam'] for f in fits)+origin['retained_adam_upper_bound'],
        owned_processes=owned,resource_records=resources,artifact_bytes=size,clock=clock,
        run_completion_sha256=sha(OUT/'completion.json'),run_result_sha256=sha(OUT/'result.json'),
        manifest_sha256=digest,verifier_sha256=sha(Path(__file__)),comparison_sha256=sha(DEST/'comparison.json'),
        limitations=['Initial tensor equality verified via authenticated runtime digests, not independent tensor reload',
            'Frozen RMS/weights and save-RNG invariance retain runtime assertion scope',
            'Full original market execution not independently reconstructed; saved ledger arithmetic checked',
            'No reserved data, inference, model loading or additional training'],
        elapsed_seconds=time.perf_counter()-start)
    write(DEST/'verification.json',receipt)
    print(json.dumps(dict(passed=True,decision=saved['decision'],seeds=seeds,families=families,artifacts=file_count,elapsed=receipt['elapsed_seconds']),indent=2))

if __name__=='__main__':main()

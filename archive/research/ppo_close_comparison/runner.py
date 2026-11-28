"""One controller, one fresh process per registered job. No retries or resume."""
import os
from pathlib import Path
import subprocess
import sys
import time
import traceback
import shutil
import common as c

def worker(index):
    job=c.jobs()[index]; folder=c.OUT/'jobs'/f'{index:03d}'
    c.check(c.read(folder/'worker.json')['pid']==os.getpid(), 'Worker ownership')
    clock=c.Clock(c.OUT)
    try:
        c.verify_manifest(); clock.boundary()
        import runtime as r
        import evaluation as e
        r.setup(); data=r.load_data(); a,b=c.BLOCKS[0 if job['kind']=='fit' else job['block']]; frame=data.iloc[a:b].copy(); del data
        if job['kind']=='fit': r.fit(frame,job,folder,clock)
        else:
            fit_job=next(x for x in c.jobs()[:6] if x['seed']==job['seed'] and x['arm']==job['arm'])
            pair=c.OUT/'jobs'/f"{fit_job['index']:03d}"
            if job['kind']!='hold': c.verify_job(pair,fit_job)
            summary,arrays,trades=e.evaluate(frame,pair,job,clock)
            c.save(folder/'summary.json',summary); c.save(folder/'trades.json',trades)
            import numpy as np
            np.savez_compressed(folder/'trace.npz',**arrays)
            if job['kind']=='repeat': e.compare_repeat(c.OUT/'jobs'/f"{job['original']:03d}",folder)
        clock.boundary(); c.finish(folder,job)
    except BaseException as exc:
        clock.flush(); c.save(folder/'failure.json',dict(error=repr(exc),traceback=traceback.format_exc())); raise

def run():
    approval=c.read(c.HERE/'approval.json')
    digest=c.verify_manifest()
    c.check(approval.get('approved') is True and approval['manifest']==digest, 'Missing or stale launch authorization')
    c.check(approval.get('output_name', 'run')==c.OUTPUT_NAME, 'Authorization/output mismatch')
    c.check(c.read(c.HERE/'readiness.json')['passed'] is True and approval['readiness']==c.sha(c.HERE/'readiness.json'), 'Readiness binding')
    if c.OUTPUT_NAME in ('run_after_memory_free', 'run_after_git_stop', 'run_after_io_fix'):
        retained=c.read(c.HERE/'baseline/before_memory_continuation/stopped_run_check.json')
        for name, expected in retained['files'].items():
            c.check(c.sha(c.HERE/name)==expected, 'Prior attempt changed: '+name)
    if c.OUTPUT_NAME in ('run_after_git_stop', 'run_after_io_fix'):
        retained=c.read(c.HERE/'baseline/before_git_stop_restart/continuation_stop_check.json')
        for name, expected in retained['files'].items():
            c.check(c.sha(c.HERE/name)==expected, 'Second attempt changed: '+name)
    if c.OUTPUT_NAME=='run_after_io_fix':
        for name, expected in c.read(c.HERE/'baseline/before_io_continuation/io_failure_check.json')['files'].items():
            c.check(c.sha(c.HERE/name)==expected, 'I/O attempt evidence changed: '+name)
    c.OUT.mkdir(exist_ok=False); (c.OUT/'jobs').mkdir()
    if c.OUTPUT_NAME=='run_after_io_fix':
        prior=c.read(c.HERE/'run_after_git_stop/clock.json')
        c.save(c.OUT/'clock.json',dict(prior,tick=time.monotonic()))
        c.save(c.OUT/'carried_work.json',dict(prior_active_seconds=prior['active'],prior_cooling_seconds=prior['cooling'],
            prior_transitions_inferred=2437120,prior_adam_reserved=11840,
            new_fits=4,new_fit_transitions=4194304,new_adam_cap=20480,
            new_evaluation_transition_cap=1895200,cumulative_total_transition_cap=8526624,cumulative_adam_cap=32320))
        for name, item in c.read(c.HERE/'retained_fits.json').items():
            c.check(name in ('000','001'), 'Unexpected retained job')
            source=c.HERE/item['source']; destination=c.OUT/'jobs'/name
            destination.mkdir(exist_ok=False)
            for filename, expected in item['files'].items():
                c.check(c.sha(source/filename)==expected, 'Retained source changed')
                shutil.copy2(source/filename,destination/filename)
                c.check(c.sha(destination/filename)==expected, 'Retained copy differs')
            c.verify_job(destination,c.jobs()[int(name)])
    if c.OUTPUT_NAME in ('run_after_memory_free', 'run_after_git_stop'):
        second=c.OUTPUT_NAME=='run_after_git_stop'
        prior=c.read(c.HERE/('run_after_memory_free' if second else 'run')/'clock.json')
        carried_steps=32768 if second else 16384
        carried_adam=160 if second else 80
        c.save(c.OUT/'clock.json',dict(prior,tick=time.monotonic()))
        c.save(c.OUT/'carried_work.json',dict(transitions=carried_steps,adam_reserved=carried_adam,
            prior_active_seconds=prior['active'],prior_cooling_seconds=prior['cooling'],
            new_fit_transitions=6291456,cumulative_fit_transitions=6291456+carried_steps,
            new_adam_cap=30720,cumulative_adam_cap=30720+carried_adam,
            new_total_transition_cap=8186656,cumulative_total_transition_cap=8186656+carried_steps))
    clock=c.Clock(c.OUT); clock.flush(); child=None
    c.save(c.OUT/'controller.json',dict(pid=os.getpid(),started=time.time(),manifest=digest))
    try:
        for job in c.jobs():
            if c.OUTPUT_NAME=='run_after_io_fix' and job['index'] in (0,1):
                c.verify_job(c.OUT/'jobs'/f"{job['index']:03d}",job)
                print('RETAINED',job,flush=True)
                continue
            clock=c.Clock(c.OUT); clock.boundary()
            while True:
                resources=c.resource_snapshot()
                if min(resources['available'],resources['commit_available'])>=6*2**30: break
                c.check(clock.state['memory_wait']<1800, 'Cumulative preworker memory wait exhausted')
                c.save(c.OUT/'status.json',dict(state='waiting_memory',job=job,resources=resources))
                began=time.monotonic(); time.sleep(min(30,1800-clock.state['memory_wait']))
                clock.state['memory_wait']+=time.monotonic()-began; clock.flush()
            c.resource_check(pre=True); c.verify_manifest(); clock.flush()
            folder=c.OUT/'jobs'/f"{job['index']:03d}"; folder.mkdir(exist_ok=False)
            with (folder/'stdout.log').open('x',encoding='utf-8') as log:
                # Startup handshake avoids guessing a PID before the actual process exists.
                child=subprocess.Popen([sys.executable,'-B','-u',str(Path(__file__).resolve()),'worker',str(job['index'])],
                    cwd=str(c.ROOT),stdout=log,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW)
                c.save(folder/'worker.json',dict(pid=child.pid,job=job,started=time.time()))
                c.save(c.OUT/'worker.json',dict(pid=child.pid,job=job,started=time.time()))
                c.save(c.OUT/'status.json',dict(state='running',job=job,pid=child.pid,completed_jobs=job['index'],total_jobs=102))
                print('START',job,'PID',child.pid,flush=True)
                while child.poll() is None:
                    time.sleep(5)
                    if child.poll() is None: c.resource_check(worker_pid=child.pid)
                code=child.returncode; child=None
            clock=c.Clock(c.OUT); clock.flush()
            c.check(code==0, f'Worker {job["index"]} exit {code}; partial evidence preserved, no retry')
            c.verify_job(folder,job)
            c.save(folder/'parent_receipt.json',dict(exit_code=code,complete=True,completed=time.time()))
            print('COMPLETE',job,flush=True)
        c.verify_manifest()
        import evaluation
        result=evaluation.readout(); size=c.storage_check(); clock.flush()
        c.save(c.OUT/'completion.json',dict(complete=True,decision=result['decision'],jobs=102,artifact_bytes=size,
            result_sha256=c.sha(c.OUT/'result.json'),manifest=digest,clock=c.read(clock.path),
            job_completions={f'{j["index"]:03d}':c.sha(c.OUT/'jobs'/f'{j["index"]:03d}'/'completion.json') for j in c.jobs()}))
        c.save(c.OUT/'status.json',dict(state='complete_pending_final_review',completed_jobs=102,decision=result['decision']))
    except BaseException as exc:
        if child is not None and child.poll() is None:
            child.terminate(); child.wait()
        clock=c.Clock(c.OUT); clock.flush()
        c.save(c.OUT/'failure.json',dict(error=repr(exc),traceback=traceback.format_exc(),automatic_retry=False,owned_worker_stopped=child is None or child.poll() is not None))
        c.save(c.OUT/'status.json',dict(state='failed',error=repr(exc)))
        raise

if __name__=='__main__':
    if sys.argv[1:]==['run']: run()
    elif len(sys.argv)==3 and sys.argv[1]=='worker':
        folder=c.OUT/'jobs'/f'{int(sys.argv[2]):03d}'
        start=time.monotonic()
        while not (folder/'worker.json').exists():
            c.check(time.monotonic()-start<30,'Missing worker identity'); time.sleep(.1)
        worker(int(sys.argv[2]))
    else: raise SystemExit('runner.py run')

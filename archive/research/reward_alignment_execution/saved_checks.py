"""All-job saved readout and controller failure tests; no model/environment work."""
import copy,json
from pathlib import Path
from unittest.mock import patch
import numpy as np
from research.reward_alignment_execution import common as c,runner as r,study as s,controller

def main():
    dest=c.HERE/'generated/saved_checks';dest.mkdir(exist_ok=False)
    out=dest/'run';out.mkdir();(out/'jobs').mkdir()
    original_sha=c.sha
    fake_sha=lambda p:'fixture-contract' if Path(p).name=='manifest.json' else original_sha(p)
    result=dict(passed=False,environment_transitions=0,adam=0,fixture_only=True)
    try:
        with patch.object(c,'OUT',out),patch.object(c,'sha',side_effect=fake_sha):
            for job in r.jobs():
                folder=out/'jobs'/f"{job['index']:03d}";folder.mkdir()
                if job['kind']=='fit':
                    for stem in ('initial','final'):
                        (folder/(stem+'.zip')).write_bytes(b'non-model fixture')
                        (folder/(stem+'.pkl')).write_bytes(b'non-normalizer fixture')
                        meta=dict(seed=job['seed'],arm=job['arm'],steps=0 if stem=='initial' else r.FIT_STEPS,
                            updates=0 if stem=='initial' else 64,empty_adam=stem=='initial',weights='fixture-paired',parameters=488740,
                            contract='fixture-contract',gamma=.999 if job['arm']=='D' else 1.,
                            model=c.sha(folder/(stem+'.zip')),normalizer=c.sha(folder/(stem+'.pkl')))
                        c.save(folder/(stem+'.json'),meta)
                    c.save(folder/'counts.json',dict(transitions=r.FIT_STEPS,adam=5120,eligible=4096,occupied=4096))
                    c.save(folder/'schedules.json',[[dict(ordinal=0,start=0,seed=1)]]*8)
                else:
                    summary=dict(steps=1024,horizon=1024,full_horizon=True,log_growth=0.,net=0.,drawdown=0.,trades=0,
                        allowance=.005,terminal='mandate_end',fees=0.,funding=0.,slippage=0.)
                    for i in range(19):
                        c.save(folder/f'{i:02d}.json',dict(summary=summary,trades=[]))
                        np.savez_compressed(folder/f'{i:02d}.npz',equity=np.full(1025,10000.),funding=np.zeros(1025),rewards=np.zeros(1024),actions=np.zeros(1024,int))
                    c.save(folder/'summary.json',s.aggregate([summary]*19))
                c.finish(folder,job,dict(fixture_only=True))
            s.readout();report=c.read(out/'result.json')
            assert report['decision']=='INSUFFICIENT_EVALUATION_SUPPORT' and report['transitions']==8159232
            # Rehash a malformed endpoint: scientific validator, not only hash check, must reject.
            folder=out/'jobs/000';meta=c.read(folder/'final.json');meta['steps']-=1;c.save(folder/'final.json',meta);c.finish(folder,r.jobs()[0])
            try:s.readout()
            except RuntimeError as exc:assert 'Endpoint' in str(exc)
            else:raise AssertionError('Wrong endpoint accepted')
        # No real subprocesses. Confirm worker failure stops serial job dispatch and is recorded.
        control=dest/'controller';calls=[]
        class Clock:
            def __init__(self,*args):pass
            def boundary(self):pass
            def flush(self):pass
        class Child:
            pid=123456;returncode=1
            def poll(self):return 1
        def spawn(*args,**kwargs):calls.append(args);return Child()
        import psutil
        with patch.object(c,'OUT',control),patch.object(controller,'launch_contract',return_value='fixture'),patch.object(c,'Clock',Clock),patch.object(c,'resource_check'),patch.object(psutil,'process_iter',return_value=[]),patch.object(controller.subprocess,'Popen',side_effect=spawn):
            try:controller.run()
            except RuntimeError:pass
            else:raise AssertionError('Failed worker accepted')
        assert len(calls)==1 and c.read(control/'failure.json')['owned_worker_stopped']
        result.update(passed=True,checks=['102 fixed jobs saved readout','all 19 mandate files per pass','96 passes and 18 exact repeats','fixed-denominator HOLD rejection','pair hashes/contracts/schedules','wrong endpoint despite matching hashes rejected','controller stops after one failed worker'])
    finally:
        (dest/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

if __name__=='__main__':main()

"""One small generated integration check; does not read market payloads."""
import ast
import copy
import inspect
import json
from pathlib import Path
import sys
import time
import traceback
import numpy as np
import pandas as pd
import torch
import common as c
import runtime as r
import evaluation as e

def fixture(n=1100):
    frame=pd.DataFrame({name:np.linspace(.1,.3,n) for name in r.native.read_schema()},index=pd.date_range('2000-01-01',periods=n,freq='15min'))
    for name in ('open','high','low','close'): frame[name]=100.
    frame['high']=100.1; frame['low']=99.9; frame['ATR_14']=1.
    for name in ('funding_event','funding_rate_event','funding_mark_price'): frame[name]=0.
    z=np.linspace(-20,20,n); frame[r.native.transform.TARGET]=np.clip(z,-5,5)
    r.native.configure(r.native.transform.make_artifact(frame.index,z),'generated-only')
    return frame

def run():
    # A persistent reservation prevents silently repeating generated model checks.
    folder=c.HERE/'mechanical'; folder.mkdir(exist_ok=False)
    started=time.monotonic(); receipt=dict(passed=False,transitions_reserved=512,adam_reserved=32,market_payloads=0)
    c.save(folder/'reservation.json',receipt)
    try:
        # Fail if an accidental reader touches any project dataset/model other than
        # the disposable models created here. JSON schema metadata is allowed.
        def audit(event,args):
            if event=='open' and isinstance(args[0],(str,bytes)):
                path=Path(args[0]).resolve()
                if path.is_relative_to(c.ROOT) and path.suffix.lower() in ('.parquet','.zip','.pkl','.pt','.pth'):
                    c.check(path.is_relative_to(folder), 'Readiness attempted non-generated payload')
        sys.addaudithook(audit)
        r.setup(); frame=fixture(); initial=[]; transitions=0; adam=0
        # Shared alias semantics, cooldown and literal reward at a deliberate close.
        for arm in (False,True):
            env=r.bridge.CloseCapabilityEnv(frame.iloc[:6].copy(),allow_discretionary_close=arm)
            env.reset(); env.step(1); _,reward,_,_,info=env.step(2); transitions+=2
            c.check(info['management_metadata']['close_executed']==arm and len(env.positions)==int(not arm), 'CLOSE capability toggle')
            if arm:
                c.check(env.episode_trades[-1]['reason']=='discretionary_close' and info['entry_metadata']['opened']==0,'No reversal')
            env.close()
        for arm in (False,True):
            dest=folder/('on' if arm else 'off'); dest.mkdir()
            vec=r.make_vec(frame,42,arm,True,2); model=r.new_model(vec,42,True)
            initial.append((r.weights(model),r.rms(vec)))
            rec=r.Recorder(dest); model.observer=rec; hook=r.attach_counter(model)
            model.learn(total_timesteps=32,callback=rec); hook.remove()
            c.check(model.update_count==2 and model.num_timesteps==32 and rec.counts['transitions']==32,'Native updater instrumentation')
            c.check(model.adam_count<=4,'Mechanical Adam bound')
            transitions+=32; adam+=model.adam_count
            r.pair_save(dest,'final',model,vec,42,arm); vec.close()
            job=dict(kind='eval',seed=42,arm=arm,block=1,cost=0,mode=0)
            outputs=[]
            for repeat in range(2):
                summary,arrays,trades=e.evaluate(frame.iloc[:33].copy(),dest,job)
                transitions+=summary['steps']; outputs.append((summary,arrays,trades))
                c.save(dest/f'eval{repeat}.json',dict(summary=summary,trades=trades))
            c.check(outputs[0][0]==outputs[1][0] and outputs[0][2]==outputs[1][2] and
                    all(np.array_equal(outputs[0][1][k],outputs[1][1][k]) for k in outputs[0][1]),'Fresh reload exact repeat')
            bad=copy.deepcopy(outputs[0][0]); bad['net']+=1
            try: e.verify_literal(bad,outputs[0][1],outputs[0][2])
            except RuntimeError: pass
            else: raise RuntimeError('Altered saved economics accepted')
        c.check(initial[0][0]==initial[1][0] and r.same_rms(initial[0][1],initial[1][1]),'Paired initialization/RMS')
        c.check(r.ObservedPPO.collect_rollouts is r.RecurrentPPO.collect_rollouts,'Native collection replaced')
        c.check('super().train()' in inspect.getsource(r.ObservedPPO.train),'Native update not called')
        js=c.jobs(); c.check(len(js)==102 and sum(j['kind']=='fit' for j in js)==6 and
            sum(j['kind']=='eval' for j in js)==72 and sum(j['kind']=='repeat' for j in js)==18 and sum(j['kind']=='hold' for j in js)==6,'Job quotas')
        for j in js:
            if j['kind']=='repeat':
                c.check(js[j['original']]['kind']=='eval' and all(js[j['original']][k]==j[k] for k in ('seed','arm','block','cost','mode')),'Repeat binding')
        rows={c.cell(s,a):{f'{b}/{cost}/{mode}':dict(net=100. if a else -100.,trades=30,drawdown=.01,rounding_allowance=1.,full_horizon=True)
                for b in (1,2,3) for cost in (0,1) for mode in (0,1)} for s,a in c.CELLS}
        counts={key:dict(eligible=4096,occupied=4096) for key in rows}
        c.check(e.classify(rows,counts)['decision']=='EXPLORATORY_DEVELOPMENT_CANDIDATE_REQUIRES_CONFIRMATION','Positive gate fixture')
        rows['on_44']['3/1/1']['net']=-1
        c.check(e.classify(rows,counts)['decision']=='IMPROVEMENT_WITHOUT_PROFITABILITY','Absolute negative gate')
        rows['on_44']['3/0/0']['net']=-1000
        c.check(e.classify(rows,counts)['decision']=='NO_CONSISTENT_CLOSE_IMPROVEMENT','Relative negative gate')
        rows['on_42']['1/0/0']['trades']=29
        c.check(e.classify(rows,counts)['decision']=='INSUFFICIENT_EVALUATION_SUPPORT','Evaluation support gate')
        counts['off_42']['occupied']=4095
        c.check(e.classify(rows,counts)['decision']=='INSUFFICIENT_TRAINING_SUPPORT','Training support gate')
        c.check(transitions<=512 and adam<=32,'Generated reservation exceeded')
        receipt.update(passed=True,transitions_actual=transitions,adam_actual=adam,seconds=time.monotonic()-started,
                       checks=['paired full tensors/RMS','ordinary native PPO updates','CLOSE semantics','own-normalizer reload/frozen statistics',
                               'exact deterministic repeats','literal economics mutation rejection','job quotas/repeat bindings','decision gate order'],
                       scope='Primary-agent generated mechanical checks; not independent review or learning evidence',manifest=c.sha(c.HERE/'manifest.json'))
        c.save(c.HERE/'readiness.json',receipt)
    except BaseException as exc:
        receipt.update(error=repr(exc),traceback=traceback.format_exc(),seconds=time.monotonic()-started)
        c.save(folder/'failure.json',receipt); raise

if __name__=='__main__': run()

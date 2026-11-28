"""Changed-path integration and pure saved-result checks, generated inputs only."""
import ast,copy,json,sys
from pathlib import Path
from unittest.mock import patch
import numpy as np
import torch
from research.reward_alignment_execution import adapter as a,runner as r,study as s,common as c,controller
from research.reward_alignment_execution.checks import fixture,GAECheck

class Clock:
    def boundary(self):pass

class FixedAction:
    def __init__(self,action):self.action=action
    def predict(self,obs,**kwargs):return np.array([self.action]),None

def rejects(fn):
    try:fn()
    except (AssertionError,RuntimeError,ValueError,FileNotFoundError):return
    raise AssertionError('Invalid input accepted')

def main():
    dest=a.HERE/'generated'/'final_checks';dest.mkdir(exist_ok=False)
    debt=c.read(a.HERE/'generated/checks.json')['cumulative']
    counts=dict(transitions=0,adam=0);result=dict(passed=False,prior_debt=debt)
    original=a.MandateEnv.step
    def counted(env,action):
        counts['transitions']+=1
        assert counts['transitions']+debt['transitions']<=2048
        return original(env,action)
    def audit(event,args):
        if event=='open' and isinstance(args[0],(str,bytes)):
            p=Path(args[0]).resolve()
            if p.is_relative_to(a.ROOT) and p.suffix.lower() in ('.parquet','.zip','.pkl','.pt','.pth'):
                assert p.is_relative_to(a.HERE/'generated'),'Forbidden payload'
    sys.addaudithook(audit)
    try:
        a.verify_sources();torch.set_num_threads(1);torch.set_num_interop_threads(1)
        torch.use_deterministic_algorithms(True)
        # Static AST equality proves reused execution methods were not rewritten scientifically.
        old=ast.parse((a.ROOT/'versions/version4.176_false_gap_correction/gap_env.py').read_text())
        new=ast.parse((a.HERE/'execution_base.py').read_text())
        methods=lambda tree:{n.name:ast.dump(n,include_attributes=False) for node in tree.body if isinstance(node,ast.ClassDef) for n in node.body if isinstance(n,ast.FunctionDef)}
        assert methods(old)==methods(new)
        with patch.object(a.MandateEnv,'step',counted):
            initials=[];schedules=[]
            for arm in ('D','U'):
                v=a.make_vec(fixture(40),training=True,horizon=4)
                m=r.new_model(v,42,arm,True);initials.append(s.weights(m))
                recorder=s.Recorder(dest,Clock());m.observer=recorder
                def count(*args):
                    counts['adam']+=1;assert counts['adam']+debt['adam']<=64
                hook=m.policy.optimizer.register_step_post_hook(count)
                m.learn(total_timesteps=16,callback=[recorder,GAECheck()]);hook.remove()
                assert m.update_count==2 and recorder.counts['transitions']==16
                assert recorder.counts['eligible']>0
                schedules.append(v.get_attr('schedules'))
                # Actual pair saving and reload of the final ObservedPPO class.
                with patch.object(c,'sha',side_effect=lambda p:'generated-contract' if Path(p).name=='manifest.json' else original_sha(p)):
                    s.pair(dest,arm,m,v,dict(seed=42,arm=arm))
                v.close()
                env=a.make_vec(fixture(77),normalizer=dest/(arm+'.pkl'),horizon=4)
                loaded=r.ObservedPPO.load(dest/(arm+'.zip'),env=env,device='cpu')
                assert loaded.update_count==2 and loaded.gamma==(.999 if arm=='D' else 1.)
                paths=[]
                for repeat in range(2):
                    summaries=[];arrays=[];ledgers=[]
                    for i in range(19):
                        row,arr,trades=s.evaluate_mandate(env,loaded,fixture(77),i*4,0,Clock(),horizon=4)
                        summaries.append(row);arrays.append(arr);ledgers.append(trades)
                    paths.append((summaries,arrays,ledgers))
                    total=s.aggregate(summaries);assert total['steps']==76
                assert paths[0][0]==paths[1][0] and paths[0][2]==paths[1][2]
                assert all(np.array_equal(x[k],y[k]) for x,y in zip(paths[0][1],paths[1][1]) for k in x)
                env.close()
            assert initials[0]==initials[1] and schedules[0]==schedules[1]
            # Guaranteed trades and funding exercise the accounting, even if a generated policy waits.
            frame=fixture(9);frame.loc[frame.index[2],['funding_event','funding_rate_event','funding_mark_price']]=[1,.0001,100]
            for direction in (1,2):
                env=a.make_vec(frame,horizon=4)
                summary,arr,trades=s.evaluate_mandate(env,FixedAction(direction),frame,0,0,Clock(),4)
                assert len(trades)==1 and summary['fees']>0 and summary['funding']!=0
                for key in ('net','log_growth','drawdown','steps','fees','funding','slippage'):
                    bad=copy.deepcopy(summary);bad[key]+=1
                    rejects(lambda:s.verify_episode(bad,arr,trades))
                bad=copy.deepcopy(arr);bad['rewards'][0]+=1
                rejects(lambda:s.verify_episode(summary,bad,trades))
                env.close()
            env=a.make_vec(frame,horizon=4)
            summary,arr,trades=s.evaluate_mandate(env,None,frame,0,0,Clock(),4)
            assert summary['net']==0 and not trades;env.close()
        # All fixed classification paths, no environmental transitions.
        rows={(seed,arm,b,cost,mode):dict(mean_log=.002 if arm=='U' else -.001,net=100.,allowance=1.,trades=30,drawdown=.01,full_horizon=True)
              for seed,arm in r.CELLS for b in (1,2,3) for cost in (0,1) for mode in (0,1)}
        cnt={key:dict(eligible=4096,occupied=4096) for key in r.CELLS}
        assert s.classify(rows,cnt)=='CONDITIONAL_FINITE_HORIZON_DEVELOPMENT_CANDIDATE'
        mut=copy.deepcopy(rows);mut[44,'U',3,1,1]['net']=-1
        assert s.classify(mut,cnt)=='IMPROVEMENT_WITHOUT_PROFITABILITY'
        mut=copy.deepcopy(rows);mut[44,'U',3,0,0]['drawdown']=.2
        assert s.classify(mut,cnt)=='NO_CONSISTENT_DISCOUNT_IMPROVEMENT'
        mut=copy.deepcopy(rows);mut[42,'U',1,0,0]['trades']=29
        assert s.classify(mut,cnt)=='INSUFFICIENT_EVALUATION_SUPPORT'
        bad=copy.deepcopy(cnt);bad[42,'D']['eligible']=4095
        assert s.classify(rows,bad)=='INSUFFICIENT_TRAINING_SUPPORT'
        assert s.classify({},cnt)=='INCOMPLETE_OR_INVALID'
        # Without a readiness receipt, run must fail before mkdir/data/worker creation.
        assert not c.OUT.exists()
        with patch.object(c,'verify_manifest',return_value='generated-manifest'),patch.object(s,'load_data',side_effect=AssertionError('Data opened')):
            rejects(controller.run)
        assert not c.OUT.exists()
        # Safe process exit race and atomic job evidence can be tested without launching a model.
        job=r.jobs()[0];sub=dest/'receipt';sub.mkdir();(sub/'sample.txt').write_text('evidence')
        with patch.object(c,'sha',side_effect=lambda p:'generated-contract' if Path(p).name=='manifest.json' else original_sha(p)):
            c.finish(sub,job);c.verify_job(sub,job)
            (sub/'sample.txt').write_text('changed');rejects(lambda:c.verify_job(sub,job))
        result.update(passed=True,checks=['execution AST equality','final recorder/native update/GAE integration','paired initial tensors/reset schedules','pair save/reload','19-window aggregation and exact reload paths','long/short/funding economics mutation rejection','HOLD','classification gates','launch absent-readiness refusal','completion corruption refusal'])
    except BaseException as exc:
        import traceback
        result.update(error=repr(exc),traceback=traceback.format_exc());raise
    finally:
        result.update(counts,cumulative={k:debt[k]+counts[k] for k in counts})
        (dest/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

original_sha=c.sha
if __name__=='__main__':main()

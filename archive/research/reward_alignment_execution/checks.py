"""Bounded generated integration checks; never reads market payloads."""
from pathlib import Path
import json,hashlib,sys,traceback
import numpy as np
import pandas as pd
import torch
from stable_baselines3.common.callbacks import BaseCallback
from sb3_contrib import RecurrentPPO
from research.reward_alignment_execution import adapter as a,runner as r

def fixture(n):
    names=json.loads((a.ROOT/'data/processed/version4.11/dataset_manifest.json').read_text())['market_features']
    f=pd.DataFrame({k:np.zeros(n) for k in names},index=pd.date_range('2000-01-01',periods=n,freq='15min'))
    for k in ('open','high','low','close'):f[k]=100.
    f['high']=100.1;f['low']=99.9;f['ATR_14']=1.
    for k in ('funding_event','funding_rate_event','funding_mark_price'):f[k]=0.
    return f

class GAECheck(BaseCallback):
    def _on_step(self):
        for info in self.locals['infos']:
            assert not info.get('TimeLimit.truncated',False)
        return True
    def _on_rollout_end(self):
        b=self.model.rollout_buffer
        last=self.locals['values'].detach().cpu().numpy().flatten()
        carry=np.zeros(b.n_envs)
        for t in range(b.buffer_size-1,-1,-1):
            mask=1-self.locals['dones'] if t==b.buffer_size-1 else 1-b.episode_starts[t+1]
            nxt=last if t==b.buffer_size-1 else b.values[t+1]
            carry=b.rewards[t]+self.model.gamma*nxt*mask-b.values[t]+self.model.gamma*.95*mask*carry
            assert np.allclose(b.advantages[t],carry,atol=1e-5)

def run():
    a.verify_sources();dest=a.HERE/'generated';dest.mkdir(exist_ok=True)
    receipt=dest/'checks.json'
    if receipt.exists():raise FileExistsError('Completed/failed attempt retained; inspect before another check')
    counts=dict(transitions=0,adam=0);original=a.MandateEnv.step
    prior=[json.loads(p.read_text()) for p in dest.glob('attempt*.json')]
    debt={k:sum(x[k] for x in prior) for k in counts}
    def counted(self,action):
        counts['transitions']+=1
        assert counts['transitions']+debt['transitions']<=2048
        return original(self,action)
    a.MandateEnv.step=counted
    def audit(event,args):
        if event=='open' and isinstance(args[0],(str,bytes)):
            p=Path(args[0]).resolve()
            if p.is_relative_to(a.ROOT) and p.suffix.lower() in ('.parquet','.zip','.pkl','.pt','.pth'):
                assert p.is_relative_to(dest),'Forbidden payload: '+str(p)
    sys.addaudithook(audit)
    result=dict(passed=False,scope='Generated mechanical integration, not learning evidence',limits=dict(transitions=2048,adam=64))
    try:
        torch.set_num_threads(1);torch.set_num_interop_threads(1)
        torch.use_deterministic_algorithms(True)
        # Exact registered horizon with a held position and a funding event.
        f=fixture(1026);f.loc[f.index[5],['funding_event','funding_rate_event','funding_mark_price']]=[1,.0001,100]
        env=a.MandateEnv(f);obs,_=env.reset();assert obs.shape==(82,) and obs[-1]==1
        rewards=[]
        for t in range(1024):
            before=float(env._get_equity(env.current_step))
            obs,reward,end,trunc,info=env.step(1 if t==0 else 0);rewards.append(reward)
            assert np.isclose(reward,100*np.log(float(env._get_equity(env.current_step))/before),atol=1e-8)
            assert end==(t==1023) and not trunc
            assert obs[-1]==np.float32((1023-t)/1024)
        assert len(env.episode_trades)==1 and not env.positions
        assert env.episode_trades[0]['reason']=='mandate_end'
        assert np.isclose(sum(rewards),100*np.log(env.balance/10000),atol=1e-8)
        assert env.total_funding_paid>0
        # A native protection on the final bar must not charge a second close.
        for kind in ('tp','sl','flat','short','insolvent'):
            f=fixture(6)
            if kind=='tp':f.loc[f.index[4],'high']=110
            if kind=='sl':f.loc[f.index[4],'low']=90
            env=a.MandateEnv(f,horizon=4);env.reset()
            if kind=='insolvent':env.balance=-1
            for t in range(4):
                obs,rew,end,trunc,info=env.step((2 if kind=='short' else 1) if t==0 and kind not in ('flat','insolvent') else 0)
                if end:break
            assert end and not trunc and not env.positions
            assert len(env.episode_trades)==(0 if kind in ('flat','insolvent') else 1)
        f=fixture(6);f.index=pd.DatetimeIndex([f.index[0],f.index[1],*list(f.index[2:]+pd.Timedelta(minutes=15))])
        try:a.MandateEnv(f,horizon=4)
        except ValueError:pass
        else:raise AssertionError('Gap accepted')
        kd,ku=r.model_kwargs('D'),r.model_kwargs('U')
        assert [k for k in kd if kd[k]!=ku[k]]==['gamma']
        initial=[];params=[]
        for arm in ('D','U'):
            v=a.make_vec(fixture(40),training=True,horizon=4)
            m=r.new_model(v,42,arm,mechanical=True)
            initial.append({k:x.detach().clone() for k,x in m.policy.state_dict().items()})
            params.append(sum(p.numel() for p in m.policy.parameters()))
            rms=(v.ret_rms.mean.copy(),v.ret_rms.var.copy(),v.ret_rms.count)
            def adam(*args):
                counts['adam']+=1;assert counts['adam']+debt['adam']<=64
            hook=m.policy.optimizer.register_step_post_hook(adam)
            m.learn(total_timesteps=16,callback=GAECheck());hook.remove()
            assert np.array_equal(rms[0],v.ret_rms.mean) and np.array_equal(rms[1],v.ret_rms.var) and rms[2]==v.ret_rms.count
            assert np.array_equal(v.normalize_reward(np.array([-20.,20.])),[-20.,20.])
            m.save(dest/arm);v.save(dest/(arm+'.pkl'));v.close()
            paths=[]
            for repeat in range(2):
                e=a.make_vec(fixture(5),normalizer=dest/(arm+'.pkl'),horizon=4)
                mm=RecurrentPPO.load(dest/(arm+'.zip'),env=e,device='cpu')
                obs=e.reset();state=None;starts=np.ones(1,bool);trace=[]
                assert obs[0,-1]==1
                frozen=e.obs_rms.mean.copy()
                for t in range(4):
                    action,state=mm.predict(obs,state=state,episode_start=starts,deterministic=True)
                    obs,reward,done,infos=e.step(action);trace.append((action.copy(),reward.copy()))
                    starts=done
                assert done[0] and not infos[0]['TimeLimit.truncated']
                assert infos[0]['terminal_observation'][-1]==0 and np.array_equal(frozen,e.obs_rms.mean)
                paths.append(trace);e.close()
            assert all(np.array_equal(x,y) for p,q in zip(*paths) for x,y in zip(p,q))
        assert params[0]==params[1]
        assert all(torch.equal(initial[0][k],initial[1][k]) for k in initial[0])
        js=r.jobs();assert len(js)==102
        assert {kind:sum(j['kind']==kind for j in js) for kind in ('fit','eval','repeat','hold')}==dict(fit=6,eval=72,repeat=18,hold=6)
        result.update(passed=True,parameter_count=params[0],checks=['1024 settled reward telescope','final protection/flat/short/insolvency','gap refusal','clock state','gamma-only kwargs','paired tensors','native GAE terminal masks','fixed rewards and frozen return RMS','model/normalizer reload and exact repeats','job counts'])
    except BaseException as exc:
        result.update(error=repr(exc),traceback=traceback.format_exc());raise
    finally:
        result.update(counts);result['cumulative']={k:counts[k]+debt[k] for k in counts}
        receipt.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

if __name__=='__main__':run()

"""Fit/evaluate callable units and saved economic classification."""
import copy,hashlib,importlib.util,json,random
import numpy as np
import pandas as pd
import torch
from stable_baselines3.common.callbacks import BaseCallback
from research.reward_alignment_execution import adapter as a,runner as r,common as c

def load_data():
    from research_access import require_access
    require_access(c.DATA,'development')
    c.check(c.sha(c.DATA)==c.DATA_SHA and c.sha(c.TRANSFORM)==c.TRANSFORM_SHA,'Source data identity')
    frame=pd.read_parquet(c.DATA);dates=pd.to_datetime(frame.index,utc=True)
    c.check(len(frame)==132938,'TRAIN rows')
    for rule in c.read(c.ROOT/'research/data_use_registry.json')['calendar_reservations']:
        lo=pd.Timestamp(rule['start_utc'],tz='UTC');hi=pd.Timestamp(rule['end_utc'],tz='UTC')+pd.Timedelta(days=1)
        c.check(not ((dates>=lo)&(dates<hi)).any(),'Reserved calendar')
    spec=importlib.util.spec_from_file_location('alignment_transform',c.ROOT/'versions/version4.113_daily_ema_comparison/transform.py')
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    frame=mod.apply(frame,pd.read_parquet(c.TRANSFORM),False)
    c.check(len(a.starts_for(frame.iloc[:73133].index,1024))>0,'Fit mandate geometry')
    for lo,hi in c.BLOCKS[1:]:
        starts=set(a.starts_for(frame.iloc[lo:hi].index,1024))
        c.check(all(k*1024 in starts for k in range(19)),'Fixed evaluation window crosses gap')
    return frame

def weights(model):
    h=hashlib.sha256()
    for name,x in sorted(model.policy.state_dict().items()):h.update(name.encode());h.update(x.detach().cpu().numpy().tobytes())
    return h.hexdigest()

def pair(folder,stem,model,env,job):
    py=random.getstate();nps=np.random.get_state();ts=torch.get_rng_state().clone()
    cuda_states=torch.cuda.get_rng_state_all() if torch.cuda.is_available() else []
    model.save(folder/(stem+'.zip'));env.save(folder/(stem+'.pkl'))
    now=np.random.get_state()
    c.check(random.getstate()==py and np.array_equal(nps[1],now[1]) and nps[2:]==now[2:]
            and torch.equal(ts,torch.get_rng_state()),'Pair save consumed RNG')
    c.check(all(torch.equal(x,y) for x,y in zip(cuda_states,torch.cuda.get_rng_state_all())),'Pair save consumed CUDA RNG')
    meta=dict(seed=job['seed'],arm=job['arm'],steps=model.num_timesteps,updates=getattr(model,'update_count',0),
        weights=weights(model),parameters=sum(x.numel() for x in model.policy.parameters()),
        model=c.sha(folder/(stem+'.zip')),normalizer=c.sha(folder/(stem+'.pkl')),contract=c.sha(c.HERE/'manifest.json'),
        empty_adam=not bool(model.policy.optimizer.state),gamma=model.gamma)
    c.save(folder/(stem+'.json'),meta)

class Recorder(BaseCallback):
    def __init__(self,folder,clock):
        super().__init__();self.folder=folder;self.clock=clock;self.counts=dict(transitions=0,eligible=0,occupied=0,entries=0,adam=0)
        self.eligible_steps=set()
    def _on_step(self):
        for info in self.locals['infos']:
            self.counts['transitions']+=1
            for k in ('eligible','occupied'):self.counts[k]+=int(info['opportunity'][k])
            self.counts['entries']+=info['opportunity']['opened']
            if info['opportunity']['eligible']:self.eligible_steps.add(info['opportunity']['step'])
        c.check(self.num_timesteps<=r.FIT_STEPS,'Fit transition ceiling')
        if self.num_timesteps%1024==0:
            self.clock.boundary();c.save(self.folder/'live.json',dict(self.counts,steps=self.num_timesteps,updates=getattr(self.model,'update_count',0)))
        return True
    def completed_update(self):
        c.check(self.model.update_count<=64,'Update ceiling')
        metrics={k:float(v) for k,v in self.model.logger.name_to_value.items() if isinstance(v,(int,float,np.number))}
        c.check(all(np.isfinite(list(metrics.values()))),'Nonfinite optimizer telemetry')
        row=dict(self.counts,steps=self.num_timesteps,updates=self.model.update_count,unique_eligible_timestamps=len(self.eligible_steps),metrics=metrics)
        import psutil
        memory=psutil.Process().memory_info()
        row['memory']=dict(rss=memory.rss,private=memory.private,cuda_allocated=torch.cuda.memory_allocated(),cudnn_enabled=torch.backends.cudnn.enabled)
        with (self.folder/'updates.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(row,allow_nan=False)+'\n')
        print(f"UPDATE {self.model.update_count}/64 steps={self.num_timesteps} eligible={self.counts['eligible']} RAM={memory.rss/2**30:.2f}GiB GPU={torch.cuda.memory_allocated()/2**20:.0f}MiB",flush=True)
        self.clock.boundary()

def fit(frame,job,folder,clock):
    env=a.make_vec(frame.iloc[:73133],job['seed'],True,8)
    try:
        model=r.new_model(env,job['seed'],job['arm']);rec=Recorder(folder,clock);model.observer=rec
        pair(folder,'initial',model,env,job)
        for old in r.jobs()[:job['index']]:
            if old['kind']=='fit' and old['seed']==job['seed']:
                c.check(c.read(c.OUT/'jobs'/f"{old['index']:03d}"/'initial.json')['weights']==weights(model),'Initial tensors differ')
        def count(*args):
            rec.counts['adam']+=1;c.check(rec.counts['adam']<=5120,'Adam ceiling')
        hook=model.policy.optimizer.register_step_post_hook(count)
        model.learn(total_timesteps=r.FIT_STEPS,callback=rec);hook.remove()
        c.check(model.num_timesteps==r.FIT_STEPS and model.update_count==64,'Fit endpoint')
        rec.counts['unique_eligible_timestamps']=len(rec.eligible_steps)
        pair(folder,'final',model,env,job);c.save(folder/'counts.json',rec.counts)
        c.save(folder/'schedules.json',env.get_attr('schedules'))
    finally:env.close()

def verify_episode(summary,arrays,trades):
    eq=np.asarray(arrays['equity']);rew=np.asarray(arrays['rewards'])
    c.check(eq.shape==(len(rew)+1,) and eq[0]==10000 and np.isfinite(eq).all(),'Equity shape')
    c.check(summary['steps']==len(rew) and np.isfinite(rew).all(),'Reward length/finite')
    c.check(all(np.isfinite(x).all() for x in arrays.values()),'Nonfinite saved trace')
    c.check(summary['full_horizon']==(len(rew)==summary['horizon'] and summary['terminal']=='mandate_end'),'Horizon flag')
    expected=np.clip(100*np.log(np.maximum(eq[1:],1e-8)/np.maximum(eq[:-1],1e-8)),-1000,1000)
    c.check(np.allclose(rew,expected,atol=1e-5,rtol=1e-6),'Reward ledger identity')
    c.check(summary['net']==float(eq[-1]-10000),'Terminal net')
    c.check(summary['log_growth']==float(np.log(max(float(eq[-1]),1e-8)/10000)),'Terminal log')
    c.check(summary['drawdown']==float(np.max(1-eq/np.maximum.accumulate(eq))),'Drawdown')
    c.check(summary['trades']==len(trades),'Trade support')
    c.check(np.array_equal(np.asarray(arrays['actions']),np.asarray(arrays['actions'],dtype=int))
            and np.isin(arrays['actions'],[0,1,2]).all(),'Saved actions')
    c.check(abs(sum(t['pnl'] for t in trades)-summary['net'])<=summary['allowance'],'Cash ledger')
    for t in trades:
        c.check(abs(t['gross_pnl']-t['fees']-t['funding']-t['pnl'])<=.005,'Fee/funding ledger')
        c.check(abs((t['exit_price']-t['entry_price'])*t['quantity']*t['direction']-t['gross_pnl'])<=.005,'Executed gross')
    for key in ('fees','funding','slippage'):
        c.check(abs(summary[key]-sum(t[key] for t in trades))<=summary['allowance'],'Aggregate '+key)
    c.check(abs(summary['funding']-arrays['funding'][-1])<=summary['allowance'],'Funding trace')

def aggregate(episodes):
    c.check(len(episodes)==19,'Fixed mandate denominator')
    return dict(mean_log=float(np.mean([x['log_growth'] for x in episodes])),
        net=sum(x['net'] for x in episodes),trades=sum(x['trades'] for x in episodes),
        drawdown=max(x['drawdown'] for x in episodes),allowance=sum(x['allowance'] for x in episodes),
        full_horizon=all(x['full_horizon'] for x in episodes),steps=sum(x['steps'] for x in episodes),
        **{k:sum(x[k] for x in episodes) for k in ('fees','funding','slippage')})

def evaluate_mandate(env,model,frame,start,mode,clock,horizon=1024):
    env.set_options({'start':start});obs=env.reset();state=None;starts=np.ones(1,bool)
    arrays=dict(equity=[10000.],funding=[0.],rewards=[],actions=[])
    for t in range(horizon):
        if t%512==0:clock.boundary()
        action=np.array([0]) if model is None else None
        if model is not None:action,state=model.predict(obs,state=state,episode_start=starts,deterministic=mode==0)
        obs,reward,done,infos=env.step(action);starts=done;info=infos[0]
        arrays['equity'].append(float(info['equity']));arrays['funding'].append(float(info['funding_paid']))
        arrays['rewards'].append(float(reward[0]));arrays['actions'].append(int(action[0]))
        if done[0]:break
    c.check(done[0] and not info['TimeLimit.truncated'],'True terminal evaluation')
    trades=info['episode_trades'];eq=np.array(arrays['equity']);steps=len(arrays['rewards'])
    summary=dict(steps=steps,horizon=horizon,full_horizon=steps==horizon and info['episode_end_reason']=='mandate_end',
        log_growth=float(np.log(max(eq[-1],1e-8)/10000)),net=float(eq[-1]-10000),
        drawdown=float(np.max(1-eq/np.maximum.accumulate(eq))),trades=len(trades),
        allowance=.005*(1+2*len(trades)+int(np.count_nonzero(frame.iloc[start+1:start+steps+1]['funding_event']))),
        terminal=info['episode_end_reason'],**{k:float(sum(t[k] for t in trades)) for k in ('fees','funding','slippage')})
    arrays={k:np.asarray(v) for k,v in arrays.items()}
    verify_episode(summary,arrays,trades)
    return summary,arrays,trades

def evaluate(frame,job,folder,clock):
    lo,hi=c.BLOCKS[job['block']];frame=frame.iloc[lo:hi]
    hold=job['kind']=='hold';seed=job.get('seed',42)
    eval_seed=12390000+seed*100+job['block']*10+job['cost']*2+job.get('mode',0)
    fitjob=next((x for x in r.jobs()[:6] if x['seed']==seed and x['arm']==job.get('arm','D')),None)
    folder_pair=c.OUT/'jobs'/f"{fitjob['index']:03d}" if not hold else None
    if not hold:
        c.verify_job(folder_pair,fitjob);meta=c.read(folder_pair/'final.json')
        c.check(meta['steps']==r.FIT_STEPS and meta['updates']==64,'Evaluation endpoint')
    env=a.make_vec(frame,eval_seed,False,1,job['cost'],None if hold else folder_pair/'final.pkl')
    try:
        model=None if hold else r.ObservedPPO.load(folder_pair/'final.zip',env=env,device='cuda:0')
        if model:c.check(weights(model)==meta['weights'],'Reload weights')
        before=copy.deepcopy(env.obs_rms);before_ret=copy.deepcopy(env.ret_rms)
        random.seed(eval_seed);np.random.seed(eval_seed);torch.manual_seed(eval_seed)
        summaries=[]
        for i in range(19):
            summary,arrays,trades=evaluate_mandate(env,model,frame,i*1024,job.get('mode',0),clock)
            c.save(folder/f'{i:02d}.json',dict(summary=summary,trades=trades))
            np.savez_compressed(folder/f'{i:02d}.npz',**arrays);summaries.append(summary)
        for old,new in ((before,env.obs_rms),(before_ret,env.ret_rms)):
            c.check(all(np.array_equal(getattr(old,k),getattr(new,k)) for k in ('mean','var','count')),'Frozen RMS')
        if model:c.check(weights(model)==meta['weights'],'Frozen policy')
        result=aggregate(summaries)
        if hold:c.check(result['net']==0 and result['trades']==0,'HOLD reference')
        c.save(folder/'summary.json',result)
    finally:env.close()

def classify(rows,counts):
    required={(s,arm,b,cost,mode) for s,arm in r.CELLS for b in (1,2,3) for cost in (0,1) for mode in (0,1)}
    if set(rows)!=required or set(counts)!=set(r.CELLS):return 'INCOMPLETE_OR_INVALID'
    if not all(x['eligible']>=4096 and x['occupied']>=4096 for x in counts.values()):return 'INSUFFICIENT_TRAINING_SUPPORT'
    if any(rows[s,'U',b,0,0]['trades']<30 for s in (42,43,44) for b in (1,2,3)):return 'INSUFFICIENT_EVALUATION_SUPPORT'
    for s in (42,43,44):
        pairs=[(rows[s,'U',b,0,0],rows[s,'D',b,0,0]) for b in (1,2,3)]
        ds=[u['mean_log']-d['mean_log'] for u,d in pairs]
        if not (np.mean(ds)>.0001 and sum(x>.0001 for x in ds)>=2 and all(u['drawdown']<=d['drawdown']+.01 for u,d in pairs)):
            return 'NO_CONSISTENT_DISCOUNT_IMPROVEMENT'
    if not all(x['mean_log']>.0001 and x['net']>x['allowance'] and x['trades']>=30 and x['drawdown']<=.10 and x['full_horizon'] for k,x in rows.items() if k[1]=='U'):
        return 'IMPROVEMENT_WITHOUT_PROFITABILITY'
    return 'CONDITIONAL_FINITE_HORIZON_DEVELOPMENT_CANDIDATE'

def readout():
    rows={};counts={};steps=0;fits={}
    for job in r.jobs():
        folder=c.OUT/'jobs'/f"{job['index']:03d}";c.verify_job(folder,job)
        if job['kind']=='fit':
            meta=c.read(folder/'final.json');initial=c.read(folder/'initial.json');count=c.read(folder/'counts.json')
            c.check(meta['steps']==r.FIT_STEPS and meta['updates']==64 and count['transitions']==r.FIT_STEPS and count['adam']<=5120,'Endpoint')
            c.check(initial['steps']==0 and initial['empty_adam'] and initial['parameters']==meta['parameters']==488740,'Initial/geometry')
            for stem,record in [('initial',initial),('final',meta)]:
                c.check(record['contract']==c.sha(c.HERE/'manifest.json') and record['seed']==job['seed'] and record['arm']==job['arm'],'Pair contract')
                c.check(record['gamma']==(.999 if job['arm']=='D' else 1.),'Pair gamma')
                c.check(record['model']==c.sha(folder/(stem+'.zip')) and record['normalizer']==c.sha(folder/(stem+'.pkl')),'Pair identities')
            counts[job['seed'],job['arm']]=count;fits[job['seed'],job['arm']]=folder;steps+=meta['steps'];continue
        episodes=[]
        for i in range(19):
            saved=c.read(folder/f'{i:02d}.json')
            c.check(saved['summary']['horizon']==1024,'Registered evaluation horizon')
            with np.load(folder/f'{i:02d}.npz',allow_pickle=False) as arrays:verify_episode(saved['summary'],arrays,saved['trades'])
            episodes.append(saved['summary'])
        result=aggregate(episodes);c.check(result==c.read(folder/'summary.json'),'Aggregate identity');steps+=result['steps']
        if job['kind']=='repeat':
            other=c.OUT/'jobs'/f"{job['original']:03d}"
            for i in range(19):
                c.check(c.read(folder/f'{i:02d}.json')==c.read(other/f'{i:02d}.json'),'Repeat economics')
                with np.load(folder/f'{i:02d}.npz',allow_pickle=False) as x,np.load(other/f'{i:02d}.npz',allow_pickle=False) as y:
                    c.check(set(x.files)==set(y.files) and all(np.array_equal(x[k],y[k]) for k in x.files),'Repeat trace')
        elif job['kind']=='eval':rows[job['seed'],job['arm'],job['block'],job['cost'],job['mode']]=result
        else:c.check(result['net']==0 and result['trades']==0,'HOLD')
    for seed in (42,43,44):
        d,u=fits[seed,'D'],fits[seed,'U']
        c.check(c.read(d/'initial.json')['weights']==c.read(u/'initial.json')['weights'],'Saved paired tensors')
        ds,us=c.read(d/'schedules.json'),c.read(u/'schedules.json')
        c.check(len(ds)==len(us)==8,'Reset rank count')
        for x,y in zip(ds,us):c.check(x[:min(len(x),len(y))]==y[:min(len(x),len(y))],'Common reset ordinals')
    c.check(steps<=8159232,'Study ceiling')
    c.save(c.OUT/'result.json',dict(decision=classify(rows,counts),transitions=steps,rows={str(k):v for k,v in rows.items()},counts={str(k):v for k,v in counts.items()}))

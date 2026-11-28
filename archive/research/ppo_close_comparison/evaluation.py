"""Final-policy evaluation and saved-array arithmetic; no checkpoint selection."""
import numpy as np
import torch
import common as c
import runtime as r

def verify_literal(summary, arrays, trades):
    eq=arrays['equity']; n=len(arrays['actions']); bound=summary['rounding_allowance']
    c.check(eq.shape==(n+1,) and len(arrays['rewards'])==n and summary['steps']==n, 'Trace horizon')
    for x in arrays.values(): c.check(np.isfinite(x).all(), 'Nonfinite trace')
    c.check(summary['net']==float(eq[-1]-eq[0]) and eq[0]==10000., 'Net identity')
    expected=np.clip(100*np.log(np.maximum(eq[1:],1e-8)/np.maximum(eq[:-1],1e-8)),-1000,1000)
    c.check(np.allclose(arrays['rewards'],expected,atol=1e-5,rtol=1e-6), 'Reward identity')
    c.check(abs(sum(t['pnl'] for t in trades)-summary['net'])<=bound, 'Ledger net')
    for t in trades:
        c.check(abs(t['gross_pnl']-t['fees']-t['funding']-t['pnl'])<=.005, 'Trade net economics')
        c.check(abs((t['exit_price']-t['entry_price'])*t['quantity']*t['direction']-t['gross_pnl'])<=.005, 'Execution gross')
    for key in ('fees','slippage','funding'):
        c.check(abs(summary[key]-sum(t[key] for t in trades))<=bound, 'Aggregate '+key)
    peak=np.maximum.accumulate(eq)
    c.check(summary['drawdown']==float(np.max((peak-eq)/peak)), 'Drawdown')
    c.check(summary['trades']==len(trades)==int(arrays['opened'].sum()), 'Trade count')
    c.check(abs(summary['turnover']-sum(t['quantity']*(t['entry_price']+t['exit_price']) for t in trades))<=bound, 'Turnover')
    c.check(np.array_equal(arrays['steps'],np.arange(n)), 'Native step alignment')
    c.check(np.array_equal(arrays['opened'].astype(bool),(arrays['reason']==0)&(arrays['actions']!=0)), 'Entry/action')
    c.check(np.array_equal(np.flatnonzero(arrays['opened']),np.array([t['entry_step'] for t in trades],int)), 'Ledger entry step')
    p=arrays['probabilities']
    c.check(p.shape==(n,3) and np.all((p>=0)&(p<=1)) and np.allclose(p.sum(1),1,rtol=0,atol=2e-7), 'Probabilities')
    c.check(summary['funding']==arrays['funding'][-1] and arrays['funding'][0]==0, 'Funding trace')
    c.check(abs(np.diff(arrays['funding']).sum()-sum(t['funding'] for t in trades))<=bound, 'Funding ledger')
    close_steps=np.flatnonzero(arrays['close_executed'])
    c.check(np.array_equal(close_steps,np.array([t['step'] for t in trades if t['reason']=='discretionary_close'],int)), 'Discretionary exit alignment')
    c.check(np.all(arrays['close_executed']<=arrays['close_requested']) and np.all(arrays['close_executed']<=arrays['management_eligible']), 'Close availability')
    c.check(summary['closes']==len(close_steps), 'Close count')
    c.check(np.array_equal(arrays['close_requested'].astype(bool),
        ((arrays['direction']==1)&(arrays['actions']==2))|((arrays['direction']==-1)&(arrays['actions']==1))), 'Close requests')

def evaluate(frame, pair, job, clock=None):
    seed,arm,block,cost,mode=[job[k] for k in ('seed','arm','block','cost','mode')]
    hold=job['kind']=='hold'; eval_seed=12390000+seed*100+block*10+cost*2+mode
    if not hold:
        meta=c.read(pair/'final.json')
        c.check(meta['seed']==seed and meta['arm']==arm and meta['manifest']==c.expected_contract(pair), 'Evaluation pair contract')
        c.check(meta['model']==c.sha(pair/'final.zip') and meta['normalizer']==c.sha(pair/'final.pkl'), 'Evaluation pair hashes')
    env=r.make_vec(frame,eval_seed,arm,False,1,cost,None if hold else pair/'final.pkl')
    probs=[]; model=None
    try:
        if not hold:
            model=r.ObservedPPO.load(pair/'final.zip',env=env,device='cpu')
            c.check(r.weights(model)==meta['weights'], 'Loaded weights')
            original=model.policy.get_distribution
            def capture(*a,**kw):
                out=original(*a,**kw); probs.append(out[0].distribution.probs.detach().cpu().numpy()[0].copy()); return out
            model.policy.get_distribution=capture
        np.random.seed(eval_seed); torch.manual_seed(eval_seed)
        before=r.rms(env); before_weights=r.weights(model) if model else None
        obs=env.reset(); state=None; starts=np.ones(1,bool)
        arrays={k:[] for k in ('actions','rewards','reason','opened','steps','direction','age','management_eligible','close_requested','close_executed')}
        arrays.update(equity=[10000.],funding=[0.],balance=[10000.])
        for i in range(len(frame)-1):
            if clock and i%512==0: clock.boundary()
            if hold:
                action=np.array([0]); probs.append(np.array([1.,0.,0.],np.float32))
            else:
                action,state=model.predict(obs,state=state,episode_start=starts,deterministic=mode==0)
            obs,reward,done,infos=env.step(action); starts=done; info=infos[0]
            e=info['entry_metadata']; m=info['management_metadata']
            row=dict(actions=int(action[0]),rewards=float(reward[0]),reason=e['reason'],opened=e['opened'],steps=e['step'],
                     direction=m['direction'],age=-1 if m['age'] is None else m['age'],management_eligible=int(m['management_eligible']),
                     close_requested=int(m['close_requested']),close_executed=int(m['close_executed']),
                     equity=float(info['equity']),funding=float(info['funding_paid']),balance=float(info['balance']))
            for k,v in row.items(): arrays[k].append(v)
            if done[0]: break
        c.check(starts[0] and info['episode_end_reason'] in ('data_end','liquidation','insolvency'), 'Unexpected evaluation termination')
        c.check(r.same_rms(before,r.rms(env)), 'Frozen RMS changed')
        if model: c.check(r.weights(model)==before_weights, 'Frozen weights changed')
        arrays={k:np.asarray(v) for k,v in arrays.items()}; arrays['probabilities']=np.asarray(probs)
        trades=info['episode_trades']; eq=arrays['equity']; peak=np.maximum.accumulate(eq)
        summary=dict(eval_seed=eval_seed,steps=len(arrays['actions']),full_horizon=len(arrays['actions'])==len(frame)-1,
            net=float(eq[-1]-10000),trades=len(trades),rounding_allowance=.005*(1+2*len(trades)+int(np.count_nonzero(frame['funding_event']))),
            drawdown=float(np.max((peak-eq)/peak)),fees=float(sum(t['fees'] for t in trades)),funding=float(arrays['funding'][-1]),
            slippage=float(sum(t['slippage'] for t in trades)),turnover=float(sum(t['quantity']*(t['entry_price']+t['exit_price']) for t in trades)),
            terminal=info['episode_end_reason'],eligible=int((arrays['reason']==0).sum()),occupied=int((arrays['direction']!=0).sum()),
            close_requests=int(arrays['close_requested'].sum()),closes=int(arrays['close_executed'].sum()),
            frozen_assertions=True,weights=before_weights)
        verify_literal(summary,arrays,trades)
        if hold: c.check(summary['net']==0 and not trades, 'HOLD reference')
        return summary,arrays,trades
    finally: env.close()

def compare_repeat(a, b):
    c.check(c.read(a/'summary.json')==c.read(b/'summary.json') and c.read(a/'trades.json')==c.read(b/'trades.json'), 'Reload summary/ledger mismatch')
    with np.load(a/'trace.npz',allow_pickle=False) as x, np.load(b/'trace.npz',allow_pickle=False) as y:
        c.check(set(x.files)==set(y.files) and all(np.array_equal(x[k],y[k]) for k in x.files), 'Reload trace mismatch')

def classify(rows, counts):
    support=all(x['eligible']>=4096 and x['occupied']>=4096 for x in counts.values())
    eval_support=all(rows[c.cell(s,True)][f'{b}/0/0']['trades']>=30 for s in (42,43,44) for b in (1,2,3))
    relative={}
    for seed in (42,43,44):
        deltas=[]; allowances=[]; dd=[]
        for block in (1,2,3):
            on=rows[c.cell(seed,True)][f'{block}/0/0']; off=rows[c.cell(seed,False)][f'{block}/0/0']
            deltas.append(on['net']-off['net']); allowances.append(on['rounding_allowance']+off['rounding_allowance'])
            dd.append(on['drawdown']<=off['drawdown']+.01)
        relative[str(seed)]=dict(deltas=deltas,allowances=allowances,passed=sum(deltas)>sum(allowances) and sum(d>a for d,a in zip(deltas,allowances))>=2 and all(dd))
    absolute=all(x['net']>x['rounding_allowance'] and x['trades']>=30 and x['drawdown']<=.10 and x['full_horizon'] for seed in (42,43,44) for x in rows[c.cell(seed,True)].values())
    decision=('INSUFFICIENT_TRAINING_SUPPORT' if not support else 'INSUFFICIENT_EVALUATION_SUPPORT' if not eval_support else
              'NO_CONSISTENT_CLOSE_IMPROVEMENT' if not all(x['passed'] for x in relative.values()) else
              'IMPROVEMENT_WITHOUT_PROFITABILITY' if not absolute else 'EXPLORATORY_DEVELOPMENT_CANDIDATE_REQUIRES_CONFIRMATION')
    return dict(decision=decision,training_support=support,evaluation_support=eval_support,relative=relative,absolute=absolute,rows=rows,counts=counts)

def readout():
    rows={c.cell(s,a):{} for s,a in c.CELLS}; counts={}; fits={}; transitions=0
    for job in c.jobs():
        folder=c.OUT/'jobs'/f"{job['index']:03d}"; c.verify_job(folder,job)
        if job['kind']=='fit':
            initial=c.read(folder/'initial.json'); final=c.read(folder/'final.json')
            c.check(final['steps']==c.FIT_STEPS and final['updates']==64 and final['adam']<=5120 and initial['empty_adam'], 'Saved fit endpoint')
            key=c.cell(job['seed'],job['arm']); counts[key]=c.read(folder/'counts.json'); fits[key]=folder
            c.check(counts[key]['transitions']==c.FIT_STEPS, 'Fit telemetry endpoint')
            transitions+=c.FIT_STEPS
        else:
            summary=c.read(folder/'summary.json'); trades=c.read(folder/'trades.json')
            with np.load(folder/'trace.npz',allow_pickle=False) as arrays: verify_literal(summary,arrays,trades)
            transitions+=summary['steps']
            if job['kind']=='repeat': compare_repeat(c.OUT/'jobs'/f"{job['original']:03d}",folder)
            elif job['kind']=='eval': rows[c.cell(job['seed'],job['arm'])][f"{job['block']}/{job['cost']}/{job['mode']}"]=summary
            else: c.check(summary['net']==0 and summary['trades']==0, 'Saved HOLD')
    for seed in (42,43,44):
        on=fits[c.cell(seed,True)]; off=fits[c.cell(seed,False)]
        c.check(c.read(on/'initial.json')['weights']==c.read(off/'initial.json')['weights'], 'Saved initial pairing')
        for xs,ys in zip(c.read(on/'schedules.json'),c.read(off/'schedules.json')):
            n=min(len(xs),len(ys)); c.check(xs[:n]==ys[:n], 'Reset ordinal pairing')
    c.check(transitions<=8186656, 'Total transition allocation')
    result=classify(rows,counts); result.update(actual_transitions=transitions,verification='Primary saved-array verification; not independent model replay')
    c.save(c.OUT/'result.json',result)
    return result

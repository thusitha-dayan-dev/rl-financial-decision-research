"""Bounded saved-action replay, frozen-state branches and descriptive readout."""
from pathlib import Path
import copy, gzip, hashlib, json, os, pickle, shutil, sys, time, traceback
HERE=Path(__file__).resolve().parent
BTC=HERE.parent
ROOT=HERE.parents[4]
DESIGN=BTC/'eligible_wait_design'
sys.path.insert(0,str(BTC/'runtime'))
import numpy as np
import pandas as pd
import psutil
import torch
from research_access import require_access
from research.ppo_calendar_history.candles import CalendarHistory
from research.ppo_quarter_hour_detail import jobs
from research.reward_alignment_execution.adapter import MandateEnv, make_vec
from research.ppo_quarter_hour_detail.timing import NextClose

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_text())
def save(name,obj):
    (HERE/name).write_text(json.dumps(obj,indent=2,allow_nan=False,default=lambda x:x.item() if isinstance(x,np.generic) else str(x))+'\n')
def state(raw):
    return copy.deepcopy({k:v for k,v in vars(raw).items() if not isinstance(v,(np.ndarray,pd.DataFrame,pd.Index))})
def restore(raw,s):
    twin=copy.copy(raw)
    twin.__dict__={k:v for k,v in vars(raw).items() if isinstance(v,(np.ndarray,pd.DataFrame,pd.Index))}
    twin.__dict__.update(copy.deepcopy(s))
    return twin
def rank_key(seed,block,cost,mandate,request):
    return hashlib.sha256(f'eligible-wait-v1|{seed}|{block}|{cost}|{mandate}|{request}'.encode('ascii')).hexdigest()

class Budget:
    def __init__(self):
        self.start=time.monotonic();self.replay=0;self.branch=0;self.peak=0;self.phase='generated checks'
    def check(self):
        self.peak=max(self.peak,psutil.Process().memory_info().rss)
        assert time.monotonic()-self.start<3600,'Wall budget'
        assert self.replay<=350208 and self.branch<=2590272,'Step budget'
        assert self.peak<4*1024**3,'Memory budget'
        size=sum(p.stat().st_size for p in HERE.rglob('*') if p.is_file())
        assert size<512*1024**2,'Output budget'
    def receipt(self):
        return dict(phase=self.phase,replay_steps=self.replay,branch_steps=self.branch,elapsed_seconds=time.monotonic()-self.start,peak_rss=self.peak)
    def tick(self,**extra):
        self.check();save('status.json',dict(self.receipt(),**extra));print(json.dumps(dict(self.receipt(),**extra)),flush=True)

def branch(raw,side,budget):
    snapshot=state(raw); twin=restore(raw,snapshot)
    start=twin.current_step
    assert not twin.positions and start+96<=twin.mandate_end
    twin.mandate_end=twin.session_end=start+96
    equity=float(twin._get_equity(start)); before=len(twin.episode_trades)
    for age in range(96):
        budget.branch+=1
        _,_,done,truncated,info=twin.step(side if age==0 else 0)
        if age==0: assert info['opportunity']['opened']==1 and info['opportunity']['eligible']
        if len(twin.episode_trades)>before:
            trade=twin.episode_trades[-1]
            cash=float(info['equity']-equity)
            assert trade['entry_step']==start and trade['direction']==(1 if side==1 else -1)
            assert not twin.positions and abs(cash-trade['pnl'])<=.005
            assert abs(trade['gross_pnl']-trade['fees']-trade['funding']-trade['pnl'])<=.005
            assert pickle.dumps(state(raw))==pickle.dumps(snapshot),'Branch mutated original'
            return dict(cash=cash,bps=10000*cash/equity,starting_equity=equity,**{k:trade[k] for k in ['quantity','fees','funding','gross_pnl','pnl','step','entry_step','reason']})
        assert not done and not truncated
    raise AssertionError('Unsettled branch')

def generated(budget):
    frame=pd.DataFrame({**{f'feature_{i}':np.zeros(1200) for i in range(60)},'open':100.,'high':100.,'low':100.,'close':100.,'ATR_14':2.,'funding_event':0.,'funding_rate_event':0.,'funding_mark_price':0.},index=pd.date_range('2000-01-01',periods=1200,freq='15min',tz='UTC'))
    frame.loc[frame.index[2],['funding_event','funding_rate_event','funding_mark_price']]=[1,.001,100]
    env=MandateEnv(frame);env.reset();env.step(0)
    t=time.monotonic();n=budget.branch
    values=[branch(env,side,budget) for side in (1,2)]
    assert values[0]['funding']>0 and values[1]['funding']<0
    assert all(v['step']==97 and v['reason']=='mandate_end' for v in values)
    twin=restore(env,state(env)); twin.step(1)
    _,_,_,_,info=twin.step(0)
    assert not info['opportunity']['eligible']
    twin.positions=[];twin.last_exit_step=twin.current_step
    _,_,_,_,info=twin.step(1);assert not info['opportunity']['eligible'] and info['opportunity']['opened']==0
    # A new entry at a funding event does not pay that same-bar event.
    env.reset();env.step(0);env.step(0)
    event_branch=branch(env,1,budget);assert event_branch['funding']==0
    delayed=NextClose(make_vec(frame,horizon=128))
    delayed.reset();_,_,_,infos=delayed.step(np.array([1]));assert infos[0]['opportunity']['opened']==0
    _,_,_,infos=delayed.step(np.array([0]));assert infos[0]['due_action']==1 and infos[0]['opportunity']['opened']==1
    delayed.close();env.close()
    seconds_per_step=(time.monotonic()-t)/(budget.branch-n)
    estimate=seconds_per_step*(2590272+350208)*2
    assert estimate<3500,'Generated timing cannot admit fixed budget'
    save('generated_checks.json',dict(passed=True,checks=['clone isolation','both sides','96-bar settlement','signed funding','entry funding exclusion','occupied/cooldown eligibility','request-to-next-close timing'],branch_steps=budget.branch,conservative_estimated_seconds=estimate))

def admission():
    assert psutil.virtual_memory().available>=6*1024**3
    assert shutil.disk_usage(HERE).free>=2*1024**3
    current=os.getpid(); conflicts=[]
    for p in psutil.process_iter(['pid','name','cmdline']):
        if p.info['pid']!=current and 'python' in (p.info['name'] or '').lower():
            cmd=' '.join(p.info['cmdline'] or [])
            if 'eligible_wait_execution' in cmd or ('Final-ml' in cmd and any(x in cmd for x in [' train','market.py','run.py'])): conflicts.append(p.info)
    assert not conflicts,conflicts
    save('admission.json',dict(pid=current,available_memory=psutil.virtual_memory().available,disk_free=shutil.disk_usage(HERE).free,conflicts=conflicts))

def prepare():
    manifest=read(BTC/'inputs.json')
    require_access(ROOT/manifest['source'],'development',ROOT/'research/data_use_registry.json')
    inputs={}
    for name,digest in manifest['runtime'].items():
        p=BTC/'runtime'/name;assert sha(p)==digest;inputs[p.relative_to(ROOT).as_posix()]=digest
    data=BTC.parents[1]/'data/btc_hourly'
    for name,digest in manifest['files'].items():
        p=data/name;assert sha(p)==digest;inputs[p.relative_to(ROOT).as_posix()]=digest
    census=read(DESIGN/'inventory_verification.json')
    members=[]
    for seed in (42,43,44):
        p=BTC/f'run/{seed}/final.pkl';assert sha(p)==read(BTC/f'run/{seed}/final.json')['scaler']
        inputs[p.relative_to(ROOT).as_posix()]=sha(p)
        for block in (1,2,3):
            for cost in (0,1):
                for mandate in range(19):
                    stem=BTC/f'run/{seed}/b{block}_c{cost}_m{mandate:02d}'
                    p=stem.with_suffix('.npz');name=p.relative_to(ROOT).as_posix();assert sha(p)==census['inputs'][name];inputs[name]=sha(p)
                    ledger=read(stem.with_suffix('.json'));inputs[stem.with_suffix('.json').relative_to(ROOT).as_posix()]=sha(stem.with_suffix('.json'))
                    with np.load(p,allow_pickle=False) as f: arrays={k:f[k] for k in f.files}
                    jobs.verify_trace(ledger['summary'],arrays,ledger['trades'],mandate*1024)
                    eligible=[(int(e[0]),int(e[2])) for e in arrays['execution'] if e[4] and e[0]+96<=(mandate+1)*1024]
                    waits=[u for u,a in eligible if a==0]
                    selected=set(sorted(waits,key=lambda u:(rank_key(seed,block,cost,mandate,u-1),u))[:32])
                    for u,a in eligible:
                        members.append(dict(seed=seed,block=block,cost=cost,mandate=mandate,request=u-1,fill=u,side=a,stratum='wait' if a==0 else 'entry',selected=a!=0 or u in selected,weight=len(waits)/len(selected) if a==0 and selected else 1,hash=rank_key(seed,block,cost,mandate,u-1)))
    df=pd.DataFrame(members);assert len(df)==134959 and (df.side!=0).sum()==2547
    df.to_csv(HERE/'membership.csv',index=False)
    selection=df[df.selected].copy();assert len(selection)<=13491
    for p in [Path(__file__),DESIGN/'protocol.md',BTC/'inputs.json',ROOT/'research/data_use_registry.json',HERE/'membership.csv']:
        inputs[p.relative_to(ROOT).as_posix()]=sha(p)
    save('selection.json',dict(rows=len(selection),wait_rows=int((selection.side==0).sum()),entry_rows=2547,inputs=inputs))
    return manifest,data,selection,inputs

def load_block(block,manifest,data):
    frame=pd.read_parquet(data/f'dev{block}.parquet')
    with np.load(data/f'dev{block}.npz') as f:
        view=CalendarHistory(pd.to_datetime(f['days'],utc=True),f['features'],f['available'])
    assert jobs.identity(view,'hourly',frame.index)==manifest['tables'][str(block)]['hourly']
    return frame,view

def replay(manifest,data,selection,budget):
    budget.phase='full native parity and state capture'
    snapshots={};parity=[]
    for block in (1,2,3):
        frame,view=load_block(block,manifest,data)
        for seed in (42,43,44):
            for cost in (0,1):
                env=jobs.environment(frame,view,seed,False,cost,BTC/f'run/{seed}/final.pkl')
                raw=env.normalizer.venv.envs[0];states=[]
                try:
                    for mandate in range(19):
                        stem=BTC/f'run/{seed}/b{block}_c{cost}_m{mandate:02d}'
                        ledger=read(stem.with_suffix('.json'))
                        with np.load(stem.with_suffix('.npz')) as f: trace={k:f[k] for k in f.files}
                        part=selection[(selection.seed==seed)&(selection.block==block)&(selection.cost==cost)&(selection.mandate==mandate)]
                        selected={int(r.fill):r._asdict() for r in part.itertuples(index=False)}
                        env.set_options({'start':1024*mandate});env.reset()
                        for t,action in enumerate(trace['actions']):
                            u=raw.current_step
                            if u in selected:
                                assert not raw.positions
                                states.append((selected[u],str(frame.index[u-1]),state(raw)))
                            budget.replay+=1
                            _,reward,done,infos=env.step(np.array([action]));info=infos[0]
                            assert info['equity']==trace['equity'][t+1] and reward[0]==trace['rewards'][t]
                            assert info['funding_paid']==trace['funding'][t+1] and bool(done[0])==(t==1023)
                        assert info['episode_trades']==ledger['trades']
                        np.testing.assert_array_equal(env.trace,trace['execution'])
                        parity.append(dict(seed=seed,block=block,cost=cost,mandate=mandate,passed=True))
                        budget.check()
                    name=f'states_s{seed}_b{block}_c{cost}.pkl.gz'
                    with gzip.open(HERE/name,'wb') as out: pickle.dump(states,out,protocol=5)
                    snapshots[name]=sha(HERE/name)
                    budget.tick(verified_mandates=len(parity),captured_states=len(states))
                finally:env.close()
    assert budget.replay==350208 and len(parity)==342
    save('native_parity.json',dict(passed=True,mandates=parity,snapshots=snapshots))
    return snapshots

def outcomes(manifest,data,snapshots,budget):
    budget.phase='isolated branch outcomes';output=[]
    previous=read(BTC/'feature_outcomes/verification.json')['inputs']
    for block in (1,2,3):
        frame,_=load_block(block,manifest,data)
        for seed in (42,43,44):
            for cost in (0,1):
                name=f'states_s{seed}_b{block}_c{cost}.pkl.gz';assert sha(HERE/name)==snapshots[name]
                with gzip.open(HERE/name,'rb') as f: states=pickle.load(f)
                raw=MandateEnv(frame,seed=seed,stress=cost);raw.reset()
                oldpath=BTC/f'wait_audit/s{seed}_b{block}_c{cost}.csv'
                assert sha(oldpath)==previous[oldpath.relative_to(ROOT).as_posix()]
                old=pd.read_csv(oldpath).set_index(['mandate','fill'])
                rows=[]
                try:
                    for i,(meta,timestamp,s) in enumerate(states):
                        original=restore(raw,s); row={**meta,'request_time':timestamp}
                        for side,label in [(1,'long'),(2,'short')]:
                            value=branch(original,side,budget)
                            row.update({label+'_'+k:v for k,v in value.items()})
                            if meta['side']!=0:
                                assert abs(value['cash']-old.loc[(meta['mandate'],meta['fill']),label])<=.005
                        rows.append(row)
                        if i%32==0:budget.check()
                    pd.DataFrame(rows).to_csv(HERE/f'outcomes_s{seed}_b{block}_c{cost}.csv',index=False)
                    output.extend(rows);budget.tick(completed_cells=len(list(HERE.glob('outcomes_*.csv'))),rows=len(output))
                finally:raw.close()
    assert len(output)==read(HERE/'selection.json')['rows']
    return pd.DataFrame(output)

def describe(df):
    rows=[]
    for key,g in df.groupby(['seed','block','cost','stratum']):
        w=g.weight.to_numpy();l=g.long_bps.to_numpy();s=g.short_bps.to_numpy()
        def avg(v):return float(np.average(v,weights=w))
        def quant(v,q):
            order=np.argsort(v,kind='stable');return float(v[order][np.searchsorted(np.cumsum(w[order]),q*w.sum(),side='left')])
        rows.append(dict(zip(['seed','block','cost','stratum'],key))|dict(sample_rows=len(g),population=float(w.sum()),unique_timestamps=g.request_time.nunique(),long_mean_bps=avg(l),short_mean_bps=avg(s),both_loss_fraction=avg((l<=0)&(s<=0)),any_positive_fraction=avg((l>0)|(s>0)),hindsight_mean_bps=avg(np.maximum(0,np.maximum(l,s))),long_median_bps=quant(l,.5),short_median_bps=quant(s,.5),long_q10_bps=quant(l,.1),short_q10_bps=quant(s,.1),long_q90_bps=quant(l,.9),short_q90_bps=quant(s,.9),original_chosen_cash=float(np.where(g.side==1,g.long_cash,np.where(g.side==2,g.short_cash,0)).sum())))
    return pd.DataFrame(rows)

def verify_and_report(df,inputs,budget):
    saved=pd.concat([pd.read_csv(p) for p in sorted(HERE.glob('outcomes_*.csv'))],ignore_index=True)
    keys=['seed','block','cost','mandate','fill']
    assert not saved.duplicated(keys).any()
    members=pd.read_csv(HERE/'membership.csv');selected=members[members.selected]
    pd.testing.assert_frame_equal(saved[keys].sort_values(keys).reset_index(drop=True),selected[keys].sort_values(keys).reset_index(drop=True),check_dtype=False)
    for label in ['long','short']:
        np.testing.assert_allclose(saved[label+'_bps'],10000*saved[label+'_cash']/saved[label+'_starting_equity'],atol=1e-10)
        np.testing.assert_allclose(saved[label+'_cash'],saved[label+'_pnl'],atol=.005,rtol=0)
        assert np.isfinite(saved.select_dtypes('number')).all().all()
    cells=describe(saved);cells.to_csv(HERE/'cells.csv',index=False)
    for key,g in members.groupby(['seed','block','cost','stratum']):
        r=cells[(cells.seed==key[0])&(cells.block==key[1])&(cells.cost==key[2])&(cells.stratum==key[3])].iloc[0]
        assert abs(r.population-len(g))<1e-7
    saved['utc_week']=pd.to_datetime(saved.request_time,utc=True).dt.strftime('%G-W%V')
    weekly=[]
    for week,g in saved.groupby('utc_week'):
        d=describe(g);d['utc_week']=week;weekly.append(d)
    pd.concat(weekly).to_csv(HERE/'weekly.csv',index=False)
    for name,digest in inputs.items():assert sha(ROOT/name)==digest,name
    wait=cells[cells.stratum=='wait'];entry=cells[cells.stratum=='entry']
    lines=['# Eligible WAIT opportunity diagnostic','', '**COVERAGE_DIAGNOSTIC_COMPLETE.** This is a population-coverage diagnostic, not a profitable strategy or sequential return.', '',f'{len(saved)} sampled/full-entry memberships; {int((saved.side==0).sum())} sampled WAIT, 2,547 complete entries. WAIT weights represent 132,412 eligible WAIT memberships. All 342 original mandate paths passed native parity; existing entry side labels reproduced within 0.005 USDT.', '', '| Seed | Block | Cost | WAIT sample | WAIT mean LONG bps | WAIT mean SHORT bps | WAIT any-positive | Entry any-positive |','|---|---|---|---:|---:|---:|---:|---:|']
    for r in wait.itertuples():
        e=entry[(entry.seed==r.seed)&(entry.block==r.block)&(entry.cost==r.cost)].iloc[0]
        lines.append(f'| {r.seed} | {r.block} | {r.cost} | {r.sample_rows} | {r.long_mean_bps:.3f} | {r.short_mean_bps:.3f} | {r.any_positive_fraction:.3f} | {e.any_positive_fraction:.3f} |')
    positive=int(((wait.long_mean_bps>0)|(wait.short_mean_bps>0)).sum())
    lines+=['',f'At least one constant direction has positive estimated WAIT mean in {positive}/18 cells. Directions above are descriptive after observing outcomes, not selected rules. Positive hindsight maxima do not identify observable entry signals.', '', 'Original WAIT outcomes are a weighted deterministic hash sample, with shared timestamps and overlapping 96-bar horizons. Costs use separate original state paths. Branch cash depends on original account size; bps normalize by starting equity. No summed portfolio-profit claim, new predictor, causal attribution or reserved holdout confirmation.', '', 'Decision: retain this coverage evidence; no sequential candidate is selected and no RL fit/promotion is justified by hindsight opportunities. A new candidate requires a substantive causal economic premise and a separately frozen protocol. Internal generated, native parity and saved arithmetic checks passed; independent review remains pending before promotion.', '', '[Cells](cells.csv) · [Weekly summaries](weekly.csv) · [Selection](selection.json) · [Native parity](native_parity.json) · [Verification](verification.json) · [Protocol](../eligible_wait_design/protocol.md)']
    (HERE/'report.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    save('verification.json',dict(passed=True,scope='Internal generated/native/saved-result checks; not independent review',rows=len(saved),cells=len(cells),unique_timestamps=saved.request_time.nunique(),repeated_timestamp_memberships=len(saved)-saved.request_time.nunique(),positive_wait_constant_direction_cells=positive,budget=budget.receipt()))

def main():
    assert not (HERE/'selection.json').exists(),'Exclusive run only'
    torch.set_num_threads(1);budget=Budget()
    try:
        admission();generated(budget)
        manifest,data,selection,inputs=prepare();budget.tick(selected_rows=len(selection))
        snapshots=replay(manifest,data,selection,budget)
        save('readiness.json',dict(passed=True,scope='Generated checks, fixed membership, resource admission and all 342 native paths; branch outcomes now admitted',budget=budget.receipt(),source_sha256=sha(Path(__file__))))
        df=outcomes(manifest,data,snapshots,budget)
        verify_and_report(df,inputs,budget)
        budget.phase='complete';budget.tick(decision='COVERAGE_DIAGNOSTIC_COMPLETE')
        save('completion.json',dict(state='complete',decision='COVERAGE_DIAGNOSTIC_COMPLETE',budget=budget.receipt(),files={p.name:sha(p) for p in HERE.iterdir() if p.is_file() and p.name!='completion.json'}))
    except BaseException:
        save('failure.json',dict(error=traceback.format_exc(),budget=budget.receipt()))
        raise

if __name__=='__main__':main()

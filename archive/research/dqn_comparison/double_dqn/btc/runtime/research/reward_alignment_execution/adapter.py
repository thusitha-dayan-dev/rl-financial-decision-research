"""Finite mandate, fixed rewards; consumes explicitly supplied in-memory frames."""
from pathlib import Path
import hashlib
import json
from unittest.mock import patch
import numpy as np
import pandas as pd
from gymnasium import spaces
from stable_baselines3.common.vec_env import DummyVecEnv
from selective_normalization import MarketVecNormalize
from research.reward_alignment_execution.execution_base import ExecutionBase

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
HORIZON=1024

def verify_sources():
    for name,digest in json.loads((HERE/'source_pins.json').read_text()).items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=digest:
            raise ValueError('Changed source: '+name)

def starts_for(index,horizon):
    if horizon<1 or len(index)<=horizon: raise ValueError('Insufficient mandate rows')
    index=pd.DatetimeIndex(index)
    if index.hasnans or not index.is_unique or not index.is_monotonic_increasing:
        raise ValueError('Invalid mandate index')
    bad=np.r_[0,np.cumsum(np.diff(index.as_unit('ns').asi8)!=900_000_000_000)]
    return np.flatnonzero(bad[horizon:]-bad[:-horizon]==0)

class MandateEnv(ExecutionBase):
    def __init__(self,frame,seed=42,rank=0,training=False,stress=0,*,horizon=HORIZON):
        self.horizon=int(horizon); self.study_seed=seed; self.rank=rank
        self.training_study=training; self.ordinal=0; self.schedules=[]
        self.starts=starts_for(frame.index,self.horizon)
        if not len(self.starts):raise ValueError('No contiguous full mandate')
        self.mandate_end=None
        # Constructor API accepts paths. Existing adapter file is only an existence
        # sentinel; the scoped reader supplies this frame and refuses any other path.
        # No os.path.exists override, no disk market reader, no historical guards.
        def supplied(path,*args,**kwargs):
            if str(path)!=str(HERE/'adapter.py'):raise ValueError('Unexpected constructor read')
            return frame.copy(deep=True)
        with patch('trading_env.pd.read_parquet',side_effect=supplied):
            super().__init__(str(HERE/'adapter.py'),random_start=False,start_step=int(self.starts[0]),
                fixed_episode_length=self.horizon,partial_fill_prob=0,leverage=3,max_positions=1,
                min_holding_steps=48,reentry_cooldown_steps=48,entry_cost_penalty=0,
                funding_mode='historical',transaction_fee=.0005,maker_fee=.0002)
        if self.n_market_features!=60:raise ValueError('Market schema width')
        self.n_account_features=22;self.obs_shape=82
        self.observation_space=spaces.Box(-np.inf,np.inf,shape=(82,),dtype=np.float32)
        self.friction_mult=2. if stress else 1.

    def reset(self,*,seed=None,options=None):
        rng=np.random.default_rng(np.random.SeedSequence([self.study_seed,self.rank,self.ordinal]))
        selected=int(rng.choice(self.starts)) if self.training_study else int((options or {}).get('start',0))
        if selected not in self.starts:raise ValueError('Start crosses gap or mandate boundary')
        self.start_step=selected
        actual_seed=int(rng.integers(0,2**31-1)) if seed is None else seed
        self.mandate_end=None
        super().reset(seed=actual_seed)
        self.mandate_end=selected+self.horizon
        self.session_end=self.mandate_end
        self.schedules.append(dict(ordinal=self.ordinal,start=selected,seed=actual_seed))
        self.ordinal+=1
        return self._get_obs(),self._get_info()

    def _get_obs(self):
        base=super()._get_obs()
        if base.shape!=(77,):raise ValueError('Parent observation changed')
        remaining=(self.horizon-self.episode_step_counter)/self.horizon
        return np.r_[base,np.zeros(4,dtype=np.float32),np.float32(remaining)].astype(np.float32)

    def _close_position(self,pos,price,reason):
        if self.current_step==self.mandate_end and reason in ('data_gap','data_end'):
            reason='mandate_end'
        return super()._close_position(pos,price,reason)

    def step(self,action):
        equity=float(self._get_equity(self.current_step))
        eligible=(not self.positions and self.current_step-self.last_exit_step>=48
                  and self.balance>=equity*.08*(1+3*.0005+.02))
        occupied=bool(self.positions)
        step=int(self.current_step);opened_before=self.trades_count
        obs,reward,terminated,truncated,info=super().step(action)
        if self.current_step==self.mandate_end:
            if not terminated or truncated or self.positions:raise RuntimeError('Mandate settlement failed')
            if self.episode_end_reason in ('data_gap','data_end'):self.episode_end_reason='mandate_end'
            info=self._get_info()
        info['opportunity']=dict(eligible=eligible,occupied=occupied,step=step,
            opened=self.trades_count-opened_before,rank=self.rank,ordinal=self.ordinal-1)
        return obs,reward,terminated,truncated,info

    def _log_realtime_trade(self,msg):pass

class FixedRewardNormalize(MarketVecNormalize):
    def __init__(self,venv,**kwargs):
        super().__init__(venv,norm_obs=True,norm_reward=False,clip_obs=5.,gamma=.999,epsilon=1e-8,**kwargs)
    def _update_reward(self,reward):
        # VecNormalize otherwise updates ret_rms even when norm_reward=False.
        return None
    def normalize_reward(self,reward):
        if self.norm_reward:raise RuntimeError('Reward normalization forbidden')
        return np.array(reward,copy=True)
    def set_venv(self,venv):
        if venv.observation_space.shape!=(82,) or any(n!=22 for n in venv.get_attr('n_account_features')):
            raise ValueError('Saved mandate schema mismatch')
        super().set_venv(venv)

def make_vec(frame,seed=42,training=False,n_envs=1,stress=0,normalizer=None,horizon=HORIZON):
    vec=DummyVecEnv([lambda rank=i:MandateEnv(frame,seed,rank,training,stress,horizon=horizon) for i in range(n_envs)])
    try:
        norm=FixedRewardNormalize(vec) if normalizer is None else FixedRewardNormalize.load(normalizer,vec)
        if (type(norm) is not FixedRewardNormalize or norm.norm_reward or norm.n_market_features!=60
                or not norm.norm_obs or norm.clip_obs!=5 or norm.gamma!=.999 or norm.epsilon!=1e-8):
            raise ValueError('Fixed reward normalizer contract')
    except BaseException:
        vec.close();raise
    norm.training=training
    return norm

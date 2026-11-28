"""Native PPO with telemetry only; shared reviewed environment bodies."""
import copy
import importlib.util
import json
import os
import random
import sys
import time
import numpy as np
import pandas as pd
import torch
from sb3_contrib import RecurrentPPO
from stable_baselines3.common.vec_env import DummyVecEnv
from stable_baselines3.common.callbacks import BaseCallback
import common as c

sys.path.insert(0, str(c.ROOT))
spec = importlib.util.spec_from_file_location('ppo_close_native', c.ROOT/'research/close_exit_screen/native.py')
bridge = importlib.util.module_from_spec(spec); sys.modules[spec.name] = bridge; spec.loader.exec_module(bridge)
native = bridge.native
from custom_networks import CryptoSotaFeatureExtractor

def setup():
    torch.set_num_threads(1)
    if torch.get_num_interop_threads() != 1: torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)

def load_data():
    from research_access import require_access
    require_access(c.DATA, 'development')
    c.check(c.sha(c.DATA) == c.DATA_SHA and c.sha(c.TRANSFORM) == c.TRANSFORM_SHA, 'Data/transform identity')
    frame = pd.read_parquet(c.DATA)
    c.check(len(frame) == 132938, 'TRAIN rows')
    dates = pd.to_datetime(frame.index, utc=True)
    for r in c.read(c.ROOT/'research/data_use_registry.json')['calendar_reservations']:
        lo = pd.Timestamp(r['start_utc'], tz='UTC'); hi = pd.Timestamp(r['end_utc'], tz='UTC') + pd.Timedelta(days=1)
        c.check(not ((dates >= lo) & (dates < hi)).any(), 'Reserved calendar overlap')
    native.configure(pd.read_parquet(c.TRANSFORM), c.TRANSFORM_SHA)
    # Full evaluation requires the preregistered contiguous blocks, not silently shorter sessions.
    for a, b in c.BLOCKS[1:]:
        c.check((np.diff(dates[a:b].asi8) == 900000000000).all(), 'Evaluation block gap')
    return frame

def make_vec(frame, seed, arm, training, n_envs=1, cost=0, normalizer=None):
    frame = native.transform.apply(frame, native.legacy._artifact, False)
    vec = DummyVecEnv([lambda rank=rank: bridge.CloseCapabilityEnv(frame, seed, rank, training, cost,
                allow_discretionary_close=arm) for rank in range(n_envs)])
    if not training:
        vec.env_method('require_contiguous_evaluation')
    if normalizer is None:
        norm = native.RiskNormalize(vec, norm_obs=True, norm_reward=training, clip_obs=5., clip_reward=10., gamma=.999, epsilon=1e-8)
    else:
        norm = native.RiskNormalize.load(normalizer, vec)
        c.check(type(norm) is native.RiskNormalize and norm.risk_on is False and norm.risk_schema == native.SCHEMA,
                'Normalizer type/schema')
        c.check(norm.n_market_features == 60 and norm.clip_obs == 5 and norm.clip_reward == 10 and norm.gamma == .999 and norm.epsilon == 1e-8 and norm.norm_obs, 'Normalizer settings')
    norm.training = training; norm.norm_reward = training
    return norm

def weights(m):
    import hashlib
    h = hashlib.sha256()
    for name, value in sorted(m.policy.state_dict().items()):
        h.update(name.encode()); h.update(value.detach().cpu().numpy().tobytes())
    return h.hexdigest()

def rms(norm):
    return {a: {b: np.array(getattr(getattr(norm, a), b), copy=True) for b in ('mean', 'var', 'count')} for a in ('obs_rms', 'ret_rms')}

def same_rms(a, b):
    return all(np.array_equal(a[x][y], b[x][y]) for x in a for y in a[x])

class ObservedPPO(RecurrentPPO):
    def _excluded_save_params(self):
        return super()._excluded_save_params() + ['observer']
    def train(self):
        super().train()
        self.update_count = getattr(self, 'update_count', 0) + 1
        if getattr(self, 'observer', None): self.observer.completed_update()

def new_model(env, seed, mechanical=False):
    kwargs = dict(features_extractor_class=CryptoSotaFeatureExtractor,
        features_extractor_kwargs=dict(n_market_features=60, n_account_features=21, n_time_features=4, features_dim=128, use_attention=False),
        net_arch=dict(pi=[128,128], vf=[128,128]), optimizer_kwargs=dict(weight_decay=1e-4, eps=1e-8, betas=(.9,.999)),
        lstm_hidden_size=128, n_lstm_layers=1, shared_lstm=False, enable_critic_lstm=True)
    m = ObservedPPO('MlpLstmPolicy', env, seed=seed, device='cpu', policy_kwargs=kwargs,
        n_steps=8 if mechanical else 2048, batch_size=8 if mechanical else 2048,
        n_epochs=1 if mechanical else 10, learning_rate=3e-5, gamma=.999, gae_lambda=.95,
        clip_range=.15, ent_coef=.03, vf_coef=.5, max_grad_norm=.5, target_kl=.05)
    c.check(sum(p.numel() for p in m.policy.parameters()) == 488676 and not m.policy.optimizer.state, 'Fresh model contract')
    m.update_count = 0; m.adam_count = 0
    return m

def pair_save(folder, stem, m, env, seed, arm):
    py = random.getstate(); npstate = np.random.get_state(); ts = torch.get_rng_state().clone()
    m.save(folder/(stem+'.zip')); env.save(folder/(stem+'.pkl'))
    c.check(random.getstate() == py and np.array_equal(np.random.get_state()[1], npstate[1]) and
            np.random.get_state()[2:] == npstate[2:] and torch.equal(ts, torch.get_rng_state()), 'Saving consumed scientific RNG')
    c.save(folder/(stem+'.json'), dict(seed=seed, arm=arm, steps=m.num_timesteps, updates=m.update_count,
        adam=m.adam_count, weights=weights(m), model=c.sha(folder/(stem+'.zip')), normalizer=c.sha(folder/(stem+'.pkl')),
        manifest=c.sha(c.HERE/'manifest.json'), empty_adam=not bool(m.policy.optimizer.state)))

class Recorder(BaseCallback):
    def __init__(self, folder, clock=None):
        super().__init__(); self.folder=folder; self.clock=clock; self.start=time.monotonic()
        self.counts=dict(transitions=0, eligible=0, occupied=0, entries=0, close_requests=0, closes=0)
    def _on_step(self):
        for info in self.locals['infos']:
            e=info['entry_metadata']; m=info['management_metadata']
            self.counts['transitions'] += 1; self.counts['eligible'] += int(e['eligible'])
            self.counts['occupied'] += int(m['direction'] != 0); self.counts['entries'] += e['opened']
            self.counts['close_requests'] += int(m['close_requested']); self.counts['closes'] += int(m['close_executed'])
        if self.num_timesteps % 1024 == 0:
            c.check(self.num_timesteps <= c.FIT_STEPS, 'Fit step cap')
            if self.clock: self.clock.boundary()
            c.save(self.folder/'live.json', dict(steps=self.num_timesteps, updates=self.model.update_count, adam=self.model.adam_count, counts=self.counts, elapsed=time.monotonic()-self.start))
        return True
    def completed_update(self):
        c.check(self.model.update_count <= 64 and self.model.adam_count <= 5120, 'Update/Adam cap')
        metrics={k:float(v) for k,v in self.model.logger.name_to_value.items() if isinstance(v,(int,float,np.number))}
        c.check(all(np.isfinite(list(metrics.values()))), 'Nonfinite optimizer metrics')
        row=dict(steps=self.num_timesteps, updates=self.model.update_count, adam=self.model.adam_count,
                 counts=dict(self.counts), metrics=metrics, elapsed=time.monotonic()-self.start)
        with (self.folder/'updates.jsonl').open('a',encoding='utf-8') as f: f.write(json.dumps(row,allow_nan=False)+'\n')
        print(f"UPDATE {self.model.update_count}/64 steps={self.num_timesteps} eligible={self.counts['eligible']} occupied={self.counts['occupied']} closes={self.counts['closes']}",flush=True)
        if self.clock: self.clock.boundary()

def attach_counter(m):
    def counted(opt, args, kwargs):
        m.adam_count += 1
        c.check(m.adam_count <= 5120, 'Adam work cap')
    return m.policy.optimizer.register_step_post_hook(counted)

def fit(frame, job, folder, clock):
    env=make_vec(frame,job['seed'],job['arm'],True,8)
    try:
        m=new_model(env,job['seed']); pair_save(folder,'initial',m,env,job['seed'],job['arm'])
        for other in c.jobs()[:job['index']]:
            if other['seed']==job['seed']:
                old=c.read(c.OUT/'jobs'/f"{other['index']:03d}"/'initial.json')
                c.check(old['weights']==weights(m) and old['empty_adam'], 'Paired initialization differs')
        rec=Recorder(folder,clock); m.observer=rec; hook=attach_counter(m)
        m.learn(total_timesteps=c.FIT_STEPS,callback=rec)
        hook.remove()
        c.check(m.num_timesteps==c.FIT_STEPS and m.update_count==64 and rec.counts['transitions']==c.FIT_STEPS, 'Exact fit endpoint')
        pair_save(folder,'final',m,env,job['seed'],job['arm'])
        c.save(folder/'counts.json',rec.counts); c.save(folder/'schedules.json',env.get_attr('schedules'))
    finally:
        env.close()

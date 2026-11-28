"""Simplified next-close target-inventory simulator for generated data only.

This is NOT the original mandate environment: it has no stop/target rules,
minimum holding time, cooldown, margin or historical funding reconstruction.
Actions target FLAT/LONG/SHORT. Original WAIT semantics differ.
"""
import gymnasium as gym
import numpy as np
from .features import FEATURES


class DelayedTradingEnv(gym.Env):
    metadata = {'render_modes': []}

    def __init__(self, frame, episode_steps=128, fee=.0005, slippage=.0002, exposure=.25):
        super().__init__()
        self.frame = frame.copy()
        self.prices = frame.close.to_numpy(dtype=float)
        self.features = frame[list(FEATURES)].to_numpy(dtype=np.float32)
        self.funding = frame.funding_rate.to_numpy(dtype=float)
        if len(frame) <= episode_steps or episode_steps < 1:
            raise ValueError('Insufficient rows for episode horizon')
        if not np.isfinite(self.features).all() or not np.isfinite(self.prices).all() or (self.prices <= 0).any() or not np.isfinite(self.funding).all():
            raise ValueError('Invalid frame')
        if not (0 <= fee < 1 and 0 <= slippage < 1 and 0 < exposure <= 1):
            raise ValueError('Invalid cost or exposure')
        self.horizon, self.fee, self.slippage, self.exposure = episode_steps, fee, slippage, exposure
        self.action_space = gym.spaces.Discrete(3)
        self.observation_space = gym.spaces.Box(-np.inf, np.inf, shape=(len(FEATURES)+1,), dtype=np.float32)

    def _obs(self):
        return np.r_[self.features[self.i], np.float32(self.side)].astype(np.float32)

    def reset(self, *, seed=None, options=None):
        super().reset(seed=seed)
        self.i = int((options or {}).get('start', 0))
        if self.i < 0 or self.i+self.horizon >= len(self.frame):
            raise ValueError('Invalid episode start')
        self.elapsed, self.side, self.units = 0, 0, 0.
        self.equity = 10_000.
        self.finished = False
        return self._obs(), {'equity': self.equity}

    def step(self, action):
        if self.finished:
            raise RuntimeError('Reset after episode completion')
        if not self.action_space.contains(action):
            raise ValueError('Invalid action')
        before = self.equity
        next_price = self.prices[self.i+1]
        # Existing inventory alone receives the intervening price move and funding.
        gross = self.units * (next_price-self.prices[self.i])
        funding = self.units * next_price * self.funding[self.i+1]
        self.equity += gross-funding
        self.i += 1
        self.elapsed += 1
        terminal = self.elapsed == self.horizon or self.equity <= 0
        # A request based on close t fills at close t+1, after marking old inventory.
        target = 0 if terminal else (0, 1, -1)[int(action)]
        turnover = 0.
        if target != self.side:
            new_units = target * max(self.equity, 0) * self.exposure / next_price
            turnover = abs(new_units-self.units)*next_price
            self.units, self.side = new_units, target
        fees = turnover*self.fee
        slippage_cost = turnover*self.slippage
        self.equity -= fees+slippage_cost
        self.finished = terminal or self.equity <= 0
        reward = 100*np.log(max(self.equity, 1e-8)/before)
        info = dict(equity=self.equity, gross=gross, fees=fees, slippage=slippage_cost,
                    funding=funding, net=self.equity-before, requested_action=int(action), position=self.side)
        return self._obs(), float(reward), self.finished, False, info

"""SB3-compatible market normalization with fixed-scale account observations.

Keep SB3's full-size RunningMeanStd for serialization/statistics synchronization,
but use only its market slice. Account statistics never affect policy inputs,
including terminal observations and inverse transforms. Reward scaling is the
unmodified VecNormalize implementation.
"""
import numpy as np
from gymnasium import spaces
from stable_baselines3.common.vec_env import VecNormalize


class MarketVecNormalize(VecNormalize):
    def __init__(self, venv, **kwargs):
        market_counts = venv.get_attr('n_market_features')
        account_counts = venv.get_attr('n_account_features')
        self.n_market_features = int(market_counts[0])
        if (len(set(market_counts)) != 1 or len(set(account_counts)) != 1
                or not isinstance(venv.observation_space, spaces.Box)
                or venv.observation_space.shape != (market_counts[0] + account_counts[0],)):
            raise ValueError('Market/account observation schema differs across environments')
        super().__init__(venv, **kwargs)

    def set_venv(self, venv):
        # VecNormalize.load bypasses __init__; check the saved slice on load too.
        if any(n != self.n_market_features for n in venv.get_attr('n_market_features')):
            raise ValueError('Saved market normalization slice differs from environment')
        super().set_venv(venv)

    def normalize_obs(self, obs):
        result = np.array(obs, dtype=np.float32, copy=True)
        if self.norm_obs:
            n = self.n_market_features
            result[..., :n] = np.clip(
                (obs[..., :n] - self.obs_rms.mean[:n])
                / np.sqrt(self.obs_rms.var[:n] + self.epsilon),
                -self.clip_obs, self.clip_obs,
            )
        return result

    def unnormalize_obs(self, obs):
        result = np.array(obs, copy=True)
        if self.norm_obs:
            n = self.n_market_features
            result[..., :n] = (obs[..., :n] * np.sqrt(self.obs_rms.var[:n] + self.epsilon)
                              + self.obs_rms.mean[:n])
        return result


def validate_market_normalizer(vec, raw_env=None):
    if not isinstance(vec, MarketVecNormalize):
        raise ValueError('Market-only observation normalization required; fresh training is required')
    if not vec.norm_obs or vec.clip_obs != 5.0:
        raise ValueError('Observation normalization settings differ from the policy contract')
    if raw_env is not None and vec.n_market_features != raw_env.n_market_features:
        raise ValueError('Market normalization slice differs from the policy contract')

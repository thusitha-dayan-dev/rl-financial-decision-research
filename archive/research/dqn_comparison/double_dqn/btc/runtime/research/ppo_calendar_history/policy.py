"""Calendar inputs outside the existing 82-feature normalizer."""
import numpy as np
import torch
from gymnasium import spaces
from stable_baselines3.common.vec_env import VecEnvWrapper
from torch import nn

from custom_networks import CryptoSotaFeatureExtractor
from research.reward_alignment_execution import adapter, runner
from .candles import DAILY_WIDTH, WIDTH

BASE = 82
ARMS = {"current": 0, "daily": DAILY_WIDTH, "daily_hourly": WIDTH}


class CalendarEnv(VecEnvWrapper):
    def __init__(self, normalized, history, frame_index, arm):
        self.visible = ARMS[arm]
        if normalized.observation_space.shape != (BASE,):
            raise ValueError("Expected normalized mandate observations")
        self.history = history
        self.rows = history.day_indices(frame_index)
        super().__init__(normalized, observation_space=spaces.Box(
            -np.inf, np.inf, shape=(BASE+WIDTH,), dtype=np.float32))

    def augment(self, obs, steps):
        result = np.zeros((len(steps), BASE+WIDTH), dtype=np.float32)
        result[:, :BASE] = obs
        if self.visible:
            result[:, BASE:BASE+self.visible] = self.history.features[self.rows[steps], :self.visible]
        return result

    def reset(self):
        obs = self.venv.reset()
        return self.augment(obs, self.venv.get_attr("current_step"))

    def step_wait(self):
        obs, rewards, dones, infos = self.venv.step_wait()
        for done, info in zip(dones, infos, strict=True):
            if done:
                terminal = info["terminal_observation"]
                info["terminal_observation"] = self.augment(terminal[None,:], [info["step"]])[0]
        return self.augment(obs, self.venv.get_attr("current_step")), rewards, dones, infos


def make_env(frame, history, arm, seed, training=False, n_envs=1, stress=0,
             normalizer=None, horizon=adapter.HORIZON):
    raw = adapter.make_vec(frame, seed, training, n_envs, stress, normalizer, horizon)
    try:
        return CalendarEnv(raw, history, frame.index, arm)
    except Exception:
        raw.close()
        raise


class CalendarExtractor(CryptoSotaFeatureExtractor):
    def __init__(self, observation_space, **kwargs):
        if observation_space.shape != (BASE+WIDTH,):
            raise ValueError("Unexpected calendar observation width")
        super().__init__(observation_space, **kwargs)
        self.calendar_projection = nn.Linear(WIDTH, self.features_dim, bias=False)

    def forward(self, observations):
        return super().forward(observations[:, :BASE]) + self.calendar_projection(observations[:, BASE:])


def make_model(env, seed):
    settings = runner.model_kwargs("D")
    settings["seed"] = seed
    settings["policy_kwargs"]["features_extractor_class"] = CalendarExtractor
    model = runner.ObservedPPO("MlpLstmPolicy", env, **settings)
    nn.init.zeros_(model.policy.features_extractor.calendar_projection.weight)
    return model

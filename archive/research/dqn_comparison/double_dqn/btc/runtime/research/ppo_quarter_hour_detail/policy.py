"""Small rollout observations with an externally bound, causal daily lookup."""
import numpy as np
import torch
from torch import nn
from gymnasium import spaces
from stable_baselines3.common.vec_env import VecEnvWrapper

from custom_networks import CryptoSotaFeatureExtractor
from research.ppo_calendar_history.policy import BASE
from .inputs import WIDTH


class CalendarIndex(VecEnvWrapper):
    def __init__(self, delayed, history, index):
        self.keys = history.day_indices(index) + 1  # zero is recurrent minibatch padding
        super().__init__(delayed, observation_space=spaces.Box(
            -np.inf, np.inf, shape=(BASE + 4,), dtype=np.float32))

    def attach(self, obs, steps):
        return np.column_stack((obs, self.keys[steps])).astype(np.float32)

    def reset(self):
        return self.attach(self.venv.reset(), self.venv.get_attr("current_step"))

    def step_wait(self):
        obs, rewards, dones, infos = self.venv.step_wait()
        for done, info in zip(dones, infos, strict=True):
            if done:
                info["terminal_observation"] = self.attach(
                    info["terminal_observation"][None, :], [info["step"]])[0]
        return self.attach(obs, self.venv.get_attr("current_step")), rewards, dones, infos


class QuarterExtractor(CryptoSotaFeatureExtractor):
    def __init__(self, observation_space, **kwargs):
        if observation_space.shape != (BASE + 4,):
            raise ValueError("Unexpected quarter-hour schema")
        super().__init__(observation_space, **kwargs)
        self.calendar = nn.Linear(WIDTH, self.features_dim, bias=False)
        self.pending = nn.Linear(3, self.features_dim, bias=False)
        self.register_buffer("table", None, persistent=False)

    def bind(self, history):
        table = torch.as_tensor(history.features, device=self.calendar.weight.device)
        if table.dtype != torch.float32 or table.ndim != 2 or table.shape[1] != WIDTH:
            raise ValueError("Wrong calendar lookup schema")
        self.table = torch.cat((table.new_zeros(1, WIDTH), table))

    def forward(self, obs):
        if self.table is None:
            raise RuntimeError("Bind the correct arm and timeline before policy use")
        keys, inverse = torch.unique(obs[:, -1].long(), return_inverse=True)
        detail = self.calendar(self.table.index_select(0, keys)).index_select(0, inverse)
        return super().forward(obs[:, :BASE]) + self.pending(obs[:, BASE:-1]) + detail

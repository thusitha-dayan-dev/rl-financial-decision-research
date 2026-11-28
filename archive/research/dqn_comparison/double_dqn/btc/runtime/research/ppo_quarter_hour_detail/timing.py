"""Queue requests for the following close; expose the pending request to PPO."""
import numpy as np
from gymnasium import spaces
from stable_baselines3.common.vec_env import VecEnvWrapper


class NextClose(VecEnvWrapper):
    def __init__(self, normalized):
        base = normalized.observation_space
        self.pending = np.zeros(normalized.num_envs, dtype=np.int64)
        self.one_hot = np.eye(3, dtype=np.float32)
        self.requested = None
        super().__init__(normalized, observation_space=spaces.Box(
            np.r_[base.low, np.zeros(3, np.float32)],
            np.r_[base.high, np.ones(3, np.float32)], dtype=np.float32))

    def reset(self):
        self.pending.fill(0)
        self.requested = None
        return np.column_stack((self.venv.reset(), self.one_hot[self.pending]))

    def step_async(self, actions):
        requested = np.asarray(actions)
        if (requested.shape != self.pending.shape or not np.issubdtype(requested.dtype, np.integer)
                or not np.isin(requested, (0, 1, 2)).all()):
            raise ValueError("Expected one WAIT/LONG/SHORT request per environment")
        self.requested = requested.copy()
        self.venv.step_async(self.pending.copy())

    def step_wait(self):
        obs, reward, done, infos = self.venv.step_wait()
        for i, info in enumerate(infos):
            info["requested_action"] = int(self.requested[i])
            info["due_action"] = int(self.pending[i])
            if done[i]:
                info["terminal_observation"] = np.r_[info["terminal_observation"], self.one_hot[0]]
        self.pending = np.where(done, 0, self.requested)
        self.requested = None
        return np.column_stack((obs, self.one_hot[self.pending])), reward, done, infos

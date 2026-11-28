import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch
import numpy as np
import pandas as pd
import torch

from research.reward_alignment_execution.checks import fixture
from .candles import build_history, DAILY_WIDTH
from .policy import make_env, make_model, BASE, CalendarExtractor, runner


class TestCalendar(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        n = 96*32
        frame = fixture(n)
        frame.index = pd.date_range("2000-01-01 00:15", periods=n, freq="15min")
        frame["volume"] = 1 + np.arange(n) % 97
        price = 100 + np.arange(n)*0.01
        frame.loc[:, "open"] = price
        frame.loc[:, "high"] = price + 1
        frame.loc[:, "low"] = price - 1
        frame.loc[:, "close"] = price + 0.2
        cls.frame = frame
        cls.hist = build_history(frame)

    def test_midnight_and_aggregation(self):
        history, frame = self.hist, self.frame
        indices = history.day_indices(frame.index)
        k = 28*96-1  # UTC midnight when the 28th day closes
        self.assertFalse(history.available[indices[k-1]])
        self.assertTrue(history.available[indices[k]])
        x = history.features[indices[k]]
        daily = x[:DAILY_WIDTH].reshape(28,5)
        hourly = x[DAILY_WIDTH:].reshape(28,24,5)
        ref = frame.iloc[k].close
        np.testing.assert_allclose(daily[0,:4], np.log([
            frame.open.iloc[0]/ref, frame.high.iloc[:96].max()/ref,
            frame.low.iloc[:96].min()/ref, frame.close.iloc[95]/ref]), atol=1e-6)
        vols = np.log1p(frame.volume.iloc[:k+1].to_numpy().reshape(28,96).sum(axis=1))
        np.testing.assert_allclose(daily[:,4],vols-vols.mean(),atol=1e-6)
        np.testing.assert_allclose(hourly[-1,-1,3],0,atol=1e-6)
        first = frame.iloc[:4]
        np.testing.assert_allclose(hourly[0,0,:4],np.log([
            first.open.iloc[0],first.high.max(),first.low.min(),first.close.iloc[-1]])-np.log(frame.close.iloc[95]),atol=1e-6)
        self.assertAlmostEqual(hourly[0,0,4],np.log1p(first.volume.sum())-np.log1p(frame.volume.iloc[:96].sum()/24),places=5)
        self.assertEqual(indices[k],indices[k+95])

    def test_future_invariance_and_missing_day(self):
        end = self.frame.index[28*96-1]
        altered = self.frame.copy()
        altered.loc[altered.index>end, ["open","high","low","close","volume"]] *= 3
        np.testing.assert_array_equal(build_history(altered).features[:29],self.hist.features[:29])
        gap = build_history(self.frame.drop(self.frame.index[2*96+1]))
        self.assertFalse(gap.available[28])
        self.assertTrue(gap.available[31])
        self.assertFalse(gap.features[28].any())

    def test_arm_parity_and_auto_reset(self):
        frame = self.frame.iloc[29*96-3:29*96+5]
        observations={}
        for arm in ("current","daily","daily_hourly"):
            env = make_env(frame,self.hist,arm,42,horizon=2)
            try:
                obs=env.reset()
                observations[arm]=obs.copy()
                env.step([0])
                reset,_,done,info=env.step([0])
                self.assertTrue(done[0])
                np.testing.assert_array_equal(reset,obs)
                if arm == "daily_hourly":
                    np.testing.assert_array_equal(info[0]["terminal_observation"][BASE:],self.hist.features[29])
                    np.testing.assert_array_equal(reset[0,BASE:],self.hist.features[28])
            finally:
                env.close()
        current,daily,full=observations.values()
        np.testing.assert_array_equal(current[:,:BASE],full[:,:BASE])
        np.testing.assert_array_equal(daily[:,:BASE+DAILY_WIDTH],full[:,:BASE+DAILY_WIDTH])
        self.assertFalse(current[:,BASE:].any())
        self.assertFalse(daily[:,BASE+DAILY_WIDTH:].any())
        self.assertTrue(full[:,BASE+DAILY_WIDTH:].any())
        net=CalendarExtractor(env.observation_space,n_account_features=22,use_attention=False).eval()
        torch.nn.init.zeros_(net.calendar_projection.weight)
        for x in (current,daily,full):
            torch.testing.assert_close(net(torch.from_numpy(x)),net(torch.from_numpy(current)))
        net(torch.from_numpy(full)).sum().backward()
        self.assertTrue(net.calendar_projection.weight.grad[:,DAILY_WIDTH:].abs().sum().item()>0)

    def test_saved_ppo_normalizer_pair(self):
        frame = self.frame.iloc[-12:]
        settings = runner.model_kwargs("D", mechanical=True)
        settings["device"] = "cpu"
        with tempfile.TemporaryDirectory() as tmp:
            pair = Path(tmp)
            env = make_env(frame,self.hist,"daily_hourly",42,horizon=4)
            try:
                with patch.object(runner,"model_kwargs",return_value=settings):
                    model = make_model(env,42)
                obs = env.reset()
                action,state = model.predict(obs,deterministic=True)
                model.save(pair/"policy.zip")
                env.venv.save(pair/"normalizer.pkl")
            finally:
                env.close()
            loaded = make_env(frame,self.hist,"daily_hourly",42,normalizer=pair/"normalizer.pkl",horizon=4)
            try:
                restored = runner.ObservedPPO.load(pair/"policy.zip",env=loaded,device="cpu")
                obs2 = loaded.reset()
                np.testing.assert_array_equal(obs2,obs)
                action2,state2 = restored.predict(obs2,deterministic=True)
                np.testing.assert_array_equal(action,action2)
                for before,after in zip(state,state2,strict=True):
                    np.testing.assert_array_equal(before,after)
            finally:
                loaded.close()


if __name__=="__main__":
    torch.set_num_threads(1)
    unittest.main()

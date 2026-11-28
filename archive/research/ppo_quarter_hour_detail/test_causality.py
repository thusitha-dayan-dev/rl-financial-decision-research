import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pandas as pd

from research.ppo_calendar_history.candles import DAILY_WIDTH, DAYS, FIELDS
from research.ppo_calendar_history import test_calendar
from research.reward_alignment_execution import adapter
from .inputs import build_arm, build_views
from .timing import NextClose


class Causality(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        test_calendar.TestCalendar.setUpClass()
        cls.frame = test_calendar.TestCalendar.frame
        cls.views = build_views(cls.frame)

    def test_future_suffix_and_midnight(self):
        boundary = self.frame.index[28 * 96 - 1]
        for t in (boundary - pd.Timedelta(minutes=15), boundary,
                  boundary + pd.Timedelta(hours=6)):
            changed = self.frame.copy()
            changed.loc[changed.index > t, list(FIELDS)] *= 4
            mutated = build_views(changed)
            for arm, original in self.views.items():
                prefix = build_arm(changed, arm, t)
                self.assertEqual(prefix.days[-1], t.tz_localize("UTC").floor("D"))
                k = original.day_indices(pd.DatetimeIndex([t]))[0]
                np.testing.assert_array_equal(original.features[k], mutated[arm].features[k])
                np.testing.assert_array_equal(original.features[k], prefix.features[-1])
                self.assertEqual(original.available[k], t >= boundary)
                # The modification must eventually be visible once that day closes.
                self.assertFalse(np.array_equal(original.features[k+1], mutated[arm].features[k+1]))

    def test_hidden_intrahour_order_and_gap(self):
        frame = self.frame.copy()
        # Swap two interior bars: hourly OHLCV and daily summaries must stay identical.
        cols = list(FIELDS)
        frame.loc[frame.index[[1, 2]], cols] = frame.iloc[[2, 1]][cols].to_numpy()
        altered = build_views(frame)
        k = DAYS
        np.testing.assert_array_equal(self.views["hourly"].features[k], altered["hourly"].features[k])
        np.testing.assert_array_equal(self.views["quarter"].features[k, :DAILY_WIDTH],
                                      altered["quarter"].features[k, :DAILY_WIDTH])
        self.assertFalse(np.array_equal(self.views["quarter"].features[k], altered["quarter"].features[k]))
        for view in build_views(frame.drop(frame.index[2])).values():
            self.assertFalse(view.available[k])
            self.assertFalse(view.features[k].any())

    def test_key_and_terminal_observation_use_the_decision_day(self):
        from .policy import BASE, CalendarIndex, QuarterExtractor
        import torch

        cut = 29 * 96 - 2  # 23:45 close immediately before midnight
        frame = self.frame.copy()
        frame.loc[frame.index[cut + 1]:, list(FIELDS)] *= 2
        predictions = []
        for branch in (self.frame, frame):
            view = build_views(branch)["quarter"]
            subset = branch.iloc[cut:cut+5]
            env = CalendarIndex(NextClose(adapter.make_vec(subset, 42, False, 1, horizon=2)),
                                view, subset.index)
            try:
                obs = env.reset()
                torch.manual_seed(42)
                ext = QuarterExtractor(env.observation_space, features_dim=128, n_market_features=60,
                                       n_account_features=22, use_attention=False).eval()
                ext.bind(view)
                with torch.no_grad():
                    predictions.append(ext(torch.tensor(obs)).numpy())
                first = int(obs[0, -1])
                self.assertEqual(first, view.day_indices(subset.index[:1])[0]+1)
                obs, _, _, _ = env.step([1])
                self.assertEqual(obs[0, -1], first + 1)
                obs, _, done, infos = env.step([0])
                self.assertTrue(done[0])
                self.assertEqual(obs[0, -1], first)
                terminal = infos[0]["terminal_observation"]
                self.assertEqual(terminal[-1], first + 1)
                np.testing.assert_array_equal(terminal[BASE:-1], [1, 0, 0])
            finally:
                env.close()
        np.testing.assert_array_equal(*predictions)

    def test_base_indicators_exclude_future_prices(self):
        import feature_engineering as fe
        rng = np.random.default_rng(42)
        tfs = {"15-m":"15min", "1-h":"1h", "4-h":"4h", "1-d":"1D"}
        with tempfile.TemporaryDirectory() as tmp, patch.object(fe, "PROCESSED_FOLDER", tmp), \
                patch.object(fe, "TIMEFRAMES", list(tfs)):
            for tf, freq in tfs.items():
                size = 1100
                price = 100 + rng.normal(0, .5, size).cumsum()
                volume = rng.uniform(10, 30, size)
                data = pd.DataFrame(dict(open=price, high=price+1, low=price-1,
                    close=price+.1, volume=volume, taker_buy_base=volume*rng.uniform(0,1,size)),
                    index=pd.date_range("2000-01-01", periods=size, freq=freq))
                data.to_parquet(Path(tmp)/f"BTC_USDT_{tf}_master.parquet")
            fe.add_technical_indicators()
            expected = {}
            for tf in tfs:
                path = Path(tmp)/f"BTC_USDT_{tf}_master.parquet"
                prefix = pd.read_parquet(path).iloc[:950]
                expected[tf] = pd.read_parquet(Path(tmp)/f"BTC_USDT_{tf}_features.parquet").loc[:prefix.index[-1]]
                prefix.to_parquet(path)
            fe.add_technical_indicators()
            for tf in tfs:
                actual = pd.read_parquet(Path(tmp)/f"BTC_USDT_{tf}_features.parquet")
                self.assertGreater(len(actual), 10)
                pd.testing.assert_frame_equal(actual, expected[tf], check_exact=True)

    def test_next_close_across_future_price_branches_and_reset(self):
        observations, fills = [], []
        for move in (1., 1.2):
            frame = self.frame.iloc[:10].copy()
            frame.loc[frame.index[1]:, ["open","high","low","close"]] *= move
            env = NextClose(adapter.make_vec(frame, 42, False, 1, horizon=3))
            try:
                observations.append(env.reset().copy())
                obs, _, done, info = env.step([1])
                self.assertFalse(done[0])
                self.assertEqual(info[0]["opportunity"]["opened"], 0)
                self.assertEqual(info[0]["due_action"], 0)
                np.testing.assert_array_equal(obs[0,-3:], [0,1,0])
                _, _, _, info = env.step([0])
                self.assertEqual(info[0]["due_action"], 1)
                self.assertEqual(info[0]["opportunity"]["opened"], 1)
                entries = env.get_attr("positions")[0] or info[0]["episode_trades"]
                entry = entries[0]
                self.assertEqual(entry["entry_step"], 1)
                fills.append(entry.get("entry", entry.get("entry_price")))
                obs, _, done, info = env.step([2])
                self.assertTrue(done[0])
                np.testing.assert_array_equal(obs[0,-3:], [1,0,0])
                _, _, _, info = env.step([0])
                self.assertEqual(info[0]["due_action"], 0)
            finally:
                env.close()
        np.testing.assert_array_equal(*observations)
        self.assertGreater(fills[1], fills[0]*1.15)

    def test_eval_loads_only_fitted_normalization_and_keeps_it_frozen(self):
        cut = self.frame.index[29*96]
        past = self.frame.loc[:cut]
        future = self.frame.loc[self.frame.index > cut].iloc[:20].copy()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "normalizer.pkl"
            fit = adapter.make_vec(past, 42, True, 1, horizon=3)
            try:
                fit.reset()
                for _ in range(4):
                    fit.step([0])
                fit.save(path)
                mean = fit.obs_rms.mean.copy()
                var = fit.obs_rms.var.copy()
                count = fit.obs_rms.count
            finally:
                fit.close()
            for magnitude in (1., 2.):
                branch = future.copy()
                for col in FIELDS:
                    branch[col] = branch[col].astype(float) * magnitude
                evaluation = adapter.make_vec(branch, 42, normalizer=path, horizon=3)
                try:
                    self.assertFalse(evaluation.training)
                    evaluation.reset()
                    for _ in range(4):
                        evaluation.step([0])
                    np.testing.assert_array_equal(evaluation.obs_rms.mean, mean)
                    np.testing.assert_array_equal(evaluation.obs_rms.var, var)
                    self.assertEqual(evaluation.obs_rms.count, count)
                finally:
                    evaluation.close()


if __name__ == "__main__":
    unittest.main()

"""Exercise the actual fit/reload/evaluate path on generated candles only."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
import torch
from research.ppo_calendar_history import test_calendar
from research.reward_alignment_execution import runner
from research.reward_alignment_execution.common import read, save
from . import experiment, jobs
from .inputs import build_views


class Clock:
    def boundary(self):
        pass


class JobTests(unittest.TestCase):
    def test_saved_stream_trade_accounting_and_reconciliation(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            horizon = 1024
            actions = np.zeros(horizon, dtype=int)
            actions[0] = 1
            due = np.r_[0, actions[:-1]]
            equity = np.full(horizon+1, 9997.)
            equity[:2] = 10000.
            summary = dict(steps=horizon, horizon=horizon, full_horizon=True, terminal="mandate_end",
                           net=-3., funding=0., fees=2., slippage=.5, trades=1, allowance=.015,
                           log_growth=float(np.log(.9997)), drawdown=float(1-.9997))
            for i in range(19):
                steps = i*horizon + np.arange(horizon)
                execution = np.column_stack((steps, actions, due, due, due))
                trade = dict(entry_step=int(steps[1]), direction=1, quantity=1., entry_price=100.,
                             exit_price=99., gross_pnl=-1., pnl=-3., fees=2., funding=0., slippage=.5)
                stem = folder / f"b1_c0_m{i:02d}"
                save(stem.with_suffix(".json"), dict(summary=summary, trades=[trade]))
                np.savez_compressed(stem.with_suffix(".npz"), equity=equity, actions=actions,
                                    rewards=100*np.log(equity[1:]/equity[:-1]),
                                    funding=np.zeros_like(equity), execution=execution)
            total = jobs.study.aggregate([summary]*19)
            save(folder / "block1_cost0.json", total)
            row = jobs.saved_stream(folder, 1, 0)
            self.assertEqual((row["eligible_due"], row["executed_gross_per_trade"], row["net"]),
                             (19, -1., -57.))
            save(folder / "block1_cost0.json", dict(total, trades=18))
            with self.assertRaisesRegex(RuntimeError, "differs from mandates"):
                jobs.saved_stream(folder, 1, 0)

    def test_generated_fit_and_loaded_policy(self):
        runner.setup_device()
        test_calendar.TestCalendar.setUpClass()
        frame = test_calendar.TestCalendar.frame
        hi = len(frame) - 192
        fit_frame, later = frame.iloc[:hi], frame.iloc[hi:]
        fit_views = build_views(fit_frame)
        views = build_views(frame)
        original_kwargs = runner.model_kwargs
        clock = Clock()
        with tempfile.TemporaryDirectory() as tmp, patch.object(experiment.daily, "STEPS", 64), \
                patch.object(experiment.daily, "UPDATES", 1), \
                patch.object(runner, "model_kwargs", lambda arm: original_kwargs(arm, mechanical=True)):
            out = Path(tmp)
            save(out / "sources.json", {"fixture": "generated"})
            save(out / "tables.json", jobs.register_tables(frame, [(0,hi),(hi,len(frame))]))
            previous = None
            for arm in ("hourly", "quarter"):
                folder = out / arm
                folder.mkdir()
                jobs.fit(folder, fit_frame, fit_views[arm], 42, arm, clock, previous)
                previous = read(folder / "fit.json")
                self.assertGreater(previous["counts"]["adam"], 0)
                with self.assertRaisesRegex(RuntimeError, "calendar binding"):
                    wrong = views["hourly" if arm == "quarter" else "quarter"]
                    jobs.stream(folder, later, wrong, 42, arm, 1, 0, clock, horizon=8, mandates=1)
                for cost in (0, 1):
                    jobs.stream(folder, later, views[arm], 42, arm, 1, cost, clock,
                                horizon=8, mandates=2)
                    item = folder / f"b1_c{cost}_m01"
                    ledger = read(item.with_suffix(".json"))
                    with np.load(item.with_suffix(".npz"), allow_pickle=False) as trace:
                        jobs.verify_trace(ledger["summary"], trace, ledger["trades"], 8)
                        corrupt = dict(trace)
                    corrupt["execution"][0, 2] = 1
                    with self.assertRaisesRegex(RuntimeError, "precede execution"):
                        jobs.verify_trace(ledger["summary"], corrupt, ledger["trades"], 8)
                # Reuse the learned checkpoint at the last pre-midnight decision. Change
                # all subsequent OHLCV, independently rebuild each external lookup, and
                # compare the actual recurrent actor distribution and both LSTM states.
                t = later.index[94]  # 23:45 UTC
                self.assertEqual((t.hour, t.minute), (23, 45))
                branch = frame.copy()
                branch.loc[branch.index > t, ["open","high","low","close","volume"]] *= 2
                results = []
                for branch_frame, view in ((frame, views[arm]), (branch, build_views(branch)[arm])):
                    subset = branch_frame.loc[t:].iloc[:10]
                    env = jobs.environment(subset, view, 42, False, 0, folder / "normalizer.pkl", 8)
                    try:
                        model = runner.ObservedPPO.load(folder / "final.zip", env=env, device="cuda:0")
                        model.policy.set_training_mode(False)
                        model.policy.features_extractor.bind(view)
                        obs = env.reset()
                        tensor = model.policy.obs_to_tensor(obs)[0]
                        from sb3_contrib.common.recurrent.type_aliases import RNNStates
                        zero = torch.zeros(model.policy.lstm_hidden_state_shape, device=model.device)
                        state = RNNStates((zero, zero.clone()), (zero.clone(), zero.clone()))
                        with torch.no_grad():
                            dist, _ = model.policy.get_distribution(tensor, state.pi, zero.new_ones(1))
                            action, value, _, new = model.policy.forward(tensor, state, zero.new_ones(1), True)
                        results.append([obs, *[x.cpu().numpy() for x in
                                        (dist.distribution.probs, action, value, *new.pi, *new.vf)]])
                    finally:
                        env.close()
                for left, right in zip(*results, strict=True):
                    np.testing.assert_array_equal(left, right)


if __name__ == "__main__":
    unittest.main()

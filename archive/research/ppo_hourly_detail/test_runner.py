"""Generated CPU-only checks for the hourly comparison."""
from copy import deepcopy
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from . import experiment as exp


class HourlyTests(unittest.TestCase):
    def test_preflight_binds_all_retained_cells_and_costs(self):
        with tempfile.TemporaryDirectory(dir=exp.HERE) as tmp:
            root = Path(tmp)
            with patch.object(exp.daily, "OUT", root), \
                    patch.object(exp.daily, "pins", return_value={"fixture": "generated"}):
                exp.save(root / "sources.json", exp.daily.pins())
                rows = []
                for seed, index in exp.CONTROLS.items():
                    folder = root / str(index)
                    folder.mkdir()
                    for name in ("final.zip", "normalizer.pkl"):
                        (folder / name).write_bytes(str(seed).encode())
                    exp.save(folder / "fit.json", dict(seed=seed, arm="daily", steps=exp.daily.STEPS,
                             updates=exp.daily.UPDATES, model_sha=exp.sha(folder / "final.zip"),
                             rms_sha=exp.sha(folder / "normalizer.pkl"), contract=exp.sha(root / "sources.json")))
                    for b,c in exp.BLOCK_COSTS:
                        row = {"net": seed + b + c}
                        rows.append(dict(seed=seed, block=b, cost=c, daily=row))
                        exp.save(folder / f"block{b}_cost{c}.json", row)
                exp.save(root / "status.json", dict(state="complete", decision="fixture"))
                exp.save(root / "result.json", dict(decision="fixture", rows=rows))
                self.assertIn("fixture", exp.sources())
                exp.save(folder / "block3_cost1.json", {"net": 0})
                with self.assertRaisesRegex(RuntimeError, "Daily row mismatch"):
                    exp.sources()

    def test_pending_predecessor_creates_no_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with patch.object(exp.daily, "OUT", root), patch.object(exp, "OUT", root / "hourly"):
                exp.save(root / "status.json", {"state": "running"})
                with self.assertRaisesRegex(RuntimeError, "Waiting"):
                    exp.run()
                self.assertFalse(exp.OUT.exists())

    def test_gate_direction_and_support(self):
        low = dict(full_horizon=True, trades=30, mean_log=0, net=0, allowance=1, drawdown=.05)
        high = dict(low, mean_log=.001, net=2)
        rows = {(s,b,c): {"daily": low.copy(), exp.ARM: high.copy()}
                for s in exp.CONTROLS for b,c in exp.BLOCK_COSTS}
        counts = {(s,a): 4096 for s in exp.CONTROLS for a in ("daily", exp.ARM)}
        self.assertEqual(exp.decision(rows, counts), "DEVELOPMENT_CANDIDATE")
        rows[42,1,0][exp.ARM]["net"] = -2
        self.assertEqual(exp.decision(rows, counts), "RELATIVE_IMPROVEMENT_ONLY")
        rows[42,1,0][exp.ARM]["mean_log"] = -.01
        self.assertEqual(exp.decision(rows, counts), "NO_CONSISTENT_IMPROVEMENT")
        counts[44,"daily"] -= 1
        self.assertEqual(exp.decision(rows, counts), "INSUFFICIENT_SUPPORT")

    def test_matched_fit_and_saved_eval(self):
        import pandas as pd
        import torch
        from research.ppo_calendar_history.candles import build_history
        from research.ppo_calendar_history.test_calendar import TestCalendar
        from research.ppo_calendar_history.test_execution import GeneratedClock
        from research.reward_alignment_execution import runner

        torch.set_num_threads(1)
        TestCalendar.setUpClass()
        frame = TestCalendar.frame
        extension = frame.copy()
        extension.index += pd.Timedelta(days=32)
        frame = pd.concat((frame, extension))
        history = build_history(frame)
        subset = frame.iloc[-1200:]
        settings = runner.model_kwargs("D", mechanical=True)
        settings.update(device="cpu", n_steps=2, batch_size=16, n_epochs=1)
        clock = GeneratedClock()
        with tempfile.TemporaryDirectory() as tmp, patch.object(exp.daily, "STEPS", 16), \
                patch.object(exp.daily, "UPDATES", 1), \
                patch.object(runner, "model_kwargs", side_effect=lambda arm: deepcopy(settings)):
            root = Path(tmp)
            control, treatment = root / "daily", root / exp.ARM
            control.mkdir()
            treatment.mkdir()
            exp.save(root / "sources.json", {"scope": "generated"})
            exp.daily.fit(control, subset, history, 42, "daily", clock, 0)
            retained = exp.verify_pair(control, 42, "daily")
            exp.fit(treatment, subset, history, 42, retained, clock)
            meta = exp.verify_pair(treatment, 42, exp.ARM)
            self.assertEqual(meta["initial"], retained["initial"])
            self.assertGreater(meta["hourly_norm"], 0)
            for cost in (0, 1):
                exp.daily.evaluate_stream(treatment, subset, history, 42, exp.ARM, 1, cost, clock,
                                          device="cpu", mandates=2, horizon=8)
                self.assertEqual(exp.read(treatment / f"b1_c{cost}_m01.json")["summary"]["steps"], 8)
            with self.assertRaisesRegex(RuntimeError, "arm mismatch"):
                exp.daily.evaluate_stream(treatment, subset, history, 42, "daily", 1, 0, clock,
                                          device="cpu", mandates=1, horizon=8)


if __name__ == "__main__":
    unittest.main()

"""Read-only TRAIN input checks and generated-only GPU rehearsal."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import pandas as pd
import torch

from research.ppo_calendar_history.candles import CalendarHistory, FIELDS
from research.ppo_calendar_history import test_calendar
from research.reward_alignment_execution import common, adapter, runner, study
from .inputs import WIDTH, build_views
from .policy import CalendarIndex, QuarterExtractor
from .timing import NextClose


def train_inputs():
    frame = study.load_data()  # registered TRAIN-only loader, split and hash checks
    assert {"open", "close", "ATR_14"} <= set(frame)
    assert not any("fractional_days" in c or "fractional_weeks" in c for c in frame)
    expected_columns = common.read(common.DATA.parent/"dataset_manifest.json")["market_features"]
    probe = adapter.MandateEnv(frame.iloc[:1200], training=False)
    try:
        assert list(probe.df.columns) == expected_columns and len(expected_columns) == 60
        assert not set(expected_columns).intersection({"funding_event","funding_rate_event","funding_mark_price"})
    finally:
        probe.close()
    views = build_views(frame)
    hourly = views["hourly"]
    ready = hourly.available[hourly.day_indices(frame.index)]
    coverage = [int(ready[lo:hi].sum()) for lo, hi in common.BLOCKS]
    old = common.read(common.ROOT/"research/ppo_calendar_history/run_daily/input_coverage.json")
    assert coverage == [v["ready"] for v in old["coverage"]]
    for lo, hi in common.BLOCKS:
        # Explicitly compare truncated history against full-timeline construction.
        cut = lo + (hi-lo)//2
        prefix = build_views(frame.iloc[:cut+1])
        for arm, view in views.items():
            k = view.day_indices(frame.index[cut:cut+1])[0]
            np.testing.assert_array_equal(prefix[arm].features[-1], view.features[k])
    # Check the stored higher-timeframe OHLC against independent closed-bar
    # aggregations where the admitted 15m row sequence is complete.
    bars = frame.loc[:, list(FIELDS)].copy()
    agg = dict(open="first", high="max", low="min", close="last", volume="sum")
    checks = {}
    for prefix, freq, expected in [("1-h","1h",4), ("4-h","4h",16), ("1-d","1D",96)]:
        grouped = bars.resample(freq, label="right", closed="right")
        complete = grouped.agg(agg).loc[grouped.size().eq(expected)]
        anchors = frame.index.floor(freq)
        use = anchors.isin(complete.index)
        cols = ["open","high","low","close"]
        np.testing.assert_allclose(frame.loc[use, [prefix+"_"+c for c in cols]],
                                   complete.loc[anchors[use], cols], atol=1e-6, rtol=1e-5)
        checks[prefix] = int(use.sum())
    return dict(rows=len(frame), ready_rows=coverage, higher_timeframe_rows=checks,
                day_count=len(hourly.days), day_table_bytes=hourly.features.nbytes, width=WIDTH)


def gpu_rehearsal(day_count):
    runner.setup_device()
    import psutil
    fixture = test_calendar.TestCalendar
    fixture.setUpClass()
    extension = fixture.frame.copy()
    extension.index += pd.Timedelta(days=32)
    frame = pd.concat([fixture.frame, extension])
    views = build_views(frame)
    sample = frame.iloc[-1200:]
    out, starts = {}, []
    for arm, short in views.items():
        # Generated rows only. Give the first/last episodes valid history and
        # size the external table to the full TRAIN calendar for memory measurement.
        days = pd.date_range(end=short.days[-1], periods=day_count, freq="D")
        table = np.tile(short.features, ((day_count+len(short.days)-1)//len(short.days), 1))[-day_count:]
        view = CalendarHistory(days, table, np.tile(short.available,
                               (day_count+len(short.days)-1)//len(short.days))[-day_count:])
        vec = adapter.make_vec(sample, 42, True, 8, horizon=1024)
        env = CalendarIndex(NextClose(vec), view, sample.index)
        try:
            settings = runner.model_kwargs("D")
            settings.update(seed=42)
            settings["policy_kwargs"]["features_extractor_class"] = QuarterExtractor
            model = runner.ObservedPPO("MlpLstmPolicy", env, **settings)
            ext = model.policy.features_extractor
            torch.nn.init.zeros_(ext.calendar.weight)
            torch.nn.init.zeros_(ext.pending.weight)
            ext.bind(view)
            starts.append(study.weights(model))
            torch.cuda.reset_peak_memory_stats()
            model.learn(16384)
            assert model.num_timesteps == 16384 and model.update_count == 1
            assert torch.isfinite(ext.calendar.weight).all() and ext.calendar.weight.norm() > 0
            observation = env.reset()
            before = model.predict(observation, deterministic=True)[0]
            with TemporaryDirectory() as tmp:
                path = Path(tmp)/"model.zip"
                model.save(path)
                loaded = runner.ObservedPPO.load(path, env=env, device="cuda:0")
                assert loaded.policy.features_extractor.table is None
                loaded.policy.features_extractor.bind(view)
                np.testing.assert_array_equal(before, loaded.predict(observation, deterministic=True)[0])
                del loaded
            out[arm] = dict(parameters=sum(p.numel() for p in model.policy.parameters()),
                            gpu_peak_allocated_bytes=torch.cuda.max_memory_allocated(),
                            gpu_peak_reserved_bytes=torch.cuda.max_memory_reserved(),
                            process_peak_working_set_bytes=psutil.Process().memory_info().peak_wset,
                            synthetic_steps=model.num_timesteps, rollout_steps_per_env=settings["n_steps"],
                            batch_size=settings["batch_size"], configured_epochs=settings["n_epochs"],
                            updates=model.update_count)
            del model, ext
        finally:
            env.close()
    assert starts[0] == starts[1]
    return out


if __name__ == "__main__":
    inputs = train_inputs()
    result = dict(inputs=inputs, gpu=gpu_rehearsal(inputs["day_count"]))
    print(json.dumps(result, indent=2))

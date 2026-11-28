"""BTC baseline fit used by btc_baseline.py.

The published model classes keep their original import paths for checkpoint compatibility.
The initial fit implementation is copied from the registered hourly research job.
"""
import torch
from research.ppo_calendar_history import experiment as daily
from research.ppo_quarter_hour_detail.jobs import check_pair, environment, identity
from research.ppo_quarter_hour_detail.policy import QuarterExtractor
from research.reward_alignment_execution import runner, study
from research.reward_alignment_execution.common import check, read, save, sha


def fit(folder, frame, view, seed, arm, clock, previous=None):
    binding = identity(view, arm, frame.index)
    tables_path = folder.parent / "tables.json"
    check(binding == read(tables_path)["0"][arm], "Fit calendar identity")
    env = environment(frame, view, seed, True, 0)
    try:
        settings = runner.model_kwargs("D")
        settings["seed"] = seed
        settings["policy_kwargs"]["features_extractor_class"] = QuarterExtractor
        model = runner.ObservedPPO("MlpLstmPolicy", env, **settings)
        ext = model.policy.features_extractor
        torch.nn.init.zeros_(ext.pending.weight)
        torch.nn.init.zeros_(ext.calendar.weight)
        ext.bind(view)
        initial = study.weights(model)
        if previous is not None:
            check(previous["seed"] == seed and previous["arm"] != arm and
                  initial == previous["initial"], "Unmatched paired initialization")
        rec = study.Recorder(folder, clock)
        model.observer = rec

        def count(*args):
            rec.counts["adam"] += 1
            check(rec.counts["adam"] <= 5120, "Adam ceiling")

        hook = model.policy.optimizer.register_step_post_hook(count)
        try:
            model.learn(daily.STEPS, callback=rec)
        finally:
            hook.remove()
        check(model.num_timesteps == rec.counts["transitions"] == daily.STEPS and
              model.update_count == daily.UPDATES, "Incomplete fit")
        schedules = env.get_attr("schedules")
        if previous is not None:
            check_pair(previous, dict(seed=seed, arm=arm, initial=initial, schedules=schedules))
        model.save(folder / "final.zip")
        env.normalizer.save(folder / "normalizer.pkl")
        save(folder / "fit.json", dict(seed=seed, arm=arm, initial=initial, schedules=schedules,
             weights=study.weights(model), steps=model.num_timesteps, updates=model.update_count,
             counts=rec.counts, binding=binding, tables_sha=sha(tables_path),
             contract=sha(folder.parent / "sources.json"), model_sha=sha(folder / "final.zip"),
             rms_sha=sha(folder / "normalizer.pkl")))
    finally:
        env.close()

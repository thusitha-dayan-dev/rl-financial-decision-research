"""Quarter-hour fit, checkpoint binding and delayed-execution verification."""
import copy
import hashlib

import numpy as np
import torch
from research.ppo_calendar_history import experiment as daily
from research.reward_alignment_execution import adapter, runner, study
from research.reward_alignment_execution.common import check, read, save, sha
from .inputs import build_views
from .policy import CalendarIndex, QuarterExtractor
from .timing import NextClose


def identity(view, arm, times):
    digest = hashlib.sha256()
    for array in (view.days.as_unit("ns").asi8, view.available, view.features):
        digest.update(np.ascontiguousarray(array).view(np.uint8))
    return dict(arm=arm, first=str(times[0]), last=str(times[-1]), rows=len(times),
                timestamps_sha=hashlib.sha256(times.as_unit("ns").asi8.tobytes()).hexdigest(),
                table_sha=digest.hexdigest())


def register_tables(frame, blocks):
    tables = {}
    for block, (lo, hi) in enumerate(blocks):
        prefix = frame.iloc[:hi]
        tables[str(block)] = {arm: identity(view, arm, prefix.index[lo:])
                              for arm, view in build_views(prefix).items()}
    return tables


def check_pair(first, second):
    check(first["seed"] == second["seed"] and {first["arm"], second["arm"]} == {"hourly", "quarter"}
          and first["initial"] == second["initial"], "Unmatched paired initialization")
    check(len(first["schedules"]) == len(second["schedules"]) == 8, "Missing reset worker")
    for left, right in zip(first["schedules"], second["schedules"], strict=True):
        n = min(len(left), len(right))
        check(n > 0 and left[:n] == right[:n], "Paired reset mismatch")


class JobEnv(CalendarIndex):
    def __init__(self, raw, view, index, record):
        super().__init__(NextClose(raw), view, index)
        self.normalizer = raw
        self.record = record
        self.trace = []
        self.has_due = np.zeros(raw.num_envs, dtype=bool)

    def reset(self):
        self.has_due.fill(False)
        self.trace.clear()
        return super().reset()

    def step_wait(self):
        obs, rewards, done, infos = super().step_wait()
        for i, info in enumerate(infos):
            opp = info["opportunity"]
            opp["eligible"] = bool(self.has_due[i] and opp["eligible"])
            if self.record:
                self.trace.append((opp["step"], info["requested_action"], info["due_action"],
                                   int(opp["opened"]), int(opp["eligible"])))
        self.has_due = ~done
        return obs, rewards, done, infos


def environment(frame, view, seed, training, cost, normalizer=None, horizon=1024):
    raw = adapter.make_vec(frame, seed, training, 8 if training else 1, cost, normalizer, horizon)
    try:
        return JobEnv(raw, view, frame.index, record=not training)
    except BaseException:
        raw.close()
        raise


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


def verify_trace(summary, arrays, trades, start):
    study.verify_episode(summary, arrays, trades)
    steps, requested, due, opened, eligible = arrays["execution"].T
    check(len(steps) == summary["steps"] and np.array_equal(steps, start + np.arange(len(steps))),
          "Execution step offsets")
    check(np.array_equal(requested, arrays["actions"]) and due[0] == 0 and
          np.array_equal(due[1:], requested[:-1]), "Request must precede execution by one bar")
    check(np.isin(eligible, (0,1)).all() and eligible[0] == 0 and np.isin(opened, (0,1)).all()
          and np.all(opened <= eligible), "Invalid eligible or opened flags")
    filled = opened.astype(bool)
    check(np.array_equal(steps[filled], [t["entry_step"] for t in trades]) and
          np.array_equal(due[filled], [1 if t["direction"] == 1 else 2 for t in trades])
          and all(t["direction"] in (-1, 1) for t in trades), "Due actions differ from trade ledger")


def saved_stream(folder, block, cost):
    episodes = []
    gross = 0.
    eligible = 0
    for i in range(19):
        name = f"b{block}_c{cost}_m{i:02d}"
        ledger = read(folder / (name + ".json"))
        summary, trades = ledger["summary"], ledger["trades"]
        check(summary["horizon"] == 1024, "Wrong mandate horizon")
        with np.load(folder / (name + ".npz"), allow_pickle=False) as trace:
            verify_trace(summary, trace, trades, i * 1024)
            eligible += int(trace["execution"][:, 4].sum())
        episodes.append(summary)
        gross += sum(t["gross_pnl"] for t in trades)
    row = study.aggregate(episodes)
    check(row == read(folder / f"block{block}_cost{cost}.json"), "Saved stream differs from mandates")
    return dict(row, eligible_due=eligible, executed_gross=gross,
                executed_gross_per_trade=gross / row["trades"] if row["trades"] else None)


def stream(folder, frame, view, seed, arm, block, cost, clock, *, device="cuda:0", horizon=1024,
           mandates=19):
    from research.ppo_hourly_detail.experiment import verify_pair
    meta = verify_pair(folder, seed, arm)
    path = folder.parent / "tables.json"
    tables = read(path)
    binding = identity(view, arm, frame.index)
    check(meta["tables_sha"] == sha(path) and meta["binding"] == tables["0"][arm] and
          binding == tables[str(block)][arm], "Checkpoint/calendar binding mismatch")
    env = environment(frame, view, seed, False, cost, folder / "normalizer.pkl", horizon)
    try:
        model = runner.ObservedPPO.load(folder / "final.zip", env=env, device=device)
        check(study.weights(model) == meta["weights"] and not env.normalizer.training and
              model.policy.features_extractor.table is None, "Invalid frozen checkpoint")
        model.policy.features_extractor.bind(view)
        before = copy.deepcopy((env.normalizer.obs_rms, env.normalizer.ret_rms))
        summaries = []
        for i in range(mandates):
            start = i*horizon
            summary, arrays, trades = study.evaluate_mandate(env, model, frame, start, 0, clock, horizon)
            arrays["execution"] = np.array(env.trace, dtype=np.int64)
            verify_trace(summary, arrays, trades, start)
            name = f"b{block}_c{cost}_m{i:02d}"
            with (folder / (name+".npz")).open("xb") as handle:
                np.savez_compressed(handle, **arrays)
            save(folder / (name+".json"), dict(summary=summary, trades=trades))
            summaries.append(summary)
        for old, live in zip(before, (env.normalizer.obs_rms, env.normalizer.ret_rms)):
            check(all(np.array_equal(getattr(old,k), getattr(live,k)) for k in ("mean","var","count")),
                  "Normalizer changed during evaluation")
        check(study.weights(model) == meta["weights"], "Weights changed during evaluation")
        if mandates == 19:
            save(folder / f"block{block}_cost{cost}.json", study.aggregate(summaries))
    finally:
        env.close()

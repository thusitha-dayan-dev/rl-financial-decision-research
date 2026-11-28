"""Matched PPO comparison of daily candles and their within-day hourly detail."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import time
import traceback

from research.ppo_calendar_history import experiment as daily
from research.reward_alignment_execution.common import BLOCKS, ROOT, check, read, save, sha

HERE = Path(__file__).resolve().parent
OUT = HERE / "run"
MODULE = "research.ppo_hourly_detail.experiment"
ARM = "daily_hourly"
CONTROLS = {s: i for i, (s, arm) in enumerate(daily.CELLS) if arm == "daily"}
BLOCK_COSTS = [(b, c) for b in (1, 2, 3) for c in (0, 1)]


def verify_pair(folder, seed, arm):
    meta = read(folder / "fit.json")
    check((meta["seed"], meta["arm"], meta["steps"], meta["updates"]) ==
          (seed, arm, daily.STEPS, daily.UPDATES), "Wrong fit endpoint or arm")
    check(meta["contract"] == sha(folder.parent / "sources.json") and
          meta["model_sha"] == sha(folder / "final.zip") and
          meta["rms_sha"] == sha(folder / "normalizer.pkl"), "Fit pair identity mismatch")
    return meta


def summaries(folder):
    from research.reward_alignment_execution import study
    import numpy as np

    rows = {}
    for block, cost in BLOCK_COSTS:
        episodes = []
        for i in range(19):
            name = f"b{block}_c{cost}_m{i:02d}"
            ledger = read(folder / (name + ".json"))
            summary = ledger["summary"]
            check(summary["horizon"] == 1024, "Wrong mandate horizon")
            with np.load(folder / (name + ".npz"), allow_pickle=False) as trace:
                study.verify_episode(summary, trace, ledger["trades"])
            episodes.append(summary)
        row = study.aggregate(episodes)
        check(row == read(folder / f"block{block}_cost{cost}.json"), "Stream summary mismatch")
        rows[block, cost] = row
    return rows


def require_daily_completion():
    status = daily.OUT / "status.json"
    check(status.exists() and read(status).get("state") == "complete" and
          (daily.OUT / "result.json").is_file(), "Waiting for the completed daily comparison")


def sources():
    require_daily_completion()
    result = read(daily.OUT / "result.json")
    check(read(daily.OUT / "status.json")["decision"] == result["decision"], "Daily decision mismatch")
    pins = daily.pins()
    check(pins == read(daily.OUT / "sources.json"), "Daily scientific sources changed")
    rows = {(r["seed"], r["block"], r["cost"]): r["daily"] for r in result["rows"]}
    check(len(result["rows"]) == 18 and set(rows) ==
          {(s, b, c) for s in CONTROLS for b, c in BLOCK_COSTS}, "Incomplete daily readout")
    files = [Path(__file__), HERE / "README.md", daily.OUT / "sources.json", daily.OUT / "result.json"]
    for seed, index in CONTROLS.items():
        folder = daily.OUT / str(index)
        verify_pair(folder, seed, "daily")
        files.append(folder / "fit.json")
        for b, c in BLOCK_COSTS:
            check(rows[seed, b, c] == read(folder / f"block{b}_cost{c}.json"), "Daily row mismatch")
    return {**pins, **{p.relative_to(ROOT).as_posix(): sha(p) for p in files}}


def fit(folder, frame, history, seed, control, clock):
    import torch
    from research.ppo_calendar_history.candles import DAILY_WIDTH
    from research.ppo_calendar_history.policy import make_env, make_model
    from research.reward_alignment_execution import study

    env = make_env(frame.iloc[:BLOCKS[0][1]], history, ARM, seed, True, 8)
    try:
        model = make_model(env, seed)
        initial = study.weights(model)
        check(control["arm"] == "daily" and (control["seed"], control["initial"]) ==
              (seed, initial), "Unmatched daily initialization")
        recorder = study.Recorder(folder, clock)
        model.observer = recorder

        def count_adam(*args):
            recorder.counts["adam"] += 1
            check(recorder.counts["adam"] <= 5120, "Adam budget")

        hook = model.policy.optimizer.register_step_post_hook(count_adam)
        try:
            model.learn(daily.STEPS, callback=recorder)
        finally:
            hook.remove()
        check(model.num_timesteps == recorder.counts["transitions"] == daily.STEPS
              and model.update_count == daily.UPDATES, "Incomplete hourly fit")
        schedules = env.get_attr("schedules")
        check(len(schedules) == len(control["schedules"]) == 8, "Reset worker count")
        for own, retained in zip(schedules, control["schedules"], strict=True):
            n = min(len(own), len(retained))
            check(n > 0 and own[:n] == retained[:n], "Unmatched reset ordinals")
        weights = model.policy.features_extractor.calendar_projection.weight.detach()
        check(torch.isfinite(weights).all().item(), "Nonfinite calendar projection")
        norms = [float(part.norm().item()) for part in (weights[:, :DAILY_WIDTH], weights[:, DAILY_WIDTH:])]
        # A zero learned effect is a reportable result, not grounds for discarding a seed.
        model.save(folder / "final.zip")
        env.venv.save(folder / "normalizer.pkl")
        save(folder / "fit.json", dict(seed=seed, arm=ARM, initial=initial, weights=study.weights(model),
             steps=model.num_timesteps, updates=model.update_count, counts=recorder.counts,
             schedules=schedules, daily_norm=norms[0], hourly_norm=norms[1],
             model_sha=sha(folder / "final.zip"), rms_sha=sha(folder / "normalizer.pkl"),
             contract=sha(folder.parent / "sources.json")))
    finally:
        env.close()


def decision(rows, counts):
    # The original gate names its control "current" and its treatment "daily".
    pairs = {key: {"current": pair["daily"], "daily": pair[ARM]} for key, pair in rows.items()}
    support = {(s, "current" if arm == "daily" else "daily"): n for (s, arm), n in counts.items()}
    return daily.classify(pairs, support)


def readout():
    rows, counts = {}, {}
    for seed, index in CONTROLS.items():
        for arm, folder in (("daily", daily.OUT / str(index)), (ARM, OUT / str(seed))):
            counts[seed, arm] = verify_pair(folder, seed, arm)["counts"]["eligible"]
            for (b, c), row in summaries(folder).items():
                rows.setdefault((seed, b, c), {})[arm] = row
    outcome = decision(rows, counts)
    save(OUT / "result.json", dict(decision=outcome, rows=[
        dict(seed=s, block=b, cost=c, **pair) for (s, b, c), pair in sorted(rows.items())]))
    return outcome


def worker(seed, phase):
    from research.ppo_calendar_history.candles import build_history
    from research.reward_alignment_execution import runner, study

    state = read(OUT / "status.json")
    check((state["state"], state["controller"], state["seed"], state["phase"]) ==
          ("running", os.getppid(), seed, phase), "Worker needs the active controller")
    check(sources() == read(OUT / "sources.json"), "Run sources changed")
    clock = daily.Clock(OUT)
    clock.boundary()
    runner.setup_device()
    frame = study.load_data()
    history = build_history(frame)
    folder = OUT / str(seed)
    if phase == "fit":
        folder.mkdir()
        control = verify_pair(daily.OUT / str(CONTROLS[seed]), seed, "daily")
        fit(folder, frame, history, seed, control, clock)
    else:
        for b, c in BLOCK_COSTS:
            lo, hi = BLOCKS[b]
            daily.evaluate_stream(folder, frame.iloc[lo:hi], history, seed, ARM, b, c, clock)


def run():
    require_daily_completion()
    OUT.mkdir(exist_ok=False)
    try:
        # Importing Torch in the supervisor would retain its memory throughout every fit.
        save(OUT / "status.json", dict(state="preparing", controller=os.getpid()))
        subprocess.run([sys.executable, "-B", "-m", MODULE, "prepare"], cwd=ROOT, check=True)
        pins = read(OUT / "sources.json")
        save(OUT / "clock.json", dict(active_start=time.monotonic(), cooling=False))
        for seed in CONTROLS:
            for phase in ("fit", "eval"):
                state = dict(state="running", controller=os.getpid(), seed=seed, phase=phase)
                save(OUT / "status.json", state)
                with (OUT / f"{seed}_{phase}.log").open("x") as log:
                    with subprocess.Popen([sys.executable, "-B", "-u", "-m", MODULE, phase, str(seed)],
                                          cwd=ROOT, stdout=log, stderr=subprocess.STDOUT) as child:
                        save(OUT / "status.json", dict(state, worker=child.pid))
                        check(child.wait() == 0, f"{seed} {phase} failed; see worker log")
        check(sources() == pins, "Control sources changed before readout")
        save(OUT / "status.json", dict(state="complete", decision=readout()))
    except BaseException:
        save(OUT / "failure.json", dict(traceback=traceback.format_exc()))
        save(OUT / "status.json", dict(state="failed"))
        raise


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("check", "run", "prepare", "fit", "eval"))
    parser.add_argument("seed", nargs="?", type=int, choices=CONTROLS)
    args = parser.parse_args()
    if args.command == "check" and args.seed is None:
        try:
            sources()
        except (OSError, KeyError, RuntimeError, ValueError) as exc:
            parser.exit(1, f"Not ready: {exc}\n")
        print("Daily controls verified. Launch is a separate decision.")
    elif args.command == "run" and args.seed is None:
        run()
    elif args.command == "prepare" and args.seed is None:
        state = read(OUT / "status.json")
        check(state == dict(state="preparing", controller=os.getppid()) and
              not (OUT / "sources.json").exists(), "Preparation needs the active controller")
        pins = sources()
        for index in CONTROLS.values():
            summaries(daily.OUT / str(index))
        save(OUT / "sources.json", pins)
    elif args.command in ("fit", "eval") and args.seed is not None:
        worker(args.seed, args.command)
    else:
        parser.error("Invalid command/seed combination")


if __name__ == "__main__":
    main()

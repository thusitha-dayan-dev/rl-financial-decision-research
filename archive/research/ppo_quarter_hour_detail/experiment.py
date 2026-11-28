"""Serial, fixed-budget 28-day candle-resolution comparison."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import time
import traceback

from research.ppo_calendar_history import experiment as daily
from research.ppo_hourly_detail import experiment as hourly
from research.reward_alignment_execution.common import BLOCKS, ROOT, check, read, save, sha

HERE = Path(__file__).resolve().parent
OUT = HERE / "run"
MODULE = "research.ppo_quarter_hour_detail.experiment"
CELLS = [(42, "hourly"), (42, "quarter"), (43, "quarter"), (43, "hourly"),
         (44, "hourly"), (44, "quarter")]


def sources():
    pins = daily.pins()
    check(pins == read(daily.OUT / "sources.json"), "Underlying PPO sources changed")
    status = read(hourly.OUT / "status.json")
    check(status["state"] == "complete" and status["decision"] ==
          read(hourly.OUT / "result.json")["decision"], "Hourly predecessor incomplete")
    paths = [HERE / name for name in ("experiment.py", "jobs.py", "timing.py", "policy.py",
                                      "inputs.py", "README.md")]
    paths += [Path(hourly.__file__), hourly.OUT / "result.json",
              ROOT / "research/reward_alignment_execution/source_pins.json",
              ROOT / "data/processed/version4.11/dataset_manifest.json"]
    return {**pins, **{p.relative_to(ROOT).as_posix(): sha(p) for p in paths}}


def prepare():
    from research.reward_alignment_execution import adapter, common, study
    from .jobs import register_tables
    pins = sources()
    frame = study.load_data()
    expected = read(common.DATA.parent / "dataset_manifest.json")["market_features"]
    probe = adapter.MandateEnv(frame.iloc[:1025])
    try:
        check(list(probe.df.columns) == expected and len(expected) == 60, "Base feature order changed")
    finally:
        probe.close()
    tables = register_tables(frame, BLOCKS)
    return pins, tables


def worker(index, phase):
    from research.reward_alignment_execution import runner, study
    from . import jobs
    from .inputs import build_arm

    state = read(OUT / "status.json")
    check((state["state"], state["controller"], state["index"], state["phase"]) ==
          ("running", os.getppid(), index, phase), "Worker requires its controller")
    check(sources() == read(OUT / "sources.json") and
          sha(OUT / "tables.json") == state["tables_sha"], "Changed inputs")
    clock = daily.Clock(OUT)
    clock.boundary()
    runner.setup_device()
    frame = study.load_data()
    seed, arm = CELLS[index]
    folder = OUT / str(index)
    if phase == "fit":
        lo, hi = BLOCKS[0]
        partition = frame.iloc[lo:hi]
        view = build_arm(partition, arm, partition.index[-1])
        other = hourly.verify_pair(OUT / str(index-1), *CELLS[index-1]) if index % 2 else None
        folder.mkdir()
        jobs.fit(folder, partition, view, seed, arm, clock, other)
    else:
        for block, (lo, hi) in enumerate(BLOCKS[1:], 1):
            view = build_arm(frame.iloc[:hi], arm, frame.index[hi-1])
            for cost in (0, 1):
                jobs.stream(folder, frame.iloc[lo:hi], view, seed, arm, block, cost, clock)


def readout(output):
    from .jobs import saved_stream

    counts, rows, pairs = {}, {}, {}
    tables = read(output / "tables.json")
    for index, (seed, arm) in enumerate(CELLS):
        folder = output / str(index)
        meta = hourly.verify_pair(folder, seed, arm)
        check(meta["counts"]["transitions"] == daily.STEPS and 0 < meta["counts"]["adam"] <= 5120
              and meta["tables_sha"] == sha(output / "tables.json")
              and meta["binding"] == tables["0"][arm], "Fit endpoint or calendar mismatch")
        if seed in pairs:
            from .jobs import check_pair
            check_pair(pairs[seed], meta)
        pairs[seed] = meta
        # Preserve the original calendar gate's control/treatment names only at its interface.
        counts[seed, "current" if arm == "hourly" else "daily"] = meta["counts"]["eligible"]
        for block, cost in hourly.BLOCK_COSTS:
            rows.setdefault((seed, block, cost), {})[arm] = saved_stream(folder, block, cost)
    gate_rows = {k: dict(current=r["hourly"], daily=r["quarter"]) for k, r in rows.items()}
    decision = daily.classify(gate_rows, counts)
    save(output / "result.json", dict(decision=decision, rows=[
        dict(seed=s, block=b, cost=c, **row) for (s,b,c),row in sorted(rows.items())]))
    return decision


def run():
    OUT.mkdir(exist_ok=False)
    state = dict(state="preparing", controller=os.getpid())
    try:
        save(OUT / "status.json", state)
        save(OUT / "clock.json", dict(active_start=time.monotonic(), cooling=False))
        subprocess.run([sys.executable, "-B", "-m", MODULE, "prepare"], cwd=ROOT, check=True)
        tables_sha = sha(OUT / "tables.json")
        for index, (seed, arm) in enumerate(CELLS):
            for phase in ("fit", "eval"):
                state = dict(state="running", controller=os.getpid(), index=index, seed=seed,
                             arm=arm, phase=phase, tables_sha=tables_sha)
                save(OUT / "status.json", state)
                with (OUT / f"{index}_{phase}.log").open("x") as log:
                    cmd = [sys.executable, "-B", "-u", "-m", MODULE, phase, str(index)]
                    with subprocess.Popen(cmd, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT) as child:
                        save(OUT / "status.json", dict(state, worker=child.pid))
                        check(child.wait() == 0, f"Cell {index} {phase} failed; see worker log")
        check(sources() == read(OUT / "sources.json") and tables_sha == sha(OUT / "tables.json"),
              "Changed comparison inputs before readout")
        save(OUT / "status.json", dict(state="complete", decision=readout(OUT)))
    except BaseException:
        save(OUT / "failure.json", dict(phase=state, traceback=traceback.format_exc()))
        save(OUT / "status.json", {**state, "state_before_failure": state["state"], "state": "failed"})
        raise


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("check", "run", "prepare", "fit", "eval"))
    parser.add_argument("index", nargs="?", type=int, choices=range(len(CELLS)))
    args = parser.parse_args()
    if args.command in ("fit", "eval") and args.index is not None:
        worker(args.index, args.command)
    elif args.index is not None or args.command in ("fit", "eval"):
        parser.error("Specify a cell index only for fit/eval workers")
    elif args.command == "run":
        run()
    elif args.command == "check":
        pins, tables = prepare()
        print(f"Verified {len(pins)} sources and {sum(map(len, tables.values()))} partition/arm bindings.")
    else:
        check(read(OUT / "status.json") == dict(state="preparing", controller=os.getppid()),
              "Preparation requires its controller")
        pins, tables = prepare()
        save(OUT / "sources.json", pins)
        save(OUT / "tables.json", tables)


if __name__ == "__main__":
    main()

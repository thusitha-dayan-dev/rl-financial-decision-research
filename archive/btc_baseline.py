"""BTCUSDT hourly-history RecurrentPPO baseline. See README.md for commands."""
import argparse
from pathlib import Path
import shutil


ROOT = Path(__file__).resolve().parent
REFERENCE = ROOT / "research/ppo_eth_sol/BTCUSDT/runs/matched_history"
RUNS = ROOT / "models/btc_hourly_baseline"
SYMBOL, HISTORY = "BTCUSDT", "hourly"


def baseline_inputs():
    from research.ppo_eth_sol import train as matched
    from research.ppo_quarter_hour_detail import jobs
    from research.reward_alignment_execution.common import check, read, sha

    plan = read(matched.OUT / "plan.json")
    for filename, key in (("sources.json", "contracts"), ("tables.json", "tables")):
        check(sha(REFERENCE / filename) == plan[key][SYMBOL], f"Reference changed: {filename}")
    contract = read(REFERENCE / "sources.json")
    check(contract["sources"] == matched.sources() and contract["history"] == HISTORY
          and contract["symbol"] == SYMBOL, "Different scientific recipe")
    frame, view = matched.partition(SYMBOL, "fit", HISTORY)
    binding = jobs.identity(view, HISTORY, frame.index)
    check(binding == read(REFERENCE / "tables.json")["0"][HISTORY], "Different fit calendar")
    return frame, view


def check_baseline():
    from research.ppo_hourly_detail.experiment import verify_pair
    from research.ppo_quarter_hour_detail import jobs
    from research.reward_alignment_execution import runner, study
    from research.reward_alignment_execution.common import check, sha

    frame, view = baseline_inputs()
    print(f"{SYMBOL} | {len(frame):,} fit rows | {frame.index[0]} to {frame.index[-1]}")
    for seed in (42, 43, 44):
        folder = REFERENCE / str(seed)
        meta = verify_pair(folder, seed, HISTORY)
        check(meta["tables_sha"] == sha(REFERENCE / "tables.json")
              and meta["binding"] == jobs.identity(view, HISTORY, frame.index), "Wrong saved fit calendar")
        env = jobs.environment(frame.iloc[:1025], view, seed, False, 0, folder / "normalizer.pkl")
        try:
            model = runner.ObservedPPO.load(folder / "final.zip", env=env, device="cpu")
            check(study.weights(model) == meta["weights"] and not env.normalizer.training,
                  "Wrong checkpoint or unfrozen normalization")
            model.policy.features_extractor.bind(view)
            obs = env.reset()
            check(obs.shape == (1, 86), "Unexpected baseline input")
            print(f"Seed {seed}: model, normalizer, hourly history and {meta['steps']:,}-step endpoint verified")
        finally:
            env.close()


def require_idle():
    import os
    import psutil

    for proc in psutil.process_iter(["name", "cmdline"]):
        args = proc.info["cmdline"] or []
        if proc.pid == os.getpid() or not (proc.info["name"] or "").lower().startswith("python"):
            continue
        study = "research.ppo_eth_sol.train" in args or "research.ppo_quarter_hour_detail.experiment" in args
        root_fit = any(Path(arg).name == "btc_baseline.py" for arg in args) and "train" in args
        if (study and any(s in args for s in ("run", "fit", "eval"))) or root_fit:
            raise RuntimeError(f"Training/evaluation process {proc.pid} is active. Finish that run first.")


def train(seed):
    from research.ppo_hourly_detail.experiment import verify_pair
    from baseline_model import fit
    from research.reward_alignment_execution.runner import setup_device
    from research.run_clock import ContinuousRunClock

    require_idle()
    frame, view = baseline_inputs()
    setup_device()
    # An independent, exclusive directory per run keeps published inputs and checkpoints intact.
    run = RUNS / f"seed_{seed}"
    run.mkdir(parents=True, exist_ok=False)
    for name in ("sources.json", "tables.json"):
        shutil.copyfile(REFERENCE / name, run / name)
    from research.reward_alignment_execution.common import read, save, sha
    local_sources = read(run / "sources.json")
    local_sources["sources"].update({name: sha(ROOT / name) for name in ("baseline_model.py", "btc_baseline.py")})
    save(run / "sources.json", local_sources)
    folder = run / str(seed)
    folder.mkdir()
    fit(folder, frame, view, seed, HISTORY, ContinuousRunClock(run))
    verify_pair(folder, seed, HISTORY)
    print(f"Saved model and normalizer: {folder}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="Verify the recipe and load all three saved BTC pairs without fitting")
    commands.add_parser("train", help="Train one fresh BTC reference fit").add_argument(
        "--seed", type=int, choices=(42, 43, 44), required=True)
    args = parser.parse_args()
    if args.command == "check":
        check_baseline()
    else:
        train(args.seed)

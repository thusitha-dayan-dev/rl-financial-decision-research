"""Serial calendar PPO comparison. Start with python -m research.ppo_calendar_history.experiment run."""
import argparse
import os
from pathlib import Path
import statistics
import subprocess
import sys
import time
import traceback

from research.reward_alignment_execution.common import BLOCKS, ROOT, check, read, save, sha

HERE = Path(__file__).resolve().parent
OUT = HERE / "run_daily"
MODULE = "research.ppo_calendar_history.experiment"
CELLS = [(42, "current"), (42, "daily"), (43, "daily"), (43, "current"),
         (44, "current"), (44, "daily")]
STEPS = 1048576
UPDATES = 64


def pins():
    from research.reward_alignment_execution import adapter, runner, study, common
    from research.ppo_calendar_history import candles, policy
    from research.ppo_close_comparison import io_publish
    adapter.verify_sources()
    paths = [Path(module.__file__) for module in (adapter, runner, study, common, candles, policy, io_publish)]
    paths += [Path(__file__), HERE/"protocol.md", Path(adapter.__file__).with_name("execution_base.py"),
              ROOT/"versions/version4.113_daily_ema_comparison/transform.py", ROOT/"research_access.py"]
    return {path.relative_to(ROOT).as_posix():sha(path) for path in paths}


class Clock:
    def __init__(self, output):
        self.path = output / "clock.json"
        self.last_break = read(self.path)["active_start"]

    def boundary(self):
        if time.monotonic() - self.last_break >= 18000:
            save(self.path, {"active_start":self.last_break, "cooling":True, "started_utc":time.time()})
            time.sleep(1200)
            self.last_break = time.monotonic()
            save(self.path, {"active_start":self.last_break, "cooling":False})


def fit(folder, frame, history, seed, arm, clock, index):
    import torch
    from .policy import make_env, make_model
    from research.reward_alignment_execution import study

    env = make_env(frame.iloc[:BLOCKS[0][1]], history, arm, seed, True, 8)
    try:
        model = make_model(env, seed)
        initial = study.weights(model)
        if index % 2:
            previous = read(folder.parent/str(index-1)/"fit.json")
            check(previous["initial"] == initial and previous["seed"] == seed, "Paired initialization")
        save(folder/"start.json", {"seed":seed,"arm":arm,"pid":os.getpid(),"initial":initial})
        recorder = study.Recorder(folder, clock)
        model.observer = recorder
        def count_adam(*args):
            recorder.counts["adam"] += 1
            check(recorder.counts["adam"] <= 5120, "Adam budget")
        hook = model.policy.optimizer.register_step_post_hook(count_adam)
        try:
            model.learn(STEPS, callback=recorder)
        finally:
            hook.remove()
        check(model.num_timesteps == recorder.counts["transitions"] == STEPS and
              model.update_count == UPDATES, "Incomplete fit endpoint")
        weights = model.policy.features_extractor.calendar_projection.weight.detach()
        from .candles import DAILY_WIDTH
        check(torch.isfinite(weights).all().item() and not weights[:,DAILY_WIDTH:].any().item()
              and weights[:,:DAILY_WIDTH].any().item() == (arm=="daily"), "Calendar projection visibility")
        model.save(folder/"final.zip")
        env.venv.save(folder/"normalizer.pkl")
        schedules = env.get_attr("schedules")
        if index % 2:
            for a,b in zip(previous["schedules"], schedules, strict=True):
                n=min(len(a),len(b))
                check(n>0 and a[:n]==b[:n],"Reset schedule mismatch")
        save(folder/"fit.json", dict(seed=seed,arm=arm,initial=initial,weights=study.weights(model),
             steps=model.num_timesteps,updates=model.update_count,counts=recorder.counts,schedules=schedules,
             model_sha=sha(folder/"final.zip"),rms_sha=sha(folder/"normalizer.pkl"),
             contract=sha(folder.parent/"sources.json")))
    finally:
        env.close()


def evaluate_stream(folder, subset, history, seed, arm, block, cost, clock, *, device="cuda:0", mandates=19, horizon=1024):
    import numpy as np
    from research.reward_alignment_execution import study, runner
    from .policy import make_env
    meta = read(folder/"fit.json")
    check((meta["arm"], meta["seed"]) == (arm,seed) and meta["contract"]==sha(folder.parent/"sources.json")
          and meta["model_sha"]==sha(folder/"final.zip") and meta["rms_sha"]==sha(folder/"normalizer.pkl"),
          "Evaluation pair or arm mismatch")
    env = make_env(subset,history,arm,seed,False,1,cost,folder/"normalizer.pkl",horizon)
    try:
        model = runner.ObservedPPO.load(folder/"final.zip",env=env,device=device)
        expected_weights = meta["weights"]
        check(study.weights(model)==expected_weights and not env.venv.training,"Frozen policy and normalizer")
        summaries=[]
        for i in range(mandates):
            summary, arrays, trades = study.evaluate_mandate(env,model,subset,i*horizon,0,clock,horizon=horizon)
            # Each explicit reset records its requested offset; next automatic reset uses zero.
            check(env.get_attr("schedules")[0][-2]["start"]==i*horizon,"Wrong mandate start")
            name = f"b{block}_c{cost}_m{i:02d}"
            trace = folder/(name+".npz")
            ledger = folder/(name+".json")
            check(not trace.exists() and not ledger.exists(),"Mandate already has evidence")
            with trace.open("xb") as handle:
                np.savez_compressed(handle,**arrays)
            save(ledger, {"summary":summary, "trades":trades})
            persisted = read(ledger)
            with np.load(trace,allow_pickle=False) as saved:
                study.verify_episode(persisted["summary"],saved,persisted["trades"])
            summaries.append(summary)
        check(study.weights(model)==expected_weights,"Policy changed in evaluation")
        if mandates==19:
            save(folder/f"block{block}_cost{cost}.json",study.aggregate(summaries))
    finally:
        env.close()


def classify(rows, fit_counts):
    required = {(s,b,c) for s in (42,43,44) for b in (1,2,3) for c in (0,1)}
    check(set(rows)==required and set(fit_counts)==set(CELLS),"Incomplete comparison")
    if min(fit_counts.values())<4096 or any(not v[a]["full_horizon"] or v[a]["trades"]<30
            for v in rows.values() for a in ("current","daily")):
        return "INSUFFICIENT_SUPPORT"
    for seed,cost in sorted({(s,c) for s,_,c in required}):
        subset=[rows[seed,b,cost] for b in (1,2,3)]
        gains=[v["daily"]["mean_log"]-v["current"]["mean_log"] for v in subset]
        if (statistics.mean(gains)<=.0001 or sum(g>.0001 for g in gains)<2 or
            any(v["daily"]["drawdown"]>v["current"]["drawdown"]+.01 for v in subset)):
            return "NO_CONSISTENT_IMPROVEMENT"
    for row in rows.values():
        t=row["daily"]
        if t["net"]<=t["allowance"] or t["mean_log"]<=.0001 or t["drawdown"]>.10:
            return "RELATIVE_IMPROVEMENT_ONLY"
    return "DEVELOPMENT_CANDIDATE"


def readout():
    rows={}
    counts={}
    for index,(seed,arm) in enumerate(CELLS):
        folder=OUT/str(index)
        meta=read(folder/"fit.json")
        check((seed,arm,STEPS,UPDATES)==(meta["seed"],meta["arm"],meta["steps"],meta["updates"])
              and meta["model_sha"]==sha(folder/"final.zip") and meta["rms_sha"]==sha(folder/"normalizer.pkl"),
              "Final endpoint mismatch")
        counts[seed,arm]=meta["counts"]["eligible"]
        for block in (1,2,3):
            for cost in (0,1):
                rows.setdefault((seed,block,cost),{})[arm]=read(folder/f"block{block}_cost{cost}.json")
    decision=classify(rows,counts)
    save(OUT/"result.json",dict(decision=decision,rows=[dict(seed=s,block=b,cost=c,**row)
                                   for (s,b,c),row in sorted(rows.items())]))
    return decision


def worker(index, phase):
    from research.reward_alignment_execution import runner, study
    from .candles import build_history
    check(pins()==read(OUT/"sources.json"), "Sources changed")
    clock=Clock(OUT)
    clock.boundary()
    runner.setup_device()
    frame=study.load_data()
    history=build_history(frame)
    seed,arm=CELLS[index]
    folder=OUT/str(index)
    if phase=="fit":
        folder.mkdir()
        fit(folder,frame,history,seed,arm,clock,index)
    else:
        for block,(lo,hi) in enumerate(BLOCKS[1:],start=1):
            for cost in (0,1):
                evaluate_stream(folder,frame.iloc[lo:hi],history,seed,arm,block,cost,clock)


def run():
    OUT.mkdir(exist_ok=False)
    try:
        # Heavy imports live in serial children so the supervisor keeps little RAM.
        subprocess.run([sys.executable,"-B","-m",MODULE,"prepare"],check=True)
        save(OUT/"clock.json",dict(active_start=time.monotonic(),cooling=False))
        for index,(seed,arm) in enumerate(CELLS):
            for phase in ("fit","eval"):
                info=dict(state="running",index=index,seed=seed,arm=arm,phase=phase,controller=os.getpid())
                save(OUT/"status.json",info)
                with (OUT/f"{index}_{phase}.log").open("x") as log:
                    child=subprocess.Popen([sys.executable,"-B","-u","-m",MODULE,phase,str(index)],
                                           stdout=log,stderr=subprocess.STDOUT)
                    save(OUT/"status.json",dict(info,worker=child.pid))
                    check(child.wait()==0,f"Cell {index} {phase} failed; inspect worker log")
        save(OUT/"status.json",dict(state="complete",decision=readout()))
    except BaseException:
        save(OUT/"failure.json",dict(traceback=traceback.format_exc()))
        previous=read(OUT/"status.json") if (OUT/"status.json").exists() else {}
        save(OUT/"status.json",{**previous,"state":"failed"})
        raise


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("command",choices=("run","prepare","fit","eval"))
    parser.add_argument("index",nargs="?",type=int,choices=range(len(CELLS)))
    args=parser.parse_args()
    if args.command=="run":
        run()
    elif args.command=="prepare" and not (OUT/"sources.json").exists():
        from .check_inputs import check_inputs
        save(OUT/"input_coverage.json",check_inputs())
        save(OUT/"sources.json",pins())
    elif args.command in ("fit","eval") and args.index is not None:
        worker(args.index,args.command)
    else:
        parser.error("Invalid stage or existing output")

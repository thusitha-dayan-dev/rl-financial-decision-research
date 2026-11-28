"""Publish paired economics from completed BTC evaluation artifacts."""
from pathlib import Path
import argparse
import json
import os

from research.reward_alignment_execution.common import check, read, sha

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUN = HERE / "run"
REPORT = HERE / "comparison_readout.md"
CELLS = {42: (0, 1), 43: (3, 2), 44: (4, 5)}


def publish():
    from research.ppo_quarter_hour_detail.jobs import check_pair, saved_stream
    from research.ppo_hourly_detail.experiment import verify_pair
    from research.ppo_calendar_history.experiment import classify

    state = read(RUN / "status.json")
    final = state["state"] == "complete"
    pairs = {}
    counts = {}
    for seed, (hour, quarter) in CELLS.items():
        folders = [RUN / str(hour), RUN / str(quarter)]
        if not all((f / "block3_cost1.json").exists() for f in folders):
            continue
        metadata = [verify_pair(f, seed, arm) for f, arm in zip(folders, ("hourly", "quarter"))]
        check_pair(*metadata)
        for m, arm in zip(metadata, ("current", "daily")):
            check(m["counts"]["transitions"] == 1048576 and m["updates"] == 64, "Wrong endpoint")
            counts[seed, arm] = m["counts"]["eligible"]
        for block in (1, 2, 3):
            for cost in (0, 1):
                pairs[seed, block, cost] = {
                    arm: saved_stream(f, block, cost) for f, arm in zip(folders, ("hourly", "quarter"))
                }
    if final:
        original = read(RUN / "result.json")
        gate = {key: dict(current=v["hourly"], daily=v["quarter"]) for key, v in pairs.items()}
        decision = classify(gate, counts)
        check(len(pairs) == len(original["rows"]) == 18 and
              state["decision"] == original["decision"] == decision, "Final decision mismatch")
        for r in original["rows"]:
            pair = pairs[r["seed"], r["block"], r["cost"]]
            check(all(pair[arm] == r[arm] for arm in pair), "Final stream mismatch")
    else:
        decision = f"Partial results, run status {state['state']}"
    lines = ["# BTC hourly versus 15-minute candles", "", f"**{decision}**", "",
             "Each seed/cost row pools 57 separately capitalized development mandates. The gain column counts blocks above the registered 1 bp mean log-growth margin.",
             "", "|Seed|Cost|Net USDT hourly / 15m|Trades hourly / 15m|Worst drawdown % hourly / 15m|Gain blocks|",
             "|---|---|---:|---:|---:|---:|"]
    economics = []
    for seed in CELLS:
        for cost, label in enumerate(("Base", "Stress")):
            if (seed, 3, cost) not in pairs:
                continue
            h, q = ([pairs[seed, b, cost][arm] for b in (1, 2, 3)] for arm in ("hourly", "quarter"))
            gain = sum(y["mean_log"] - x["mean_log"] > .0001 for x, y in zip(h, q))
            def total(rows, column):
                return sum(v[column] for v in rows)
            lines.append(f"|{seed}|{label}|{total(h,'net'):,.2f} / {total(q,'net'):,.2f}|"
                         f"{total(h,'trades')} / {total(q,'trades')}|"
                         f"{100*max(v['drawdown'] for v in h):.2f} / "
                         f"{100*max(v['drawdown'] for v in q):.2f}|{gain}/3|")
            for arm, group in (("hourly",h), ("15m",q)):
                trades = total(group, "trades")
                ratio = lambda key: f"{total(group,key)/trades:.2f}" if trades else "n/a"
                economics.append(f"|{seed}|{label}|{arm}|{ratio('net')}|{ratio('executed_gross')}|"
                                 f"{total(group,'fees'):,.2f}|{total(group,'funding'):,.2f}|"
                                 f"{total(group,'slippage'):,.2f}|")
    lines.extend(["", "|Seed|Cost|Arm|Net/trade|Executed gross/trade|Fees|Signed funding|Recorded slippage|",
                  "|---|---|---|---:|---:|---:|---:|---:|", *economics, "",
                  "Executed gross includes the effect of slippage in fill prices. The registered comparison uses three seeds and both costs. Reused development blocks do not establish unseen-market profitability.",
                  "", "[Registered protocol](README.md) · [Run status](run/status.json)."])
    tmp = REPORT.with_suffix(".tmp")
    tmp.write_text("\n".join(lines)+"\n", encoding="utf8")
    os.replace(tmp, REPORT)
    return final, decision


def record_final(decision):
    # Preserve the documents as they stand at completion, including intervening work.
    folder = HERE / "report_baseline"
    folder.mkdir(exist_ok=True)
    files = (ROOT/"README.md", ROOT/"research_status.md", HERE/"progress.md")
    link = "research/ppo_quarter_hour_detail/comparison_readout.md"
    sentence = f"The completed [BTC hourly versus 15-minute comparison]({link}) returned **{decision}**."
    mapping = []
    for f in files:
        snapshot = folder/f.name
        if not snapshot.exists():
            snapshot.write_bytes(f.read_bytes())
        mapping.append(dict(original=f.relative_to(ROOT).as_posix(),
                            preserved=snapshot.relative_to(ROOT).as_posix(), sha256=sha(snapshot)))
    (folder/"mapping.json").write_text(json.dumps(mapping,indent=2)+"\n",encoding="utf8")
    for f in files:
        t = f.read_text(encoding="utf8")
        if f.name == "progress.md":
            end = f"**Final saved comparison: {decision}.** [Report](comparison_readout.md)."
            if end not in t:
                f.write_text(t.rstrip()+"\n\n"+end+"\n",encoding="utf8")
            continue
        if sentence in t:
            continue
        lines = t.splitlines()
        for index, line in enumerate(lines):
            if "The BTC hourly versus 15-minute comparison restarted" in line:
                lines[index] = sentence
                break
        else:
            lines.insert(2,sentence+"\n")
        t="\n".join(lines).replace("Finish the BTC history comparison before selecting further market training.",
                    "Use the completed BTC comparison when choosing the common history input for the cross-market plan.")
        f.write_text(t+"\n",encoding="utf8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--after-controller", type=int)
    args = parser.parse_args()
    if args.after_controller:
        import psutil
        state = read(RUN/"status.json")
        if state["state"]=="running":
            proc = psutil.Process(args.after_controller)
            check(proc.pid==state["controller"] and
                  "research.ppo_quarter_hour_detail.experiment" in proc.cmdline(), "Controller identity")
            proc.wait()
    final, decision = publish()
    if final:
        record_final(decision)
    print(decision)

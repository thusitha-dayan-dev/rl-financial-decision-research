"""Chronological, saved-outcome screen of native pre-entry market features."""
from pathlib import Path
import hashlib
import json
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
BTC = HERE.parent
ROOT = HERE.parents[4]
DATA = BTC.parents[1] / "data/btc_hourly"
sys.path.insert(0, str(BTC / "runtime"))
from research_access import require_access
from research.reward_alignment_execution.adapter import MandateEnv

SEEDS = (42, 43, 44)
INPUTS = {}
JOIN_CHECKS = []


def pin(path):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    INPUTS[path.relative_to(ROOT).as_posix()] = digest
    return digest


def save_json(path, payload):
    path.write_text(json.dumps(payload, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def correlation(x, y):
    if np.unique(x).size < 2 or np.unique(y).size < 2:
        return np.nan
    return float(spearmanr(x, y).statistic)


def auc(x, y):
    return float(roc_auc_score(y, x)) if np.unique(y).size == 2 else np.nan


def load_block(block, manifest):
    path = DATA / f"dev{block}.parquet"
    assert pin(path) == manifest["files"][path.name]
    frame = pd.read_parquet(path)
    calendar = manifest["tables"][str(block)]["hourly"]
    assert len(frame) == calendar["rows"]
    assert str(frame.index[0]) == calendar["first"] and str(frame.index[-1]) == calendar["last"]
    assert hashlib.sha256(frame.index.as_unit("ns").asi8.tobytes()).hexdigest() == calendar["timestamps_sha"]
    env = MandateEnv(frame, training=False)
    try:
        features = pd.DataFrame(env.features, index=frame.index, columns=env.df.columns)
        assert features.shape[1] == 60 and np.isfinite(features.to_numpy()).all()
    finally:
        env.close()
    next_start = None
    if block < 3:
        next_start = pd.Timestamp(manifest["tables"][str(block + 1)]["hourly"]["first"])
    groups = {}
    for seed in SEEDS:
        for cost in (0, 1):
            path = BTC / f"wait_audit/s{seed}_b{block}_c{cost}.csv"
            pin(path)
            labels = pd.read_csv(path)
            assert not labels.duplicated(["mandate", "request"]).any()
            assert (labels.seed == seed).all() and (labels.block == block).all() and (labels.cost == cost).all()
            absolute_request = labels.mandate * 1024 + labels.request
            np.testing.assert_array_equal(absolute_request + 1, labels.fill)
            assert (labels.request >= 0).all()
            assert (labels.fill + 96 <= (labels.mandate + 1) * 1024).all()
            if next_start is not None:
                assert (frame.index[(labels.fill + 96).to_numpy()] < next_start).all()
            for mandate, selected in labels.groupby("mandate"):
                stem = BTC / f"run/{seed}/b{block}_c{cost}_m{mandate:02d}"
                pin(stem.with_suffix(".npz"))
                pin(stem.with_suffix(".json"))
                ledger = json.loads(stem.with_suffix(".json").read_text())
                trade_sides = {trade["entry_step"]: 1 if trade["direction"] == 1 else 2
                               for trade in ledger["trades"]}
                with np.load(stem.with_suffix(".npz"), allow_pickle=False) as trace:
                    request = selected.request.to_numpy(dtype=int)
                    np.testing.assert_array_equal(trace["actions"][request], selected.side)
                    np.testing.assert_array_equal(trace["execution"][request + 1, 0], selected.fill)
                    np.testing.assert_array_equal(trace["execution"][request + 1, 2], selected.side)
                    assert (trace["execution"][request + 1, 3] == 1).all()
                assert all(trade_sides[row.fill] == row.side for row in selected.itertuples())
            x = features.iloc[absolute_request.to_numpy()].reset_index(drop=True)
            labels["request_time"] = frame.index[absolute_request.to_numpy()].astype(str)
            labels["direction_target"] = labels.long - labels.short
            labels["loss_only"] = labels[["long", "short"]].max(axis=1) <= 0
            labels["chosen"] = np.where(labels.side == 1, labels.long, labels.short)
            groups[seed, cost] = (x, labels)
            JOIN_CHECKS.append(dict(seed=seed, block=block, cost=cost, rows=len(labels),
                                    first=labels.request_time.min(), last=labels.request_time.max()))
    return groups


def select_features(groups):
    names = sorted(groups[42, 0][0].columns)
    screening = []
    for name in names:
        directions, waits = [], []
        for seed in SEEDS:
            x, labels = groups[seed, 0]
            directions.append(correlation(x[name], labels.direction_target))
            waits.append(auc(x[name], labels.loss_only))
        direction = float(np.mean(directions))
        wait = float(np.mean(waits))
        screening.append(dict(feature=name, direction_mean_rho=direction, wait_mean_auc=wait))
    screen = pd.DataFrame(screening)
    screen.to_csv(HERE / "block1_screen.csv", index=False)
    assert screen[["direction_mean_rho", "wait_mean_auc"]].notna().all().all()
    direction_row = screen.loc[screen.direction_mean_rho.abs().idxmax()]
    wait_row = screen.loc[(screen.wait_mean_auc - .5).abs().idxmax()]
    selected = {}
    for task, row, sign in [("direction", direction_row, 1 if direction_row.direction_mean_rho >= 0 else -1),
                            ("wait", wait_row, 1 if wait_row.wait_mean_auc >= .5 else -1)]:
        name = row.feature
        selected[task] = dict(feature=name, sign=sign, cutoffs={
            str(seed): float((sign * groups[seed, 0][0][name]).quantile(.5 if task == "direction" else 2/3))
            for seed in SEEDS})
    selected["block1_input_hashes"] = dict(INPUTS)
    save_json(HERE / "selection.json", selected)
    return selected, screen


def measure(block, groups, selected, screen):
    all_scores, results, decisions = [], [], []
    for (seed, cost), (x, labels) in groups.items():
        for candidate in screen.itertuples():
            direction_sign = 1 if candidate.direction_mean_rho >= 0 else -1
            wait_sign = 1 if candidate.wait_mean_auc >= .5 else -1
            all_scores.append(dict(block=block, seed=seed, cost=cost, feature=candidate.feature,
                                   direction_rho=correlation(direction_sign*x[candidate.feature], labels.direction_target),
                                   wait_auc=auc(wait_sign*x[candidate.feature], labels.loss_only)))
        direction, wait = selected["direction"], selected["wait"]
        direction_score = direction["sign"] * x[direction["feature"]]
        wait_score = wait["sign"] * x[wait["feature"]]
        choose_long = direction_score >= direction["cutoffs"][str(seed)]
        cash = np.where(choose_long, labels.long, labels.short)
        skip = wait_score >= wait["cutoffs"][str(seed)]
        chosen = labels.chosen
        strata = labels.assign(skip=skip).groupby(["mandate", "side"])
        reference = sum(-g.skip.sum() * g.chosen.mean() for _, g in strata)
        avoided = -chosen[skip].clip(upper=0).sum()
        foregone = chosen[skip].clip(lower=0).sum()
        uplift = -chosen[skip].sum()
        retained = chosen[~skip].sum()
        assert np.isclose(avoided - foregone, uplift)
        assert np.isclose(retained - chosen.sum(), uplift)
        rho = correlation(direction_score, labels.direction_target)
        wait_auc = auc(wait_score, labels.loss_only)
        untied = labels.direction_target != 0
        accuracy = float((choose_long[untied] == (labels.direction_target[untied] > 0)).mean())
        row = dict(block=block, seed=seed, cost=cost, n=len(labels),
                   direction_rho=rho, direction_accuracy=accuracy, direction_ties=int((~untied).sum()),
                   direction_cash=float(cash.sum()), long_cash=float(labels.long.sum()),
                   short_cash=float(labels.short.sum()), original_cash=float(chosen.sum()),
                   wait_auc=wait_auc, loss_only=int(labels.loss_only.sum()), skipped=int(skip.sum()),
                   retained=int((~skip).sum()), retained_cash=float(retained),
                   avoided_loss=float(avoided), foregone_gain=float(foregone),
                   uplift=float(uplift), matched_uplift=float(reference))
        row["direction_pass"] = bool(len(labels) >= 30 and rho > 0 and cash.sum() > 0
                                     and cash.sum() > max(labels.long.sum(), labels.short.sum()))
        row["wait_pass"] = bool(wait_auc > .5 and retained > 0 and uplift > max(0, reference)
                                and (~skip).sum() >= 30 and skip.sum() >= 1)
        results.append(row)
        decisions.append(labels.assign(direction_score=direction_score, wait_score=wait_score,
                                        predicted_side=np.where(choose_long, 1, 2),
                                        direction_cash=cash, skip=skip))
    return all_scores, results, decisions


def write_stability(scores):
    later = scores[scores.block > 1]
    stability = later.groupby("feature").agg(
        direction_positive=("direction_rho", lambda x: (x > 0).sum()),
        rho_min=("direction_rho", "min"), rho_max=("direction_rho", "max"),
        wait_positive=("wait_auc", lambda x: (x > .5).sum()),
        auc_min=("wait_auc", "min"), auc_max=("wait_auc", "max"))
    stability.to_csv(HERE / "feature_stability.csv")
    rows = ["# Exploratory associations across all 60 features", "",
            "This table was identified after examining both later periods. It is a description of recurring signs, not an independently confirmed feature shortlist. The original selected-rule results remain the primary screen. Positive association can coexist with losses after costs. Feature score signs were fixed from block 1.", "",
            "| Feature | Association | Later cells in expected direction | Range |",
            "|---|---|---:|---:|"]
    for feature, row in stability.iterrows():
        if row.direction_positive == 12:
            rows.append(f"| {feature} | Direction Spearman rho | 12/12 | {row.rho_min:.3f} to {row.rho_max:.3f} |")
        if row.wait_positive == 12:
            rows.append(f"| {feature} | Loss-only AUC | 12/12 | {row.auc_min:.3f} to {row.auc_max:.3f} |")
    rows += ["", "These observations supply specific hypotheses for a separately bounded check of conditional outcomes. Their strength, joint contribution and usefulness to the trained network remain unmeasured. More features were examined than appear in this table. No additional economic rule was selected or evaluated after seeing these later scores.", "",
             "[All feature stability](feature_stability.csv) · [Original selection screen](block1_screen.csv)."]
    (HERE / "exploratory_associations.md").write_text("\n".join(rows) + "\n", encoding="utf-8")


def report(results, selected):
    later = results[results.block > 1]
    counts = dict(direction_positive_rank=int((later.direction_rho > 0).sum()),
                  direction_positive_cash=int((later.direction_cash > 0).sum()),
                  direction_pass=int(later.direction_pass.sum()),
                  wait_auc_above_half=int((later.wait_auc > .5).sum()),
                  wait_positive_retained_cash=int((later.retained_cash > 0).sum()),
                  wait_beats_matched_skip=int((later.uplift > later.matched_uplift).sum()),
                  wait_pass=int(later.wait_pass.sum()))
    save_json(HERE / "summary.json", counts)
    lines = ["# BTC feature usefulness on saved entry outcomes", "",
             f"Direction selected from block 1 — {selected['direction']['feature']}, sign {selected['direction']['sign']}.",
             f"WAIT selected from block 1 — {selected['wait']['feature']}, sign {selected['wait']['sign']}.", "",
             *[f"- {key.replace('_', ' ')} — {value}/12 later cells." for key, value in counts.items()], "",
             "| Seed | Block | Cost | Rows | Direction rho | Direction cash | WAIT AUC | Kept | Kept cash | Skip uplift | Matched skip uplift |",
             "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for row in later.itertuples():
        lines.append(f"| {row.seed} | {row.block} | {['Base','Stress'][row.cost]} | {row.n} | {row.direction_rho:.3f} | {row.direction_cash:+.2f} | {row.wait_auc:.3f} | {row.retained} | {row.retained_cash:+.2f} | {row.uplift:+.2f} | {row.matched_uplift:+.2f} |")
    decision = "A selected rule met its screening criteria in every later cell." if counts["direction_pass"] == 12 or counts["wait_pass"] == 12 else "Neither selected rule met its screening criteria across all later cells. Do not promote these rules on this evidence."
    lines += ["", decision, "",
              "This measured association and two explicitly specified single-feature rules. It does not measure what the DQN or PPO network uses, or what would happen after removing a feature and retraining. Time-of-day sine/cosine coordinates and nonlinear interactions can contain information missed by this one-feature monotonic screen.", "",
              "Features come from the request bar, one row before execution, using the native 60-column preprocessing before online normalization. Source, time-index and delayed-action ledger identities were checked. Funding settlement outcomes were excluded from features. LONG and SHORT targets include native costs and funding under the saved isolated trade convention of at most 96 bars. WAIT is zero cash for the isolated comparison. Reported totals use original per-opportunity account sizes and do not compose into a portfolio return. Changes in replacement entries, occupancy and sizing require sequential evaluation.", "",
              "The sample is 2,547 executed entries from the frozen DQN policies. Original WAIT decisions and 257 entries lacking the full 96-bar horizon are excluded. Shared market timestamps, overlapping target horizons and seeds/costs prevent treating rows or cells as independent market evidence. Features and labels are evaluated on already consumed development periods. Selection over 60 features is optimistic on block 1; frozen later scoring reduces selection bias but does not create a fresh holdout. No p-values, causal attribution or claim that low-scoring features are useless.", "",
              "[Plan](plan.md) · [Frozen selection](selection.json) · [All feature scores](all_feature_scores.csv) · [Exploratory recurring associations](exploratory_associations.md) · [Selected-rule economics](cells.csv) · [Row decisions](decisions.csv) · [Input verification](verification.json)."]
    (HERE / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    fig, axes = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
    for seed in SEEDS:
        for cost in (0, 1):
            part = results[(results.seed == seed) & (results.cost == cost)].sort_values("block")
            style = "-" if cost == 0 else "--"
            label = f"Seed {seed}, {['base','stress'][cost]}"
            axes[0].plot(part.block, part.direction_rho, marker="o", linestyle=style, label=label)
            axes[1].plot(part.block, part.wait_auc, marker="o", linestyle=style, label=label)
    for ax, task, baseline, metric in zip(axes, ["direction", "wait"], [0, .5], ["Oriented Spearman rho", "Loss-only AUC"]):
        ax.axhline(baseline, color="gray", linewidth=1)
        ax.set(xticks=[1, 2, 3], xticklabels=["Selection\nblock 1", "Later\nblock 2", "Later\nblock 3"],
               ylabel=metric, title=selected[task]["feature"])
    axes[1].legend(fontsize=7)
    fig.savefig(HERE / "selected_features.png", dpi=160)
    plt.close(fig)
    print(json.dumps(counts, indent=2))
    print(later.to_string(index=False))


def main():
    if (HERE / "selection.json").exists():
        raise FileExistsError("Existing frozen selection; inspect saved outputs before a rerun")
    manifest = json.loads((BTC / "inputs.json").read_text())
    require_access(ROOT / manifest["source"], "development", ROOT / "research/data_use_registry.json")
    for name, expected in manifest["runtime"].items():
        assert pin(BTC / "runtime" / name) == expected
    pin(BTC / "inputs.json")
    pin(HERE / "plan.md")
    first = load_block(1, manifest)
    selected, screen = select_features(first)
    selection_hash = pin(HERE / "selection.json")
    print("Frozen selection", {key: selected[key] for key in ("direction", "wait")}, flush=True)
    scores, cells, decisions = measure(1, first, selected, screen)
    for block in (2, 3):
        block_scores, block_cells, block_decisions = measure(block, load_block(block, manifest), selected, screen)
        scores.extend(block_scores)
        cells.extend(block_cells)
        decisions.extend(block_decisions)
    combined = pd.concat(decisions, ignore_index=True)
    assert len(combined) == 2547 and not combined.duplicated(["seed", "block", "cost", "mandate", "request"]).any()
    combined.to_csv(HERE / "decisions.csv", index=False)
    pd.DataFrame(scores).to_csv(HERE / "all_feature_scores.csv", index=False)
    write_stability(pd.DataFrame(scores))
    results = pd.DataFrame(cells)
    results.to_csv(HERE / "cells.csv", index=False)
    for name, expected in INPUTS.items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected
    save_json(HERE / "verification.json", dict(passed=True, scope="Source hashes, causal row joins and saved arithmetic; internal verification",
              rows=len(combined), selection_sha256=selection_hash, joins=JOIN_CHECKS, inputs=INPUTS))
    report(results, selected)


if __name__ == "__main__":
    main()

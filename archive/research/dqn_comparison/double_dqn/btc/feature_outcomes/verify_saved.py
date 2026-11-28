"""Recompute saved metrics with rank sums, without models or market replay."""
from pathlib import Path
import hashlib
import json

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]


def main():
    receipt = json.loads((HERE / "verification.json").read_text())
    for name, expected in receipt["inputs"].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected
    rows = pd.read_csv(HERE / "decisions.csv")
    cells = pd.read_csv(HERE / "cells.csv")
    assert len(rows) == 2547 and len(cells) == 18
    screen = pd.read_csv(HERE / "block1_screen.csv")
    selection = json.loads((HERE / "selection.json").read_text())
    assert screen.loc[screen.direction_mean_rho.abs().idxmax(), "feature"] == selection["direction"]["feature"]
    assert screen.loc[(screen.wait_mean_auc - .5).abs().idxmax(), "feature"] == selection["wait"]["feature"]
    later = rows[rows.block > 1]
    assert len(later) == 1677
    for cell in cells.itertuples():
        group = rows[(rows.seed == cell.seed) & (rows.block == cell.block) & (rows.cost == cell.cost)]
        assert len(group) == cell.n
        np.testing.assert_allclose(group.direction_target, group.long - group.short, atol=1e-8)
        np.testing.assert_array_equal(group.loss_only, (group.long <= 0) & (group.short <= 0))
        np.testing.assert_allclose(group.chosen, np.where(group.side == 1, group.long, group.short))
        predicted_cash = np.where(group.predicted_side == 1, group.long, group.short)
        np.testing.assert_allclose(predicted_cash.sum(), cell.direction_cash)
        target = group.direction_target.rank(method="average")
        score = group.direction_score.rank(method="average")
        np.testing.assert_allclose(np.corrcoef(score, target)[0, 1], cell.direction_rho, atol=1e-10)
        rank = group.wait_score.rank(method="average")
        positive = group.loss_only
        npos, nneg = int(positive.sum()), int((~positive).sum())
        value = (rank[positive].sum() - npos * (npos + 1) / 2) / (npos * nneg)
        np.testing.assert_allclose(value, cell.wait_auc, atol=1e-10)
        np.testing.assert_allclose(group.loc[~group.skip, "chosen"].sum(), cell.retained_cash)
        matched = 0.
        for _, subgroup in group.groupby(["mandate", "side"]):
            matched -= subgroup.chosen.sum() * subgroup.skip.mean()
        np.testing.assert_allclose(matched, cell.matched_uplift, atol=1e-8)
        np.testing.assert_allclose(cell.retained_cash - cell.original_cash, cell.uplift, atol=1e-8)
    result = dict(passed=True, rows=2547, cells=18,
                  scope="Internal saved-result check with separately recomputed rank and cash formulas; not independent review",
                  files={p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                         for p in HERE.iterdir() if p.suffix in (".csv", ".json", ".py", ".md", ".png")
                         and p.name != "saved_checks.json"})
    (HERE / "saved_checks.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("Saved arithmetic and identity checks passed for 2,547 rows and 18 cells.")


if __name__ == "__main__":
    main()

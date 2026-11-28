# Calibration selection versus matched random thinning

The registered comparison is complete. The 4-hour calibrated subset outperformed
most matched random subsets on these reused TRAIN periods. The 1-hour subset did
not. This is descriptive support for further studying the 4-hour selection
mechanism, not a passed strategy screen or evidence of future profitability.

## Fixed comparison

For each horizon and fold, 2,000 controls uniformly retained original-model
trades without replacement, preserving exactly the calibrated trade count in
each UTC entry-month and original-direction group. Directions, holding duration,
fees and funding were unchanged. The same draws were evaluated at both costs.
No model was fitted and no protected outcomes were opened.

All monetary values below are summed constant-notional basis points, not account
return percentages. Crossing costs of 1 or 5 bps per leg are in addition to
5 bps taker fees per leg and historical funding.

| Horizon | Crossing/leg | Selected net | Random median | Random p95 | Controls at least as good |
|---|---:|---:|---:|---:|---:|
| 1 hour | 1 | -186.270 | -242.759 | 775.900 | 46.35% |
| 1 hour | 5 | -546.411 | -602.871 | 415.375 | 46.35% |
| 4 hours | 1 | 1,892.563 | -331.238 | 1,680.697 | 3.65% |
| 4 hours | 5 | 1,236.767 | -986.762 | 1,024.840 | 3.65% |

These percentages are conditional reference ranks, not p-values or probabilities
that the strategy will work. The two cost rows are paired, not independent
confirmations. The 2,000 draws are not new market observations.

## Fold results at 5 bps crossing per leg

| Horizon | Fold | Original trades | Selected trades | Selected net | Random median | Random p95 |
|---|---:|---:|---:|---:|---:|---:|
| 1 hour | 1 | 465 | 0 | 0.000 | 0.000 | 0.000 |
| 1 hour | 2 | 95 | 10 | -73.591 | -35.958 | 932.121 |
| 1 hour | 3 | 84 | 35 | -472.820 | -565.621 | -269.468 |
| 4 hours | 1 | 487 | 63 | 327.800 | -934.344 | 891.275 |
| 4 hours | 2 | 132 | 1 | 0.138 | -22.673 | 165.105 |
| 4 hours | 3 | 106 | 18 | 908.828 | -65.867 | 572.987 |

All selected trades belong to strata with alternative selections available.
An inactive fold is not evidence of successful selection. In particular, one
trade in the middle 4-hour fold cannot establish reliability in that period.

## Risk and concentration

At stress cost, observed closed-trade drawdown is 921.750 bps for 1 hour and
1,153.178 bps for 4 hours; random medians are 917.652 and 1,856.614 respectively.
This is initial-zero cumulative closed-trade arithmetic, not portfolio
mark-to-market drawdown.

Removing the five largest positive trades leaves 1-hour net -1,354.634 bps
(random median -1,500.462; p95 -783.493; rank 38.20%) and 4-hour net
-1,510.993 bps (random median -2,735.564; p95 -1,045.020; rank 11.10%).
The 4-hour observation remains dependent on a small collection of large wins.
This sensitivity is reported honestly; it is not a newly substituted gate.

## Decision and limits

The frozen descriptive stronger_subset_evidence rule is false for 1 hour and
true for 4 hours. It tests pooled net above zero and control p95 at both costs,
and net above each active fold's control median with movable selections.
It cannot override v4.65's failed minimum of 20 trades in every fold: the
4-hour counts remain 63/1/18. No model is promoted.

This comparison makes indiscriminate trade reduction a less persuasive account
of the 4-hour improvement under this reference family. It does not isolate the
cause: within-month regime exposure, volatility and serial clustering are not
matched. Repeated TRAIN inspection and candidate selection also limit inference.
It does not diagnose all historical PPO losses or establish a reward-code bug.

The bounded comparison is closed. Preserve the 4-hour observation as an
exploratory candidate. A future confirmation requires a separately frozen
protocol and genuinely unexamined observations; no threshold, window or seed
search, automatic 2M PPO batch, protected-test opening or live deployment follows
from this result. See decision.md for the next research boundary.

## Verification

- Five focused tests and the full 338-test suite passed; logs are retained.
- The registered run passed exact replay and all 10 artifact hashes.
- A separate literal calculation checked 172,000 stratum draw-count identities
  and 96,000 saved draw metrics, with no new fits or draws.
- Independent review scope and completion are tracked in review.md.

The pinned registered_run/report.md contains a Markdown layout defect in its
fold table after the 1-hour interpretation bullets. Its numbers are unchanged;
the complete table above provides a readable rendering without mutating the
registered evidence.

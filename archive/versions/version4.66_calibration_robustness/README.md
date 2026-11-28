# v4.66: frozen calibration robustness and PnL attribution

Descriptive audit of BOTH original/corrected policies at1h/4h. No new fit,
recalibration, strategy rule or protected-data evaluation. v4.65 failed
progression gates remain failed. Same-entry LONG/SHORT controls reuse
model-selected timestamps and are conditional comparisons, not independent
deployable strategies. No statistical significance claim.

All net values below are summed constant-notional bps, not account return
percentages. Cost1/5 refers to crossing per leg, plus5bps taker/leg and
historical funding. Horizons are separate studies.

| Horizon | Arm | Cost | Net | Same-entry LONG | Same-entry SHORT | Worst leave-month-out net | Top5 removed net |
|---|---|---:|---:|---:|---:|---:|---:|
| 1h | original | 1 | -7330.834 | -8269.856 | -7185.463 | -7882.240 (2023-03) | -9740.708 |
| 1h | original | 5 | -12482.607 | -13421.629 | -12337.236 | -12865.346 (2023-01) | -14851.493 |
| 1h | corrected | 1 | -186.270 | -186.270 | -894.154 | -446.011 (2023-04) | -1034.857 |
| 1h | corrected | 5 | -546.411 | -546.411 | -1254.295 | -798.043 (2023-04) | -1354.634 |
| 4h | original | 1 | -4728.155 | -8401.810 | -8998.672 | -6005.571 (2023-03) | -7924.437 |
| 4h | original | 5 | -10528.315 | -14201.971 | -14798.832 | -11493.240 (2023-03) | -13683.790 |
| 4h | corrected | 1 | 1892.563 | -1490.774 | -476.616 | 850.558 (2022-05) | -895.038 |
| 4h | corrected | 5 | 1236.767 | -2146.571 | -1132.413 | 330.925 (2022-05) | -1510.993 |

Months use UTC entry time. Zero-trade months remain in the denominator.
Removing a month/winner is a sensitivity diagnostic, not an ex-ante rule
and not evidence that a winning month should be excluded from trading.

## Corrected monthly results (stress cost)

| Horizon | Month | Trades | Net5 |
|---|---|---:|---:|
| 1h | 2022-02 | 0 | 0.000 |
| 1h | 2022-03 | 0 | 0.000 |
| 1h | 2022-04 | 0 | 0.000 |
| 1h | 2022-05 | 0 | 0.000 |
| 1h | 2022-06 | 0 | 0.000 |
| 1h | 2022-07 | 0 | 0.000 |
| 1h | 2022-08 | 0 | 0.000 |
| 1h | 2022-09 | 0 | 0.000 |
| 1h | 2022-10 | 0 | 0.000 |
| 1h | 2022-11 | 10 | -73.591 |
| 1h | 2022-12 | 0 | 0.000 |
| 1h | 2023-01 | 0 | 0.000 |
| 1h | 2023-02 | 0 | 0.000 |
| 1h | 2023-03 | 0 | 0.000 |
| 1h | 2023-04 | 1 | 251.632 |
| 1h | 2023-05 | 0 | 0.000 |
| 1h | 2023-06 | 0 | 0.000 |
| 1h | 2023-07 | 0 | 0.000 |
| 1h | 2023-08 | 33 | -793.707 |
| 1h | 2023-09 | 0 | 0.000 |
| 1h | 2023-10 | 1 | 69.254 |
| 1h | 2023-11 | 0 | 0.000 |
| 4h | 2022-02 | 0 | 0.000 |
| 4h | 2022-03 | 0 | 0.000 |
| 4h | 2022-04 | 1 | -170.177 |
| 4h | 2022-05 | 17 | 905.842 |
| 4h | 2022-06 | 26 | -367.298 |
| 4h | 2022-07 | 4 | 312.334 |
| 4h | 2022-08 | 8 | -39.851 |
| 4h | 2022-09 | 7 | -313.049 |
| 4h | 2022-10 | 0 | 0.000 |
| 4h | 2022-11 | 0 | 0.000 |
| 4h | 2022-12 | 0 | 0.000 |
| 4h | 2023-01 | 0 | 0.000 |
| 4h | 2023-02 | 0 | 0.000 |
| 4h | 2023-03 | 1 | 0.138 |
| 4h | 2023-04 | 0 | 0.000 |
| 4h | 2023-05 | 2 | -43.179 |
| 4h | 2023-06 | 4 | 18.415 |
| 4h | 2023-07 | 0 | 0.000 |
| 4h | 2023-08 | 11 | 491.379 |
| 4h | 2023-09 | 0 | 0.000 |
| 4h | 2023-10 | 1 | 442.213 |
| 4h | 2023-11 | 0 | 0.000 |

## Action-change attribution

| Horizon | Cohort | Opportunities | Original net5 | Corrected net5 |
|---|---|---:|---:|---:|
| 1h | retained | 45 | -546.411 | -546.411 |
| 1h | removed | 599 | -11936.196 | 0.000 |
| 1h | added | 0 | 0.000 | 0.000 |
| 1h | switched | 0 | 0.000 | 0.000 |
| 1h | both_hold | 14304 | 0.000 | 0.000 |
| 4h | retained | 82 | 1236.767 | 1236.767 |
| 4h | removed | 643 | -11765.081 | 0.000 |
| 4h | added | 0 | 0.000 | 0.000 |
| 4h | switched | 0 | 0.000 | 0.000 |
| 4h | both_hold | 3011 | 0.000 | 0.000 |

Attribution counts cover every scoring opportunity, including both-HOLD.
Corrected-original net equals minus removed-original plus added-corrected
plus switched-corrected minus switched-original. The saved ledger contains
the selected union; both-HOLD zero rows are counted in results.json.

## Largest corrected winners (stress cost)

| Horizon | Entry month | Fold | Side | Net5 |
|---|---|---:|---|---:|
| 1h | 2023-04 | 3 | LONG | 251.632 |
| 1h | 2022-11 | 2 | LONG | 209.309 |
| 1h | 2022-11 | 2 | LONG | 181.252 |
| 1h | 2022-11 | 2 | LONG | 96.776 |
| 1h | 2023-10 | 3 | LONG | 69.254 |
| 4h | 2022-06 | 1 | LONG | 677.288 |
| 4h | 2022-06 | 1 | SHORT | 597.776 |
| 4h | 2022-05 | 1 | SHORT | 512.514 |
| 4h | 2022-05 | 1 | LONG | 507.774 |
| 4h | 2023-08 | 3 | SHORT | 452.408 |

Full LONG/SHORT splits, fold leave-outs, costs, monthly medians, drawdowns,
losing streaks and winner sensitivity for both arms/costs are preserved in
registered_audit/results.json. Drawdown is closed-trade cumulative bps,
not account mark-to-market risk. Ledger entries retain both potential sides.

## Verification

Three focused synthetic tests and full333-test suite passed before running.
Exact replay checks3 artifact hashes plus source/parent pins; zero fits.
Original and corrected fold/pooled metrics reconcile with immutable v4.65.
This separate report checked564 literal ledger/month/control/drawdown identities.
Independent review status and limits are in review.md; do not infer it from
test success. No raw market pages, protected datasets, collector operations,
production edits or orders. Neither failed parent gate is changed.

Replay:
```powershell
python experiments/calibration_robustness.py verify
```

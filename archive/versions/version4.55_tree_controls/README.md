# v4.55: matched Tree60 controls completed

Completed the authorized next diagnostic for frozen Tree60 1h/4h decisions.
For each horizon and fold, generated 2,000 reference action sequences per
control family, retaining exact LONG/SHORT/HOLD counts within UTC month and
causal trailing-day trend/volatility strata. Same duration, opportunity grid,
delayed execution, historical funding, 5bps taker fee and 1/5bps crossing per leg.
No model fitting, threshold changes, protected data or collection.

## Findings

Both horizons outperform most joint timing/direction reference sequences.
Evidence that their direction assignments add value at the exact selected
times is weaker. Neither passes the frozen stronger-exploratory-lead criterion.

| Horizon | Control family | Observed net, stress costs | Control median | Control 95th percentile | Fraction of controls >= observed |
|---|---|---:|---:|---:|---:|
| 1h | Timing and direction | +1275.49 | -959.24 | +524.08 | 0.75% |
| 1h | Direction at fixed times | +1275.49 | -172.91 | +1404.20 | 6.40% |
| 4h | Timing and direction | +1566.40 | -1611.29 | +386.76 | 0.55% |
| 4h | Direction at fixed times | +1566.40 | -406.91 | +1826.90 | 7.35% |

Net units are sums of fixed-notional trade bps, not account returns. Stress
means 5bps crossing plus 5bps taker fee per leg and signed funding. These
fractions are conditional descriptive ranks, not calibrated p-values and not
probabilities of future profitability. Lower-cost reference ranks match these
values; full lower-cost and fold results are in registered_run/report.md.

Both horizons beat the pooled reference median for both families/costs, but
neither exceeds the direction-only 95th percentile. At 1h, fold1 has eight
trades with no within-stratum direction mobility: that part cannot test the
direction question. Of fold2's 40 trades, 32 can change direction. At 4h,
23/41 fold2 trades and 15/22 fold3 trades can change direction. Both active
4h folds beat both control medians, but this does not resolve the pooled
direction-only criterion. Zero-trade folds remain explicitly reported.

Removing the five largest positive trades leaves observed stress net negative:
-669.59bps (1h) and -1235.24bps (4h). These still exceed the corresponding joint
timing/direction reference 95th percentiles (-877.88 and -1557.55), but not the
direction-only percentiles (-558.61 and -964.25). Relative improvement over
losing controls is not absolute profitability. No concentration rule is tuned.

## Interpretation and next decision

Retain Tree60 1h/4h as unconfirmed observations; do not promote, deploy, or start
a new large PPO run from this result. The joint control changes timing AND
direction, so it does not isolate timing alone. The direction-only comparison
is conditional on selected times and has limited mobility. Month/regime counts
match, but serial clustering and all other exposures do not. The models and
this diagnostic were selected after repeatedly researching TRAIN.

This test does not establish why the original PPO lost, nor demonstrate that
a profitable model cannot be built. It narrows the evidence: selected entries
with assigned directions beat these matched generic controls, while reliable
directional edge and transfer to unseen periods remain unconfirmed.

The next useful deliverable is a separately frozen confirmation protocol for
these unchanged candidates: identify truly unexamined chronological data,
define cost/execution fidelity, trade-count and uncertainty requirements,
preserve both horizons and a one-time reporting rule, and set stop criteria
before any outcomes are opened. First assess whether such data are actually
available; do not relabel previously researched TRAIN as new validation. This
would be a new confirmation design, not a retroactive pass of the failed
parent screens. No protected data were opened in this diagnostic.

## Verification

- Eight focused tests passed; full suite: 291 passed in 34.586 seconds.
- Pre-run independent review caught and corrected a new diagnostic JSON-helper
  argument ordering bug. A regression reproduces the failure and verifies
  complete JSON, byte-identical read-only replay, and tampering rejection.
- All opportunity payoff components reconstruct exactly against frozen ledgers;
  360 additional independent scalar component checks pass.
- Every draw preserves exact stratum direction/HOLD counts; direction-only
  keeps entry times fixed. Both costs share the same actions.
- Global top-five removal is pooled across folds, not five removed per fold.
- All 16 registered artifact hashes pass; saved actions/distributions/results
  and report replay exactly. Zero new fits.
- Third-party joblib/NumPy deprecation warnings occurred in the full suite;
  no test failures. No pinned parent file was edited.

Sources: protocol.md, experiments/tree_controls.py, tests/test_tree_controls.py.
Registered artifacts include all 12 draw-action files, distributions.npz,
results.json, report.md, manifest.json and completion.json. Draws are references,
not independent training runs or independent observations of new market data.

No training command is needed. Optional read-only reproduction:

```powershell
python experiments/tree_controls.py verify
```

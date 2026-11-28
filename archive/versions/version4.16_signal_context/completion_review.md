# Completed review: causal history and ATR/price context

## Decision

The approved fixed comparison is complete. Additional context improves the
nonlinear tree's net return relative to current60 in every chronological fold,
but every tested real-feature recipe still loses in every fold. None passes
the predeclared screen. No production feature/model change or additional PPO
training is warranted solely from these results.

This is evidence of a feature/context effect under the fixed tree recipe, not
proof of the unique cause of PPO losses or a statistically established trading
edge. The baseline was weak: beating it is different from beating flat cash.

## Results

All values are net portfolio returns with the original execution rules and costs.
Each fold starts at $10,000. Models are fitted only to earlier native-exit labels.

| Inputs | Estimator | Fold 1 | Fold 2 | Fold 3 | Trades total |
|---|---|---:|---:|---:|---:|
| Original current60 | Ridge | -10.7233% | -9.1953% | -7.2085% | 740 |
| Current60 + ATR/price | Ridge | -2.7922% | -15.1829% | -6.5239% | 746 |
| Current60 + history | Ridge | -11.8420% | -10.1823% | -13.6059% | 763 |
| Current60 + history + ATR/price | Ridge | -3.9580% | -12.8986% | -12.4886% | 760 |
| Original current60 | Tree | -13.4785% | -13.6632% | -12.3165% | 685 |
| Current60 + ATR/price | Tree | -9.7098% | -13.1387% | -10.1074% | 661 |
| Current60 + history | Tree | -11.4356% | -9.0237% | -8.7657% | 703 |
| Current60 + history + ATR/price | Tree | -8.3629% | -13.1077% | -4.3303% | 696 |

History = complete market snapshots at t-1, t-4, t-16 and t-48. These are
15-minute, 1-hour, 4-hour and 12-hour lags on the existing contiguous grid.
The added ATR/price is current observable raw ATR divided by raw close.
Dimensions: 61 / 300 / 301. No future funding or future price is a model input.

The combined tree improves on the original tree by 5.1156 / 0.5555 / 7.9862
percentage points. Its maximum drawdowns are 10.3059 / 14.4601 / 8.9092%,
versus baseline 13.5002 / 17.1044 / 12.7332%. Its paired-target-shuffled control
returns -17.3057 / -17.2385 / -14.5380%. These comparisons favor the real
context recipe descriptively, while both real and shuffled strategies remain
below the unchanged 0% flat-cash control.

Do not call combined301 universally best: history300 tree is better in fold 2,
and risk61 Ridge has a slightly better stitched compound across the folds but
worsens Ridge's fold 2 substantially. No Ridge addition improves all three
folds; adding history alone worsens Ridge in all three. More features are not
automatically better, and this experiment cannot isolate dimensionality from
estimator regularization/capacity as the reason for those differences.

For the combined tree, PnL after execution-price effects but before fees/funding
is still negative in each fold: -$382.30 / -$933.54 / -$109.72. Fees are $455.49 /
$371.38 / $312.72, and net funding is -$1.51 / $5.85 / $10.59. Funding alone
does not explain the negative returns. Spread/slippage are already in executed
prices; these figures do not establish what a cost-free strategy would earn.

## Verification and completed work

- New isolated runner: experiments/signal_context_comparison.py.
- Protocol: docs/superpowers/plans/2026-09-30-signal-context.md, frozen before fit.
- Four new tests cover exact lag layout/risk ratio, future-data independence,
  invalid history/denominator rejection, and improvement versus profitability.
- All 104 regression tests pass. Independent review found no blocking issues.
- All 2,828 prior anchors retained; current60 columns match saved v4.15 inputs
  bitwise. Native labels, exact three folds, strict both-exit purging, fixed
  Ridge/HGB recipes, zero threshold and shuffle permutations are unchanged.
- 36 fits and portfolio replays completed without recovery in 116.5 seconds.
  This is below the five-hour cooling threshold; no cooling break was needed.
- All 36 saved estimators reload and reproduce 717,648 saved prediction rows
  exactly, with identical actions. Stored equity curves, drawdown, trade counts,
  entry/cooldown gates, fees/funding/slippage sums and screen/deltas reconcile.
- Verification reconciles saved execution evidence; it does not independently
  re-execute all 36 environment trajectories a second time.
- Maximum ledger residual is $0.0015316 on a $10,000 account (sub-cent floating
  point accumulation), far below the measured losses.
- Original v4.15 artifacts and source/data/runtime fingerprints remain unchanged.
  No production source or PPO artifacts were modified. Validation/test untouched.

The per-fold files preserve each trained estimator, predictions, intended
actions, equity curve and full trade ledger, including shuffled controls.
Detailed costs and candidate-label scores are in results.json; verification.json
records the completed integrity checks.

## Next evidence-supported step

Retain this context experiment as a diagnostic result; do not automatically
inject all 301 inputs into PPO or start another unchanged 2M batch. The remaining
question is how much of the missing economic edge comes from execution costs
versus the fixed entry/exit payoff structure. A bounded cost/exit viability audit
is more informative next than another broad feature or entropy sweep.

That audit should keep real-cost results primary, distinguish conditional
accounting decompositions from a genuine counterfactual environment replay,
and validate cost assumptions against relevant market evidence before treating
lower-cost scenarios as attainable. Reducing configured costs just to show a
positive number would not demonstrate a profitable model. No such next audit
or PPO run was started in this task.

This remains exploratory TRAIN research: multiple previously inspected folds,
six recipes, one shuffle per recipe/fold, overlapping labels, and a compact
history representation. These results neither prove profitability nor rule out
every possible predictive signal or remaining implementation issue.

To recheck completed evidence without refitting:

```powershell
python experiments/signal_context_comparison.py verify
```

# Completed review: current-data signal walk-forward

## Decision

Neither fixed supervised recipe passes the screen frozen before execution.
Do not promote either to a trading agent or launch another unchanged 2M PPO
batch on the strength of this result. There is no newly demonstrated production
reward/accounting bug explaining the losses in this study.

The negative returns are not confined to PPO: Ridge and a small nonlinear tree
also lose under the current 60 features and native entry/exit/cost recipe in all
three chronological out-of-fit TRAIN folds. This weakens a PPO-only explanation.
It does not prove PPO has no remaining issues, because these predictors do not
replicate its recurrent history or account-state inputs.

Both real-feature recipes beat their paired-target-shuffled counterpart in all
three folds, while failing to beat flat cash. This is consistent with some useful
structure that is insufficient for these trading decisions and modeled costs.
One permutation per fold is not enough to establish statistical significance.
Do not interpret this as proof that the features have no information.

## Main portfolio evidence

Each fold resets to $10,000; actual position limits, native stops/trailing,
cooldown, fees, spread, slippage and historical funding are applied. Fold-end
market settlement is available, but neither main arm needed one in these runs.

| Arm | Fold 1 return | Fold 2 return | Fold 3 return | Trades by fold |
|---|---:|---:|---:|---|
| Ridge | -10.7233% | -9.1953% | -7.2085% | 285 / 238 / 217 |
| Ridge shuffled | -14.6032% | -14.7518% | -9.3369% | See results.json |
| Tree | -13.4785% | -13.6632% | -12.3165% | 271 / 218 / 196 |
| Tree shuffled | -16.4837% | -20.0637% | -15.4954% | See results.json |
| Flat cash | 0% | 0% | 0% | 0 / 0 / 0 |

Ridge drawdown: 12.7738%, 11.1560%, 8.6081%. Tree drawdown: 13.5002%,
17.1044%, 12.7332%. Always-long and always-short native-exit controls also
lose in all folds. Their full results and all cost breakdowns are saved.

Across three separately capitalized folds, Ridge paid $1,218.37 in fees and
$18.44 in net funding, with $2,126.31 reported slippage. Tree paid $1,107.76
in fees and $29.29 in funding, with $1,955.24 reported slippage. PnL after
execution-price effects but before fees/funding is already negative: Ridge
-$1,475.89 and tree -$2,808.76. Funding alone cannot account for these losses.
Slippage is already embedded in executed prices; do not subtract it twice.
These totals are accounting descriptions, not a cost-free counterfactual replay
or evidence that the configured slippage matches live exchange fills.

The tree has lower isolated-label MSE in all folds but worse portfolio returns
than Ridge. Lower prediction MSE alone is therefore not an adequate selection
criterion here. All selected isolated-label mean payoffs are also negative.

## Design and integrity

- 2,828 candidate anchors, 5,656 native directional outcomes, stride 47.
- Longest native holding duration: 252 bars. 88 outcomes extend beyond 96 bars;
  the old 96-bar forced-close cap was not reused.
- Three expanding fits use 1,555 / 1,978 / 2,403 candidate pairs. Both directional
  exits must precede the fold start; the middle fold purges one boundary pair.
- Folds: 2022-02-26 19:15 to 2022-09-22 09:15; then to 2023-04-17 23:15;
  then to 2023-11-11 18:15 (dataset timestamps).
- Fixed Ridge alpha 10; fixed HGB 100 iterations, 7 leaves, minimum leaf 64,
  L2 10, learning rate .05, no early stopping. Positive predicted net payoff
  chooses direction, otherwise HOLD; no parameter or threshold sweep.
- 100 regression tests pass, including actual-environment funding, future-bar
  independence, boundary settlement, >96-bar labels, and serialized trade logs.
- Independent review found no blocking design issue. A fixture assertion was
  adjusted to account for the environment's float32 arithmetic, then tests passed.
- 73 experiment artifacts pass fingerprint verification. All 12 fitted model
  snapshots reload and reproduce all 239,216 saved prediction rows exactly.
- Ten native label pairs, including fold boundaries and the longest trade,
  regenerate exactly. Stored curves, cost sums, trade gates and screen reconcile.
- Maximum trade-ledger discrepancy is $0.0016804 on a $10,000 account; maximum
  JSON cost-resummation difference is $0.0000153. These float32/float64 rounding
  residuals are immaterial to the reported negative percentage returns.
- Prior v4.14 source/data/runtime pins remain valid. No production file,
  trained PPO artifact, or validation/test performance was changed/used.
- Successful run took 67.9 seconds, below the five-hour cooling threshold.

## Recovered execution issue

The first attempt stopped when saving a NumPy float32 trade price to JSON,
after the flat control and before any fitted model arm. Its complete directory,
runner and tests are preserved in version4.15_signal_walkforward_attempt1.
Added a real-ledger serialization regression, converted NumPy scalar values to
native JSON numbers, and restarted with the same scientific protocol. The new
native-label arrays are bitwise identical to the first attempt. This was a bug
in the new diagnostic writer, not evidence of a historical PPO training bug.

## Next research decision

The next bounded signal question should close the remaining input-context gap:
evaluate fixed causal past-feature snapshots and observable ATR/price risk
context on this same Futures/funding recipe, retaining these folds, costs,
controls and portfolio scoring. Previous history/nonlinear experiments used
older data/labels, so they do not answer this exact current-data question.
Keep this result as the frozen current60 baseline. Do not tune thresholds from
these outcomes or reduce costs merely to obtain a positive backtest.

Execution-cost calibration against actual market evidence is a separate open
question. A model selected on optimistic costs would not resolve it. If bounded
context tests still fail, reconsider the entry/exit horizon/strategy before
spending on further PPO hyperparameter or long training sweeps.

No subsequent training run was started. Held-out test remains untouched. This
study is exploratory: TRAIN history has been inspected in prior research and
overlapping labels are not independent samples. Profitability is unproven.

Recheck the completed evidence without retraining:

```powershell
python experiments/verify_signal_walkforward.py
```

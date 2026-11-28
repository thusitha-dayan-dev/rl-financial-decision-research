# Continuation attribution: forecast mismatch exceeds rebate approximation

Attribution run 2026-10-06; report finalized 2026-10-07 (Asia/Colombo).
No new model, fit or changed action.
The fixed continuation-cost approximation is very small compared with
forecast-realization errors on the selected continuation intervals. This
narrows the v4.71 failure explanation to unreliable realized outcomes for
the chosen forecasts/exposures, rather than a large rebate arithmetic error.
It does not establish conditional forecast bias, a neural capacity defect,
a universally unlearnable market or the cause of the original PPO loss.

## Frozen comparison

Both horizons, all three TRAIN folds and original/calibrated predictions
are included. No selected favorable period, new bins, thresholds or
protected outcomes. Existing failed gates remain failed. Research only.
Forecast error attribution uses taker5 + crossing5 bps per leg; low-cost
results are used only to reconcile existing policy-delta components.

Continuation score predicts the advantage of continuing versus flattening
now, with a terminal exit after ONE further interval. Actual policy may
continue again; this is not its long-term value or an alternative policy.
Units below are bps per selected interval, not account return percentages.
Intervals within a position are dependent and are not independent trades.

| Horizon | Forecast | Continuations | Predicted incremental mean | Realized incremental mean | Roundtrip forecast MAE | Rebate approximation MAE |
|---|---|---:|---:|---:|---:|---:|
| 1h | Original | 1233 | 26.806 | -0.289 | 64.901 | 0.06399 |
| 1h | Calibrated | 186 | 10.817 | 5.324 | 43.138 | 0.03791 |
| 4h | Original | 1254 | 28.934 | 2.045 | 91.789 | 0.08047 |
| 4h | Calibrated | 471 | 9.325 | -5.576 | 86.033 | 0.07224 |

Mean absolute errors are descriptive. They are not causal shares of loss,
and per-interval noise can dominate even for a useful conditional forecast.
Observed mean overprediction on selected intervals and failed gates matter alongside
these errors; MAE alone cannot decide whether a strategy has an edge.

## Fold-level continuation means

| Horizon | Forecast | Fold | n | Predicted | Realized |
|---|---|---:|---:|---:|---:|
| 1h | Original | 1 | 715 | 34.599 | -5.373 |
| 1h | Calibrated | 1 | 0 | N/A | N/A |
| 1h | Original | 2 | 225 | 16.007 | 12.484 |
| 1h | Calibrated | 2 | 26 | 12.198 | 31.320 |
| 1h | Original | 3 | 293 | 16.081 | 2.307 |
| 1h | Calibrated | 3 | 160 | 10.593 | 1.100 |
| 4h | Original | 1 | 753 | 35.370 | -1.049 |
| 4h | Calibrated | 1 | 116 | 20.203 | 0.360 |
| 4h | Original | 2 | 267 | 19.786 | 5.152 |
| 4h | Calibrated | 2 | 232 | 5.006 | -17.339 |
| 4h | Original | 3 | 234 | 18.663 | 8.455 |
| 4h | Calibrated | 3 | 123 | 7.212 | 11.013 |

## Which exposures changed

For these saved forecasts, every changed action is a continuation through
a parent HOLD. There are no removed or flipped parent exposures. This is
an observed property of these arrays, not a universal property of the rule.
Delta units are summed constant-notional bps. Boundary credits can move
between adjacent intervals; partitions are bookkeeping, not isolated causal
effects. Unchanged-action intervals can receive different boundary credits.

| Horizon | Forecast | Added intervals | Added-interval net delta | Unchanged-interval net delta | Total delta |
|---|---|---:|---:|---:|---:|
| 1h | Original | 701 | -1,279.910 | 1,230.715 | -49.195 |
| 1h | Calibrated | 149 | 961.760 | 119.327 | 1,081.087 |
| 4h | Original | 697 | -1,002.705 | 1,991.601 | 988.896 |
| 4h | Calibrated | 412 | -4,179.416 | 216.871 | -3,962.545 |

The calibrated4h added exposures account for -4,179.416 attributed net bps,
partly offset by +216.871 boundary-cost credits on unchanged intervals.
Together they reproduce v4.71 deterioration of -3,962.545 bps. Calibrated1h
added exposures are positive here, but v4.71 had only eight total episodes
and no first-fold activity. Do not turn that sparse pooled sign into a pass.

## Previously identified long short-position episode

Calibrated4h fold2 has 232 continuations after its initial short entry.
Their mean forecast incremental score is +5.00586 bps, versus realized
-17.33857 bps. Mean signed mismatch22.34443 decomposes into roundtrip
forecast error22.28752 plus continuation-rebate approximation0.05691 bps.
The proxy for gross-minus-funding has mean error22.26997; roundtrip cost
proxy error contributes another0.01755. These are nested identities, not
four independent errors that should be added together.

The prior entry and subsequent quantities are frozen. Costs are recomputed
retrospectively using realized prices; none enter action selection. This
supports ruling out a large rebate-approximation error as the arithmetic
explanation for this episode. It does not show that a hindsight exit could
have been selected prospectively, nor isolate noise versus structural bias.

## All-opportunity versus selected evidence

Calibrated4h all-opportunity roundtrip mean biases are about -1.165 bps
(long) and +1.167 bps (short), while its chosen continuations have mean
incremental bias +14.900 bps. Global average calibration therefore does
not by itself validate the particular policy-selected states. These
different conditioning sets do not establish a formal selection-bias model.
All-side metrics, selected entries/reversals, empty groups and all folds
are retained in results.json rather than omitted from the diagnosis.

## Neural-network capacity evidence

This diagnostic uses saved tree forecasts, not PPO neural-network outputs.
Its errors cannot prove that adding neural layers helps or cannot help.
The current PPO constructor specifies custom GRN/Time2Vec features128,
actor/critic MLP128->128, separate actor/critic LSTMs128 with one layer.
Saved/resumed checkpoints can retain their own serialized architectures.

The following are reviewed prior reports, not training replayed this turn:

- v4.37: the custom actor learned synthetic direct-label cues (97.41% and
  88.59% accuracy), but its registered confidence screen failed. This rules
  against a hard inability to represent that simple task, not market underfit.
- v4.38: scoped GAE/update checks passed and actor parameters/probabilities
  changed; useful learning responses remained weak under the synthetic setup.
- v4.39: blocking shared critic gradients produced only tiny local changes.
- v4.40: resetting shared Adam history did not improve that one-step probe.
- v4.68: economic reward-to-actual-update checks passed on synthetic candle
  fixtures. This is not exhaustive optimizer or multi-hour learning coverage.

No matched market train/development capacity comparison here establishes
underfitting. Parameter updates, larger displacement or training reward
alone cannot settle capacity or generalization. Evidence remains insufficient
to recommend simply deepening the production network as a fix.

## Decision

Keep the current production architecture and close this attribution budget.
Do not tune the rebate, holding cap or threshold on the losing episode, and
do not start another 2M PPO run. The exact continuation recipe stays failed.
A further useful training study would need an explicit train/development
learning comparison on an economically aligned forecast target, separating
ability to fit from ability to generalize. That is a new bounded design,
not an automatic layer increase or a claim that another fit will succeed.
No such training is launched by this attribution. The unchanged protected
data eligibility problem must be resolved before any independent profit
confirmation, regardless of which model eventually looks promising.

## Verification and reproduction

Seven focused tests pass; full suite 368 tests pass in 98.706s.
The first test run failed because the module did not yet exist. Final
tests include both-side direct cash orders at falling/flat/rising prices,
funding, resets/flips, decomposition/partition identities, empty/invalid
inputs, IO tamper refusal and a real synthetic full 12/24-cell pipeline.
Exact replay verifies 3 output artifacts and 58 source/input/report pins.
12 cell summaries,4 concatenated pools,24 both-cost delta partitions and
8 pooled deltas reconcile to the frozen parent. Existing joblib/NumPy
deprecation warnings remain logged; they are not test failures.
Independent pre/post review scope and status are in review.md.
No new fits, raw/protected market rows or production changes. Full suite
has its own existing fixtures, separately from this no-row attribution.

Verification only; no training command is required:
`python experiments/continuation_attribution.py verify`

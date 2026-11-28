# v4.96 — Neural transfer readout and decision

2026-10-13. The completed matched study is NO_GO for carrying either exact supervised neural recipe forward on forecast strength. The new evidence resolves the neural fit-versus-transfer question left open in v4.92. The networks can learn the specified generated cue and improve apparent fit on market TRAIN samples; their forecasts do not beat the fit-mean reference later under the registered criteria.

This is not a finding that every feature set or RL method is unprofitable. It does not isolate a reward bug, prove overfitting as the sole causal mechanism, or turn supervised MSE skill into trading PnL. The PPO sampled-risk gate remains failed separately.

## Completed run

All 40 cells finished: four generated controls, 24 market neural cells and 12 scalar history-tree fits. Every neural endpoint is 2,048 updates. Both generated signal skills exceeded 99%; null controls passed their fixed gates. Completion was at 02:15:46 Asia/Colombo. Cumulative budget was 4,392.78 seconds, including conservative downtime charging, below six hours; the five-hour cooling boundary was never reached. No training process remains.

Fresh status-turn integrity checks matched 226 completion artifacts, five prepared arrays/metadata artifacts and 130 source pins; 300 saved metric comparisons recomputed. The separate [independent review](independent_review.md) is complete: 304 metric comparisons (300 market plus four generated controls), 70 direct-array decomposition identities and all actual checkpoint endpoints were checked. Model/scaler inference replay is inherited from the hash-bound successful runtime receipt, not freshly repeated. No blocking finding remains within that scope.

## All seeds, all periods

Forecast skill is 1 - model squared error / fixed fit-mean squared error. Values below are percentage units of skill, not account returns or accuracy. Outer periods are chronological subdivisions of consumed TRAIN, not independent confirmation.

| Model | Apparent train | Calibration | Outer pooled | Outer fold 1 | Outer fold 2 | Outer fold 3 |
|---|---:|---:|---:|---:|---:|---:|
| tree | 10.687% | -0.641% | -0.193% | -0.200% | -0.749% | 0.796% |
| simple_42 | 15.384% | -9.328% | -13.665% | -18.293% | -6.022% | -11.121% |
| simple_43 | 13.681% | -10.941% | -20.825% | -29.809% | -9.026% | -10.614% |
| simple_44 | 13.914% | -9.755% | -14.658% | -19.728% | -9.509% | -6.275% |
| custom_42 | 7.503% | -1.564% | -3.279% | -4.493% | -1.597% | -2.055% |
| custom_43 | 8.184% | -3.527% | -13.479% | -21.615% | -4.748% | -0.844% |
| custom_44 | 7.705% | -4.613% | -6.005% | -9.763% | -1.182% | -1.540% |
| tree_null | -0.464% | -0.565% | -0.935% | -0.724% | -0.930% | -1.664% |
| simple_null | -4.259% | -7.077% | -10.325% | -11.909% | -7.212% | -10.319% |
| custom_null | -2.142% | -3.222% | -5.683% | -8.271% | -2.977% | -1.539% |

All 18 real-neural fold/seed comparisons, and all 36 corresponding LONG/SHORT results, have negative outer skill. This is not just one bad period or one output side. Custom meets the predefined relative-superiority rule, yet every custom seed also fails transfer. The history tree is much closer to the reference; only its third fold is positive, insufficient for a stable lead.

## New descriptive error accounting

The no-fit `decompose.py` reads only the frozen result summary after checking its completion SHA. It checks 60 fold/side identities and 10 weighted pooled identities. It does not fit, rescale predictions, change actions or choose a model.

For each side within each fold:

`model MSE - reference MSE = prediction variance - 2*cov(prediction, target) + model bias^2 - reference bias^2`

Terms are calculated within each fold/side before weighting by observation count, so a pooled change in fold means cannot masquerade as covariance. All units below are bps squared; positive sums mean more forecast error than the reference.

| Model | Prediction variance | -2 covariance | Model bias squared | -Reference bias squared | Excess MSE |
|---|---:|---:|---:|---:|---:|
| custom_42 | 188.227 | -84.980 | 10.777 | -3.333 | 110.691 |
| custom_43 | 462.783 | -50.435 | 45.966 | -3.333 | 454.982 |
| custom_44 | 271.700 | -84.431 | 18.759 | -3.333 | 202.695 |
| simple_42 | 474.805 | -73.538 | 63.312 | -3.333 | 461.247 |
| simple_43 | 519.196 | -82.522 | 269.576 | -3.333 | 702.916 |
| simple_44 | 584.661 | -121.832 | 35.273 | -3.333 | 494.769 |
| tree | 57.882 | -52.679 | 4.648 | -3.333 | 6.518 |

In every pooled real neural arm, forecast variation is a larger positive error term than squared bias, and the prediction/target covariance is too small to offset it. Simple seed43 additionally has substantial bias. This supports a transfer/calibration concern for these predictions; the identity does not tell us whether the root cause is weak information, temporal change, model variance, or their combination. Selecting a shrinkage factor after seeing these rows would be a new tuned candidate, not a repair proven here.

## What earlier work already answered

- v4.73: current-frame direct-net trees showed apparent fit without later skill. The present study adds matched 32-frame history and two neural representations; it does not repeat that exact tree experiment.
- v4.65/v4.66: affine calibration improved some forecast/trade metrics but failed the fixed support/economic gates. The new error identity is not justification to reopen a coefficient search.
- v4.60: one earlier recent-window comparison failed; this does not prove all regime adaptation is impossible.
- v4.68/v4.76: scoped reward/optimizer and discarded clone diagnostics completed. This supervised experiment has no PPO reward/advantage objective; its failure cannot specifically convict that code.
- v4.87/v4.90/v4.91: entry-only actor learning helped synthetic returns, but sampled-risk requirements remained failed; entropy branch closed. These gates are not waived.

## Current decision and next boundary

Close the exact 2,048-update simple/custom supervised recipes. No extra epochs, layers, chosen seed, shrinkage search, entropy study or 2M PPO run follows automatically. A failed forecast rule is not rerun until it passes. No candidate currently qualifies for independent economic confirmation or deployment.

The immediate authorized post-run work is this integrity/review/readout closure. The next implementation needs a materially distinct, falsifiable market/economic hypothesis and a fixed comparison that can change a decision. No such implementation is selected by these results alone. This is an explicit stopping boundary for this recipe, not abandonment of the profitability objective.

A 7-leaf to 2-leaf history-tree contrast was suggested in v4.74 and has not been run. It is a distinct capacity hypothesis, but present results do not identify interactions as the cause: the existing tree is already nearly at mean-reference error. Reducing error merely by predicting a constant or abstaining would not establish an economic opportunity. Therefore it remains optional future design work, not an automatic new job. Before selecting it, define the predicted effect, fixed economic opportunity/support gate, stop rule and why the comparison resolves more than the already-completed calibration work.

## Remaining limitations

The three folds share fit history; LONG and SHORT targets are mechanically coupled. Later TRAIN periods are repeatedly consumed development data. Raw-to-feature timing and execution assumptions are inherited scoped provenance, not newly audited here. No raw, VAL, TEST or September outcome access; no collector restart, live orders or production change. No fresh inference or training is required for this descriptive report.

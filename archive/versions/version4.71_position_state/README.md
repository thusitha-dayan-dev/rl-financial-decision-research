# Position-state comparison: all registered screens fail

Completed fixed, zero-fit comparison using frozen TRAIN forecasts. Charging
netted execution costs and recognizing existing inventory does not produce
a consistently viable candidate under the registered rule. The calibrated
4-hour arm deteriorates materially; the calibrated 1-hour positive total
has only eight episodes and no first-fold activity. No model promoted.

## Pooled results

Units: summed constant-notional bps, not account return percentages.
Both policies use identical opportunity grids; their exposures now differ.
Taker fee is 5bps/leg plus crossing shown below and signed historical funding.

| Horizon | Forecast | Crossing/leg | v4.70 net | State-aware net | Delta | Active intervals | Episodes | Attributed DD |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1h | Original | 1 | -1,717.884 | -2,250.230 | -532.346 | 1345 | 112 | 6,081.687 |
| 1h | Calibrated | 1 | 184.893 | 1,220.621 | 1,035.728 | 194 | 8 | 671.376 |
| 1h | Original | 5 | -3,127.690 | -3,176.884 | -49.195 | 1345 | 112 | 6,559.343 |
| 1h | Calibrated | 5 | 72.193 | 1,153.280 | 1,081.087 | 194 | 8 | 695.863 |
| 4h | Original | 1 | 728.501 | 940.090 | 211.589 | 1422 | 168 | 4,453.672 |
| 4h | Calibrated | 1 | 2,464.163 | -1,573.955 | -4,038.118 | 494 | 23 | 5,334.072 |
| 4h | Original | 5 | -1,433.889 | -444.993 | 988.896 | 1422 | 168 | 4,708.560 |
| 4h | Calibrated | 5 | 2,189.433 | -1,773.112 | -3,962.545 | 494 | 23 | 5,366.137 |

## Stress-cost fold results

| Horizon | Forecast | Fold | Net bps | Episodes | Active intervals | Longest episode (hours) |
|---|---|---:|---:|---:|---:|---:|
| 1h | Original | 1 | -5,177.223 | 60 | 775 | 76.0 |
| 1h | Calibrated | 1 | 0.000 | 0 | 0 | 0.0 |
| 1h | Original | 2 | 1,343.474 | 36 | 261 | 54.0 |
| 1h | Calibrated | 2 | 725.719 | 5 | 31 | 13.0 |
| 1h | Original | 3 | 656.865 | 16 | 309 | 159.0 |
| 1h | Calibrated | 3 | 427.561 | 3 | 163 | 159.0 |
| 4h | Original | 1 | -711.723 | 86 | 839 | 260.0 |
| 4h | Calibrated | 1 | 497.092 | 15 | 131 | 116.0 |
| 4h | Original | 2 | -268.938 | 50 | 317 | 208.0 |
| 4h | Calibrated | 2 | -4,022.410 | 1 | 233 | 932.0 |
| 4h | Original | 3 | 535.669 | 32 | 266 | 188.0 |
| 4h | Calibrated | 3 | 1,752.206 | 7 | 130 | 404.0 |

## What the controlled comparison establishes

All four screens fail. Original 1h loses more at both costs. Original 4h
improves in pooled net but remains negative at stress cost, with two losing
folds. Calibrated 1h is pooled positive but has 0/5/3 episodes across folds.
Calibrated 4h changes from +2,189.433 to -1,773.112 stress net bps. Its
episodes are 15/1/7 and the middle fold loses 4,022.410 bps. These are
dependent episodes in repeatedly reused development data, not confirmation.

Calibrated 4h saves 188.933 bps in pooled fees plus crossing, but its gross
PnL drops 4,168.456 bps. A 16.978 bps funding benefit does not offset this.
Thus its deterioration is primarily changed market exposure under the new
decision rule, not an unexpectedly added fee or a reward-accounting error.

The middle fold enters short once on a +0.350290 bps roundtrip-net forecast.
It then retains that short for 232 more 4h intervals: every continuation
forecast is negative roundtrip-net, but greater than -20 bps. The fixed
cost rebate therefore keeps the position until forced fold settlement.
Total duration is 932 hours, about 38.83 days. Forecasts update at each
decision; this is persistent exposure despite weak renewed forecasts, not
a stale cached forecast or future execution-price leak. Exact values and
literal threshold checks are saved in episode_attribution.json.

Negative roundtrip-net forecasts do not by themselves imply negative
continuation utility: avoiding immediate exit/re-entry costs can make
continuation sensible under a correct forecast. The observed adverse
outcome shows this fixed proxy did not provide robust decisions here.
It does not prove that every state-aware policy or every exit model fails.

## Decision and next work boundary

Close this exact heuristic. Do not add a holding cap, change the 20bps
rebate, select only the profitable horizon or run another PPO batch to
rescue these results. Existing v4.65/v4.70 failed gates remain failed.
No protected outcomes or new live collection were used.

The next defensible research question concerns forecast usefulness for
continued exposure and a separately specified continuation-risk objective.
Before any new fitting, audit the saved per-side forecasts against the
incremental gross-minus-funding outcomes, including this policy's added
exposures. That attribution can distinguish forecast bias from the fixed
planning approximation; it is not permission for another threshold sweep.
Any new policy then needs a finite predeclared budget, baseline comparisons
and an eligible independent confirmation plan before a profitability claim.
No additional experiment or implementation beyond this comparison has been
launched. The original RL model's entire loss is not explained by this result.

## Implementation and limits

experiments/position_state.py uses only indices, predictions and the prior
new-policy action to choose a direction. State resets after gaps and at
fold starts. At stress costs, the same-side relative-to-flat score receives
20bps; other-side score is unchanged. Exact ties flatten. This is a fixed
one-interval planning approximation at unit notional and zero price drift.
Actual evaluated costs retain price drift, resizing and crossed-price fee
effects through the already verified v4.70 signed-order model. Both crossing
costs reuse identical actions selected before any payoff arrays are loaded.

Boundary cost credits are attributed to the following interval. Attributed
interval fees can be negative, but actual order/aggregate fees cannot.
Drawdown is computed on this attributed interval curve, not account MTM or
intratrade maximum loss. Fractional sizing, atomic netting and price crossing
remain idealized. Production reward, environment and models are unchanged.

## Verification

Nine focused tests pass; full suite: 361 tests, 103.568 seconds, OK.
Existing joblib/NumPy deprecation warnings remain in the full-suite log.
Initial test-first run failed because the new module did not yet exist.
Tests cover literal transitions, symmetry, -20 boundary/ties, reset and
prefix causality, resizing/funding, episode counts, all screen cells,
synthetic full replay, tamper rejection and overwrite refusal.
All 24 fold/arm/cost cases reconcile v4.70 baselines and signed orders.
Exact results/array replay passes: 3 output hashes and 44 source/input pins.
Zero fits and zero raw market/protected rows. Independent review status
and its exact coverage are recorded separately in review.md.

No training command is needed. Reproduce the integrity check with:
`python experiments/position_state.py verify`

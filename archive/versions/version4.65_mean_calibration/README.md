# v4.65: chronological mean calibration comparison

One fixed affine calibration recipe,12 scalar calibrators and zero new
tree/PPO fits. Correctors use earlier calibration data from the same frozen
model; all six correction records were saved before loading later outer
arrays. This repeats previously explored TRAIN outer periods and is an
exploratory comparison, not an untouched confirmation set.

| Horizon/fold | LONG slope | SHORT slope | LONG intercept | SHORT intercept |
|---|---:|---:|---:|---:|
| 1h/1 | 0.078683 | 0.078683 | -18.929 | -17.923 |
| 1h/2 | 0.392594 | 0.392598 | -13.904 | -10.388 |
| 1h/3 | 0.393336 | 0.393329 | -11.902 | -12.365 |
| 4h/1 | 0.200961 | 0.200961 | -18.487 | -13.470 |
| 4h/2 | 0.080779 | 0.080784 | -23.759 | -12.999 |
| 4h/3 | 0.315623 | 0.315607 | -11.614 | -15.765 |

Intercepts/forecasts are net-return bps. Slopes are constrained[0,1];
slope0 reduces to the calibration constant. This correction is not a
probability/confidence interval and need not improve future forecasts.

| Horizon | Arm | Trades (LONG/SHORT) | Net1 | Net5 | Drawdown5 | Net5 without top5 winners |
|---|---|---:|---:|---:|---:|---:|
| 1h | original60 | 644 (496/148) | -7330.834 | -12482.607 | 12666.428 | -14851.493 |
| 1h | corrected60 | 45 (45/0) | -186.270 | -546.411 | 921.750 | -1354.634 |
| 1h | train_constant | 0 (0/0) | 0.000 | 0.000 | 0.000 | 0.000 |
| 1h | calibration_constant | 0 (0/0) | 0.000 | 0.000 | 0.000 | 0.000 |
| 1h | hold | 0 (0/0) | 0.000 | 0.000 | 0.000 | 0.000 |
| 4h | original60 | 725 (484/241) | -4728.155 | -10528.315 | 11929.917 | -13683.790 |
| 4h | corrected60 | 82 (30/52) | 1892.563 | 1236.767 | 1153.178 | -1510.993 |
| 4h | train_constant | 0 (0/0) | 0.000 | 0.000 | 0.000 | 0.000 |
| 4h | calibration_constant | 0 (0/0) | 0.000 | 0.000 | 0.000 | 0.000 |
| 4h | hold | 0 (0/0) | 0.000 | 0.000 | 0.000 | 0.000 |

Net values are summed fixed-notional bps, not account return percentages.
Drawdown uses closed-trade cumulative bps, not MTM account risk. Each
horizon is separate. Both cost scenarios use the same actions,5bps taker
per leg plus1/5bps crossing per leg and historical funding.

| Horizon/fold | Corrected trades | Corrected net1 | Corrected net5 |
|---|---:|---:|---:|
| 1h/1 | 0 | 0.000 | 0.000 |
| 1h/2 | 10 | 6.460 | -73.591 |
| 1h/3 | 35 | -192.729 | -472.820 |
| 4h/1 | 63 | 831.801 | 327.800 |
| 4h/2 | 1 | 8.130 | 0.138 |
| 4h/3 | 18 | 1052.632 | 908.828 |

| Horizon | Arm | LONG MSE | SHORT MSE | Selected forecast / realized net5 |
|---|---|---:|---:|---:|
| 1h | original60 | 3476.675 | 3490.604 | 28.324 / -19.383 |
| 1h | corrected60 | 3364.548 | 3378.030 | 5.397 / -12.142 |
| 1h | train_constant | 3368.672 | 3382.172 | NA / NA |
| 1h | calibration_constant | 3367.396 | 3380.890 | NA / NA |
| 4h | original60 | 13049.900 | 13102.191 | 29.046 / -14.522 |
| 4h | corrected60 | 12244.607 | 12293.672 | 11.664 / 15.083 |
| 4h | train_constant | 12261.830 | 12310.977 | NA / NA |
| 4h | calibration_constant | 12255.303 | 12304.411 | NA / NA |

MSE is bps squared across all opportunities. Constants are fitted on
earlier data only. Opportunity weighting applies to MSE/bias, selected
trade weighting to forecast/realized means. Full fold/pooled components,
bias, median, streak and winner sensitivity are in results.json.

## Frozen decision

- 1h exploratory progression: False. Reasons: cost1: pooled net not above all controls; cost1/fold1: below20trades; cost1/fold1: nonpositive net; cost1/fold2: below20trades; cost1/fold3: nonpositive net; cost5: pooled net not above all controls; cost5/fold1: below20trades; cost5/fold1: nonpositive net; cost5/fold2: below20trades; cost5/fold2: nonpositive net; cost5/fold3: nonpositive net.
- 4h exploratory progression: False. Reasons: cost1/fold2: below20trades; cost1/fold3: below20trades; cost5/fold2: below20trades; cost5/fold3: below20trades.

The gate requires positive and sufficiently active corrected results in
every fold at both costs, and improvement over original, both constants
and HOLD. Predictive-error improvement alone does not pass the gate.

## Verification and limitations

Five focused tests and full330-test suite passed before the registered run.
Exact saved-result replay checked20 artifact hashes and parent/source
pins. Coefficients are recomputed deterministically on verify, but no
tree model is fitted or deserialized. The separate report check reconciles
12 scalar coefficients with least squares and93420 literal action decisions.
Future-ordering, inadequate support, replay, tamper and overwrite tests pass.
The initial independent review attempt hit a service usage limit. The
user-requested retry succeeded as POST-RUN review: five focused tests,
20 hashes, six memberships,12 coefficients,93,420 actions and report
accounting reconciled, with no blocking findings. Review did not repeat
full-suite/full-ancestry hashing or inspect raw data/upstream features.
See review.md for scope; this is not a claim of universal correctness.

No raw market data pages, validation, protected test or September outcomes
were used. Pins hash existing TRAIN/source files. No collector restart,
production edits, extra downloads, orders or long training run.

Replay:
```powershell
python experiments/mean_calibration.py verify
```

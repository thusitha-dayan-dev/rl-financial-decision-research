# v4.64: fixed trade-activity feature comparison

Executed one predeclared current60 versus current64 and shuffle64 study.
24 new scalar estimators;12 immutable baseline estimators reused through
their saved predictions. No additional tuning or PPO training.

| Horizon | Arm | Trades | LONG / SHORT | Net1 | Net5 | Gross | Fees5 | Crossing5 | Funding cost |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1h | baseline60 | 644 | 496 / 148 | -7330.834 | -12482.607 | 373.727 | 6439.716 | 6439.716 | -23.098 |
| 1h | real64 | 653 | 495 / 158 | -6810.033 | -12033.934 | 1006.609 | 6529.877 | 6529.877 | -19.210 |
| 1h | shuffle64 | 43 | 23 / 20 | -1378.900 | -1722.773 | -863.091 | 429.841 | 429.841 | -0.000 |
| 1h | hold | 0 | 0 / 0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| 4h | baseline60 | 725 | 484 / 241 | -4728.155 | -10528.315 | 4043.156 | 7250.200 | 7250.201 | 71.070 |
| 4h | real64 | 786 | 551 / 235 | -6220.727 | -12508.231 | 3290.996 | 7859.380 | 7859.381 | 80.466 |
| 4h | shuffle64 | 504 | 427 / 77 | -10940.870 | -14970.723 | -4842.698 | 5037.316 | 5037.315 | 53.393 |
| 4h | hold | 0 | 0 / 0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

Net/component values are sums of constant-notional bps, not account return
percentages. Horizons are separate experiments. Net1/Net5 use1/5bps crossing
per leg plus5bps taker/leg and actual historical funding. Same actions for
both costs. Negative funding cost means a receipt.

| Horizon/fold | Arm | Trades | Net1 | Net5 | Selected predicted net5/trade | Actual net5/trade |
|---|---|---:|---:|---:|---:|---:|
| 1h/1 | baseline60 | 465 | -6869.157 | -10588.448 | 31.848 | -22.771 |
| 1h/1 | real64 | 485 | -6672.327 | -10551.437 | 28.088 | -21.756 |
| 1h/1 | shuffle64 | 19 | -1090.936 | -1242.885 | 2.269 | -65.415 |
| 1h/1 | hold | 0 | 0.000 | 0.000 | NA | NA |
| 1h/2 | baseline60 | 95 | 264.187 | -496.190 | 13.993 | -5.223 |
| 1h/2 | real64 | 84 | 575.749 | -96.940 | 13.267 | -1.154 |
| 1h/2 | shuffle64 | 23 | -325.399 | -509.342 | 4.566 | -22.145 |
| 1h/2 | hold | 0 | 0.000 | 0.000 | NA | NA |
| 1h/3 | baseline60 | 84 | -725.864 | -1397.969 | 25.023 | -16.642 |
| 1h/3 | real64 | 84 | -713.455 | -1385.558 | 24.824 | -16.495 |
| 1h/3 | shuffle64 | 1 | 37.435 | 29.454 | 1.951 | 29.454 |
| 1h/3 | hold | 0 | 0.000 | 0.000 | NA | NA |
| 4h/1 | baseline60 | 487 | -4322.131 | -8217.229 | 33.883 | -16.873 |
| 4h/1 | real64 | 563 | -5726.002 | -10228.601 | 29.251 | -18.168 |
| 4h/1 | shuffle64 | 416 | -9122.099 | -12448.161 | 10.947 | -29.923 |
| 4h/1 | hold | 0 | 0.000 | 0.000 | NA | NA |
| 4h/2 | baseline60 | 132 | 54.008 | -1002.953 | 18.567 | -7.598 |
| 4h/2 | real64 | 109 | -269.793 | -1142.406 | 20.141 | -10.481 |
| 4h/2 | shuffle64 | 49 | -1156.660 | -1548.738 | 6.893 | -31.607 |
| 4h/2 | hold | 0 | 0.000 | 0.000 | NA | NA |
| 4h/3 | baseline60 | 106 | -460.033 | -1308.133 | 19.870 | -12.341 |
| 4h/3 | real64 | 114 | -224.932 | -1137.224 | 22.903 | -9.976 |
| 4h/3 | shuffle64 | 39 | -662.110 | -973.824 | 6.374 | -24.970 |
| 4h/3 | hold | 0 | 0.000 | 0.000 | NA | NA |

## Frozen gates and forecast comparison

| Horizon | Arm | LONG MSE | SHORT MSE |
|---|---|---:|---:|
| 1h | baseline60 | 3476.675 | 3490.604 |
| 1h | real64 | 3473.535 | 3487.453 |
| 1h | shuffle64 | 3387.994 | 3401.572 |
| 4h | baseline60 | 13049.900 | 13102.191 |
| 4h | real64 | 13097.940 | 13150.424 |
| 4h | shuffle64 | 12562.016 | 12611.320 |

MSE uses all scoring opportunities; units bps squared. One seeded shuffle is
a sanity control, not a null distribution or significance test.

- 1h progression: False. Failures: cost1: pooled net not above all controls; cost1/fold1: nonpositive net; cost1/fold3: nonpositive net; cost5: pooled net not above all controls; cost5/fold1: nonpositive net; cost5/fold2: nonpositive net; cost5/fold3: nonpositive net.
- 4h progression: False. Failures: side0: MSE not improved; side1: MSE not improved; cost1: pooled net not above all controls; cost1/fold1: nonpositive net; cost1/fold2: nonpositive net; cost1/fold3: nonpositive net; cost5: pooled net not above all controls; cost5/fold1: nonpositive net; cost5/fold2: nonpositive net; cost5/fold3: nonpositive net.

## Saved-forecast attribution (no new fits or policy)

Compare each prediction to its fit-prefix target mean, separately per side.
This constant is fixed before outer outcomes. Error difference decomposes
exactly as E[(prediction-constant)^2] minus2E[(prediction-constant)*(truth-constant)].
Positive difference means forecast variation/bias did not earn its squared
error cost relative to that constant. This is descriptive attribution, not
a fitted shrinkage coefficient or a newly selected trading strategy.

| Horizon | Arm | Excess MSE LONG | Excess MSE SHORT |
|---|---|---:|---:|
| 1h | baseline60 | 108.003 | 108.432 |
| 1h | real64 | 104.863 | 105.281 |
| 1h | shuffle64 | 19.322 | 19.399 |
| 4h | baseline60 | 788.070 | 791.214 |
| 4h | real64 | 836.109 | 839.447 |
| 4h | shuffle64 | 300.186 | 300.343 |

## Verification and scope

Six focused tests and full325-test suite passed before real fitting.
All33 registered artifacts verified; exact model/prediction/target/action/metric
replay used zero extra fits. Every original outer cost component matched
the pinned parent; baseline actions matched saved mean0 exactly.
Literal independent saved-output action checks:56052, with stress net and MSE
reconciliation. Full components, medians, drawdown, losing streaks, top-five
removal and selected predicted/actual means are saved in results.json.
Drawdown is closed-trade constant-notional drawdown, not MTM account risk.
See review.md for independent review scope and any limitations.

Input inventory:48 verified cached archives (47 monthly and one daily),
132,938 TRAIN rows. Four extras finite throughout;11 no-activity rows have
explicit flags. Extra feature hash and indices are saved. Future-prefix
invariance and previous96bar centering are tested on synthetic fixtures.
Current60 already contains12 volume/flow indicators; this tests incremental
activity information, not volume versus no volume.

No validation, protected final test or reserved September outcomes used.
No new downloads, collector restart, production changes or real orders.
Parent sources/results are preserved. Upstream joblib/NumPy deprecation
warnings do not prevent exact reload.

Replay without fitting:
```powershell
python experiments/trade_activity.py verify
```

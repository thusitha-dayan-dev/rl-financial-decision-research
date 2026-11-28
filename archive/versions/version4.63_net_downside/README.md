# v4.63: lower-tail prediction improves; trading gate fails

Completed the predeclared TRAIN-only direct-net mean versus q10 pilot:24 scalar
estimators, two horizons and three chronological folds. Both horizons fail
the frozen trading screen. The q10 policy takes zero trades in every fold.
Do not promote it, call zero PnL profitability, or relax its rule after results.

| Horizon | Mean trades (LONG/SHORT) | Mean net, 1bp crossing | Mean net, 5bps crossing | Downside trades/net |
|---|---:|---:|---:|---:|
| 1h | 644 (496/148) | -7330.834 | -12482.607 | 0 / 0 |
| 4h | 725 (484/241) | -4728.155 | -10528.315 | 0 / 0 |

Net values are summed constant-notional bps, not account return percentages.
Horizon studies are separate, not a combined portfolio. Costs include5bps
taker/leg, specified crossing/leg and historical funding. Drawdowns in
results.json are closed-trade cumulative-bps drawdowns, not MTM account risk.

## What failed and what was learned

Calibration did not cause all-HOLD. Every RAW q10 prediction is already
negative in both directions in all six cells, before downward correction.
Largest raw prediction is -40.293bps at1h and -65.006bps at4h.
No correction removal or action-code repair would create an eligible trade
under the declared positive-q10 rule. Literal action reconstruction agrees
on all37,368 policy decisions. Mean/quantile crossings are reported, not
silently reordered:21 short rows at1h/fold3 and1 long row at4h/fold1.

| Horizon | Raw pinball improvement, LONG | SHORT | Gross/trade | Fees/trade | Net with saved crossing removed |
|---|---:|---:|---:|---:|---:|
| 1h | 14.38% | 16.13% | 0.580 | 10.000 | -6042.891 |
| 4h | 10.79% | 9.68% | 5.577 | 10.000 | -3278.115 |

Pinball comparison is against each fit-prefix constant q10, weighted by outer
opportunity counts. It shows limited lower-tail predictive improvement,
not verified directional alpha, conditional coverage, or profit probability.
Outer raw violations range4.25–11.24% across side/fold/horizon; pooled values
are below10%. Downward correction is not a general calibration guarantee.
The positive-q10 condition is deliberately conservative and is not necessary
for every profitable strategy. This null result closes this policy, not all
possible distributional modeling.

Matched mean forecasts are optimistic on selected trades. Pooled gross is
positive, unlike the earlier v4.57 candidates, but much smaller than fees.
Removing the saved crossing charge alone still leaves both mean arms negative.
This arithmetic ablation retains saved fills/fees; it is not proof of actual
zero-slippage execution. Maker fills cannot be substituted without fill evidence.
v4.57 and this pilot have different training membership/targets/selection;
their PnL values are not a controlled improvement comparison.

## Decision and continuation boundary

No new PPO run or production change follows. Current features can improve
this downside-loss metric, but the tested decision rules have not established
a repeatable cost-adjusted directional edge. Neither more iterations nor
automatic q/threshold/window searches is justified by this result.

Before another fit, the next useful task is a separate predictive-feature
hypothesis with an economic mechanism and a fixed TRAIN-only falsification
budget. Inventory whether historical futures flow/basis inputs can supply
new causal information beyond current price/volume indicators, using existing
schema first. This is a proposed research question, not a claim those features
are available, missing, or profitable. Do not restart collection or open the
protected test as an automatic response to this failed pilot.

## Verification

Eight focused tests and full319-test suite pass. Exactly24 saved estimators;
all44 registered artifact hashes and source/data/runtime pins checked. Exact
model/target/prediction/action/metric replay fits zero additional models.
360 scalar component checks validate sampled training/calibration payoffs;
all outer payoffs match the immutable parent. Frozen support checks passed:
calibration periods span153–236days, with914–5649 opportunities per cell.
Pre-run independent scoped review and v4.62 review resolution: review.md.
Post-run attribution uses only saved arrays and result ledgers. Upstream
Joblib/NumPy deprecation warnings do not prevent exact reload.

Validation, protected test and reserved September outcomes were not used.
Collector stays stopped. No production config changes or real orders.
No user training command is required for this completed comparison.

Replay without fitting:
```powershell
python experiments/net_downside.py verify
```

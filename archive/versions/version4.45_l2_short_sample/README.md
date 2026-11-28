# v4.45: existing-data L2 comparison — completed

The user requested using the already collected two-to-three-day sample now.
Eight models were fitted and reloaded: current60 versus current60+9 L2,
real and matched seed42 shuffled targets, two chronological folds. The
separate v4.43 four-day study remains failed on its original data-quality
gates. This exploratory comparison neither repairs nor passes that study.

## Result

Adding L2 did not improve this small comparison. Both real arms lose in both
folds at both simulated cost levels, and L2 has higher pooled forecast error.
This does not establish that L2 is generally useless or identify the sole cause
of the original PPO losses. No PPO retraining or model promotion follows.

All quantities below are fixed-initial-notional bps per opportunity, except
MSE (bps squared) and trade counts. They are not account return percentages.
Both costs include taker5bps per leg plus actual funding.

| Arm | Trades / 32 | LONG / SHORT | MSE | Net/op, 1bp crossing/leg | Net/op, 5bps crossing/leg |
|---|---:|---:|---:|---:|---:|
| Current60, real | 18 | 0 / 18 | 1289.343 | -6.743 | -11.243 |
| Current60 + L2, real | 21 | 2 / 19 | 1441.756 | -8.010 | -13.260 |
| Current60, shuffle | 21 | 0 / 21 | 734.218 | -8.090 | -13.340 |
| Current60 + L2, shuffle | 19 | 0 / 19 | 725.328 | -7.654 | -12.404 |

The fold-specific training-mean forecast has pooled MSE24.744; all four model
arms have substantially larger error. One shuffle is a sanity comparison, not
a significance test. L2's real arm trades more, worsening aggregate cost even
though its gross PnL is also slightly worse.

| Fold | Train rows | Scoring rows | Real arm | MSE | Trades | Net/op 1bp | Net/op 5bps |
|---|---:|---:|---|---:|---:|---:|---:|
| 1 | 88 | 21 | Current60 | 1891.302 | 17 | -9.768 | -16.244 |
| 1 | 88 | 21 | Current60+L2 | 2122.571 | 18 | -10.401 | -17.258 |
| 2 | 131 | 11 | Current60 | 140.148 | 1 | -0.970 | -1.697 |
| 2 | 131 | 11 | Current60+L2 | 142.019 | 3 | -3.445 | -5.627 |

Full shuffles, ledgers, funding, realized drawdown and errors are in
`exploratory_run/results.json`. Pooled low-cost baseline gross is -0.238bps,
fees180.000bps, crossing36.000bps, funding cost-0.453bps (receipt), net
-215.786bps. L2 gross is -4.771bps, fees209.999bps, crossing42.000bps, funding
cost-0.453bps, net-256.317bps. These sums are accounting totals, not compounded
portfolio returns. Realized cumulative net maximum drawdowns are215.786 and
256.317bps respectively at lower crossing.

## Why this sample cannot show profitable one-bar trading at these costs

A post-fit accounting diagnostic evaluated both possible directions on the
SAME32 scoring opportunities using their known future entry/exit prices and
actual funding. No extra model or threshold was fitted. The greatest absolute
price movement in a holding interval is11.099bps (0.11099%). Approximate
round-trip fees plus lower crossing are12bps (0.12%). Exact price-scaled costs
and funding confirm neither LONG nor SHORT has positive net at ANY of the32
opportunities. The best single directional net is-0.907bps at lower crossing
and-8.912bps at higher crossing.

Thus even untradeable perfect future knowledge, with permission to HOLD,
achieves at most zero on these selected intervals. This is a ceiling for this
particular one-bar holding/cost sample, not an assertion about all BTC markets,
all timestamps, longer holds, different strategies or genuinely achieved fills.
It explains why this sample cannot demonstrate positive net through direction
accuracy alone. It does not excuse the observed poor forecast MSE.
Evidence: `cost_feasibility_bound.json`.

## Short-training feature extrapolation

Pre-fit feature-only inspection already found large out-of-training-range
standardized values: fold1 hourly Bollinger width up to15.23 standard deviations;
fold2 daily momentum up to69.92. These are finite train-only scaler outputs,
not a future-leaking normalization or newly confirmed code bug. Training
windows of24/36 hours provide little variation for slow-moving indicators.

Saved Ridge coefficient decomposition identifies hourly Bollinger width as the
largest fold1 average absolute contribution:32.252bps in baseline and34.285bps
with L2. Actual fold1 returns range only-8.217..+11.099bps, while predictions
range-64.958..-2.800bps and-67.960..-2.025bps respectively. Daily momentum is the
largest fold2 contribution, about7.4..7.6bps average absolute contribution.
Contributions reconstruct predictions exactly, but correlated-feature
coefficients are not a causal explanation. No coefficient was zeroed, feature
removed, clipping applied or model refitted after inspecting these outcomes.

Evidence: `preflight.json`, `feature_range_diagnostics.json`,
`saved_model_contributions.json`. A longer representative calibration history
would address this specific small-sample weakness, but the previous historical
experiments also failed to establish stable edge. Do not claim that simply
collecting longer or adding L2 will solve profitability.

## Sample/design disclosure

The immutable51-hour snapshot contains205 completed bars. This study uses its
first194 bars only:192 decision slots plus two delayed endpoints.153/192
decision slots are eligible (79.69%);39 are excluded. Of48 scheduled scoring
opportunities across the two folds,32 survive and16 are excluded. Both arms
use precisely the same retained rows. Gaps are rejected through decision to
exit; this retrospective quality filter is not live advance knowledge of
future connectivity. Rejected/stale observations were not repaired or imputed.

The initially written operational scoring minimum was12 per fold. Pre-fit
coverage inspection found21 and11; the minimum was transparently reduced to10
to honor the request to explore existing data. Both original and amended
protocols are preserved. The amendment used coverage only, before market
fits/predictions/PnL, but this remains coverage-adapted exploratory research.
Thirty-two related observations cannot provide strong profitability evidence.
The old study's90% coverage and160-training-row gates were never changed.

## Verification and preservation

- Five new tests; all18 combined L2 tests and full suite251 tests passed.
- Independent read-only reviewer found no critical/important blockers and
  independently reran the18 synthetic tests. Review did not fit market models.
- Exactly8 market fits;8 model/scaler pairs reloaded with identical predictions,
  memberships, permutations, target labels, per-row cost ledgers and metrics.
- All20 saved-run artifact hashes and current source/runtime pins checked.
-1280 separate scalar gross/fee/crossing/funding/net comparisons reconciled.
- Scalers use fold training rows only; strict t+2 purge, evaluation nonoverlap,
  later-row crop, insufficient-input blocking and no-overwrite were checked.
- Collector/pinned production code, original prepared snapshot, protected saved
  test datasets and old study protocols were not changed. No real orders.

Joblib's existing NumPy shape deprecation warnings do not prevent exact reload.
Existing public candle warmups include dates within older reserved calendar
periods; those raw prices were previously fetched for initialization. No
protected saved labels/test model evaluation were read for this study.

The bounded comparison is complete. Do not retune on this capture or repeat
PPO training from this negative result. The useful implementation priorities
are economic feasibility of the chosen holding interval and stable feature
calibration; any new predictive comparison needs a separate design and reserved
scoring data. No additional data stream was started or required for this work.

The user has no training command to run. Saved-model verification only:

```powershell
python experiments/l2_short_sample.py verify
```

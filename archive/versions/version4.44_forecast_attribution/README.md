# v4.44 — saved forecast failure attribution, completed

Completed 2026-10-04 while the live collector continued. This study uses only
saved v4.42 TRAIN forecasts/targets and v4.27 payoff arrays. It adds a
feature-free direction benchmark, an exact forecast-error decomposition, and
inner-to-outer entry-frequency attribution. It does not fit another model,
access the protected test set, change the L2 protocol, or rerun PPO.

## What the additional evidence says

The tested predictors have some favorable directional associations, but their
net value is small, inconsistent and usually consumed by costs. It is too
strong to say there is no signal at all. It is also unsupported to call the
remaining problem just an optimizer defect or just excessive slippage.

Counts below concern 18 real model/horizon/fold cases per target recipe. These
cases share history and are not 18 independent trials. `Zero threshold` is
the parent's existing rule that trades every nonzero forecast direction; it
is a diagnostic contrast, not a newly recommended strategy.

| Diagnostic | Original target | Aligned target |
|---|---:|---:|
| Positive Pearson forecast/return association | 15/18 | 16/18 |
| MSE better than earlier training-mean forecast | 1/18 | 1/18 |
| Centered MSE contribution better than a constant | 1/18 | 2/18 |
| Zero-threshold gross PnL positive | 15/18 | 15/18 |
| Positive after fees alone, before crossing/funding | 3/18 | 3/18 |
| Positive net at 1bp crossing per leg | 1/18 | 2/18 |
| Positive net at 5bps crossing per leg | 0/18 | 0/18 |
| Direction rule beats prior-training-mean direction, both costs | 14/18 | 14/18 |
| Direction rule beats its paired shuffle, both costs | 12/18 | 13/18 |
| Model/horizon groups with positive net in all three folds | 0/6 | 0/6 |

The mean-direction control chooses its constant sign using only the aligned
training targets from before that fold. All nine training means happen to be
positive, so this control holds LONG throughout each scoring window. Beating
it does not establish profitability or statistical significance; the separate
shuffle comparison is also only one control per case, not a null distribution.
The control is evaluated retrospectively here and cannot become an approved
strategy from this report.

## Forecast magnitude and costs

For the saved forecasts, the exact squared-error identity is:

`model MSE - train-mean MSE = squared-mean-bias difference + prediction variance - 2*cov(prediction, truth)`.

Of the aligned cases, 16/18 have a positive centered contribution
`variance(prediction) - 2*covariance`: the covariance benefit does not offset
prediction variation at its current magnitude. Mean bias alone therefore
does not explain most of the MSE disadvantage. This is an error decomposition,
not proof of a scaling bug or proof that out-of-sample recalibration will work.

For example, aligned 1-hour Ridge fold 1 has correlation +0.0393, gross
+1.605bps/opportunity, approximately 9.999bps fees, 2.000bps crossing and
0.013bps funding cost. Net is -10.407bps/opportunity. Its excess MSE is
+58.922bps squared: +9.176 bias difference +112.188 prediction variance
-62.441 covariance contribution (rounded). Directional association and
negative net performance can coexist without an accounting or reward bug.

The two aligned positive zero-threshold cases at lower crossing are 12-hour
Ridge folds 2 and 3: +5.215 and +1.040bps/opportunity. Fold 1 loses
-22.541bps/opportunity, and all 18 cases lose under higher crossing. Removing
crossing alone is not a general solution: only three aligned cases even have
positive gross minus fees before funding. Fees use the already supplied
5bps taker rate per leg; this audit does not authenticate a fee tier or model
passive fills.

Multiplying every prediction by a positive calibration constant leaves its
sign unchanged. It therefore leaves zero-threshold trade directions and their
PnL unchanged, even if MSE improves. With a nonzero threshold it changes entry
selection and needs a separately frozen, earlier-data-only calibration test;
it cannot be inferred profitable from an outer-window error decomposition.
No calibration coefficient was fitted or selected here.

## Why the selected positive cases are not sufficient

The aligned recipe chose HOLD in 13/18 cases because no tested configuration
met the earlier inner-window conditions. Of the five cases that traded,
three had positive gross and two positive net. The two positive net cases
contain only three and seven trades. Their entry frequency declined sharply:

| Case | Saved threshold | Earlier inner entry rates | Outer entry rate | Outer trades |
|---|---:|---:|---:|---:|
| 1-hour Ridge, fold 2 | 40bps | 0.559%, 0.602% | 0.060% | 3 |
| 4-hour Tree, fold 2 | 80bps | 3.098%, 4.643% | 0.562% | 7 |

These rates are reproduced from the frozen predictions and thresholds. They
show lack of entry-frequency stability; they do not prove its cause. The
inner and outer forecasts come from separately fitted models and changing
market periods, so the changes cannot simply be called a code defect.

Other selected examples also have different failure modes: 4-hour Ridge
fold 1 has +5.376bps gross/trade but -6.747bps net/trade (565 trades), while
fold 2 has negative gross -10.965bps/trade before costs (13 trades). No single
fee, magnitude or threshold explanation covers every case.

## Decision

Keep the completed historical recipe closed. There is no new profit-restoring
production patch justified by this audit. A blanket forecast rescaling, lower
trade threshold, optimistic maker fee, or another long PPO run would not be
an evidence-supported fix from these results.

The existing prospective L2 comparison remains the next distinct information
test. It asks whether new causal features improve forecasts and cost-adjusted
outcomes on the same opportunities. Its frozen gates and first-four-day window
remain unchanged. The findings here support retaining simple benchmark and
shuffle comparisons and distinguishing MSE improvement from economic value;
they do not justify tuning that live study after viewing these results.

## Verification and scope

- Checked all 872 completion-listed parent artifact hashes (553 +319).
- Audited all 72 outer forecast cases: both target recipes, three horizons,
  three folds, two model families and their paired shuffles.
- Reproduced 288 parent selected/zero ledgers across both costs and 72 saved
  MSE/direction metrics; reproduced each stored threshold-selection decision.
- Checked aligned targets against LONG gross payoff arrays, SHORT symmetry,
  scoring-index membership, delayed training purge and nonoverlap within cases.
- Verified hand-calculated error decomposition and LONG/SHORT/HOLD accounting.
- Replayed the complete saved-array audit exactly with immutable input/output
  fingerprints. These are numerical checks, not a fresh model reload/refit or
  independent peer review. No full production test suite was rerun because
  production sources were not changed.

The plan was written before these additional calculations, after the parent
aggregate outcomes were already known. TRAIN has been repeatedly researched.
No confidence intervals or significance claims are made; related folds,
overlapping training labels and shared horizon history limit inference.
Reported bps sums/averages are fixed-notional accounting, not account returns.
This supervised diagnostic does not identify the sole cause of original PPO
losses. Collector status at completion is separately recorded in
`collector_check.json`.

All cases, including shuffles: [full_tables.md](full_tables.md).
Machine results and lineage: `saved_audit/results.json`, `inputs.json`,
`completion.json`. No user training command is needed for this completed work.
Audit replay only:

```powershell
python scratch/v444_forecast_attribution.py --verify
```

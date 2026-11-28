# v4.58: validation failure attribution

Saved-prediction audit completed with no fits or new decisions. Both Tree60
candidates lose gross price PnL before fees. Their high predicted net values
do not transfer to the previously used development-validation period.

| Horizon | Selected trades | Wrong price direction | Predicted net/trade1bp | Actual net/trade1bp | Gross total | Funding receipts |
|---|---:|---:|---:|---:|---:|---:|
| 1h | 41 | 25 | +43.19 | -46.17 | -1404.03 | +3.41 |
| 4h | 34 | 19 | +96.35 | -26.84 | -512.23 | +9.46 |

Units are constant-notional bps. Predicted values are regression outputs,
not calibrated probabilities. Costs add losses, but removing all fees/crossing
would not make the selected price results positive. Funding receipts are small.
This diagnoses the failure of these tested candidates, not every historical PPO.

Gross-price MSE is worse than the final TRAIN-label-mean baseline: by0.81%/1.58%
over all1h/4h opportunities and13.88%/29.09% on selected trades. Overall gross
direction accuracy is about49.94%/49.93%; selected39.02%/44.12%. No significance
claim follows from these correlated observations. Funding MSE improves at1h,
but4h overall is effectively equal to the mean baseline and selected is worse.
Funding accuracy includes zero settlements literally and is not a trading edge.

The selected4h forecasts average -77.37bps unsigned price return whereas actual
returns average +87.47bps;29of34selected trades are SHORT. This is observed
directional mismatch, not evidence that simply reversing the strategy works.

Marginal feature support does not show a broad out-of-range explosion. Across
60features, validation fractions outside TRAIN1st/99thpercentiles average
1.21%/1.13%, versus TRAIN1.75% at both horizons. Maximum absolute mean shift is
about0.80TRAIN standard deviations. Full60-feature tables retain saturation
and individual tails. These marginal measures cannot rule out joint covariate
shift or changes in the relationship between features and future prices.

## Next research decision

Do not lower fees, tune validation margins, flip signs or add PPO steps as a
claimed fix. The next useful bounded diagnostic is TRAIN-only reliability of
the predicted best net score across the already saved out-of-fit folds. Freeze
score bins before reading their outcomes, retain both horizons/all folds and
costs, and see whether large forecasts historically correspond to realized
net value. This tests whether the entry threshold is built on unreliable
extreme forecasts, without fitting or using validation to choose a new rule.

Two focused numeric tests and the full302-test suite passed. Selected action/
ledger/component identities reconcile, dataset and nested source pins pass,
and exact audit replay with2artifact hashes passes. No protected data read.
Independent post-run reviewer was unavailable due a service usage limit; this
audit has tests and deterministic replay, not completed independent review.

```powershell
python experiments/transfer_attribution.py verify
```

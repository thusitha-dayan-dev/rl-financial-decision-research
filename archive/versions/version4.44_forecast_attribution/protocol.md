# v4.44 saved-forecast attribution (diagnostic only)

Authorized background research while the prospective L2 collector runs.
Question: do the completed v4.42 forecasts fail because of weak directional
value, magnitude/bias errors, execution costs, or selective entry instability?
This plan is recorded before the new calculations, but AFTER aggregate parent
results have already been inspected. It is retrospective exploratory research,
not a preregistered independent confirmation.

Scope: all original/aligned recipes, horizons 4/16/48 bars, three folds,
Ridge/combined301 Tree and each saved shuffle: 72 outer forecast cases.
Read only saved TRAIN predictions, training targets, decisions and payoff
arrays. No training, model selection, recalibration, new thresholds, protected
data reads, fresh L2 labels, production changes, or collector changes.

1. Check both parent completion manifests. Reproduce parent forecast MSE,
   direction accuracy, selected/zero ledgers, and threshold decisions.
2. Decompose excess MSE versus the earlier training-mean forecast exactly:
   excess = squared-mean-bias difference + variance(pred) - 2 cov(pred,truth).
   This is an arithmetic explanation of squared error, not causal attribution
   of the original PPO loss. Centered covariance cannot be traded by itself.
3. Compare the zero-threshold model direction against a constant direction
   chosen solely from the saved aligned training-return mean (zero = HOLD),
   on identical outer rows and both existing cost arrays. Keep original and
   aligned model arms separate. This benchmark is specified now and is not
   eligible for promotion even if it wins. It may just capture market drift.
4. Separate gross loss from positive gross erased by fees/crossing/funding;
   count fold consistency and real versus its matched saved shuffle. Quantify
   inner-to-outer prediction magnitude/entry frequency at the ALREADY selected
   threshold, and outer selected gross/net when it traded. A None threshold
   is no eligible inner configuration, not a prediction of zero return.
5. Report every case and all costs. Do not choose a horizon, flip forecasts,
   fit calibration coefficients, or change v4.43's frozen protocol from these
   results. Explain whether another cost reduction or calibration experiment
   is supported; a diagnostic discrepancy alone is not a production bug.

Verification: synthetic hand arithmetic for the decomposition and side costs;
all parent hashes; exact scoring indices and aligned truths vs saved LONG
gross payoffs; saved metric/ledger reconciliation; full replay of this audit
from immutable inputs. Save input and output fingerprints and the audit script.
No new significance test. Cases/horizons share data and are not independent;
training labels overlap, one shuffle is not a null distribution, and TRAIN
has been repeatedly researched. bps/opportunity is not portfolio return.

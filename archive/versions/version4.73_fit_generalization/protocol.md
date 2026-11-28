# Frozen-model apparent fit versus later development

Approved next bounded comparison. Measure the SAME twelve saved v4.63 mean
HistGradientBoostingRegressor models (2horizons x3folds x2directions) on their
original fitted rows, later calibration rows and outer rows. Zero new market
fits; no policy changes, calibrated back-application, capacity/threshold search,
collector or protected outcomes. Saved tree predictions are not PPO outputs.

All data come from existing version4.11 TRAIN only. These periods are repeatedly
used development evidence. Original membership: common_indices stride5 ending
t+1+h<floor(.8*outerstart); calibration step h, delayed exits<outerstart;
outer step h, delayed exits<outerend. Fitted rows can overlap in label horizons
and fit prefixes overlap across folds. Thus pooled train counts are repeated
fit-memberships, not unique independent observations. Sampling/regimes differ
across stages; this is not a pure same-distribution generalization experiment.

Check frozen recipe/data/runtime/source and model hashes BEFORE deserialization.
Reuse the original feature constructor and no other dataset. Verify all model
params, loss and60inputfeatures; NEVER call fit. Reconstruct exact memberships
and all delayed net targets (taker5cross5historicalfunding) against saved arrays.
Regenerate calibration and outer predictions from each saved model and require
exact equality to v4.63 before accepting its new apparent train predictions.

Save all three stages' indices, targets and original-model predictions. For each
direction report n, mean prediction/target, bias, MAE, RMSE, MSE, target/prediction
variance, covariance and Pearson correlation (null for zero variance). Report
MSE skill vs the ORIGINAL fit-label mean and vs a descriptive stage-mean oracle.
The oracle is this cell/stage outcome mean, unavailable prospectively; do not
turn it into a traded baseline. Positive skill means lower MSE, not profit.

For m=fit target mean, record the exact identity:
MSE(model)-MSE(trainmean)=mean((p-m)^2)-2*mean((p-m)*(y-m)).
This separates prediction amplitude and alignment arithmetically, not causally.
Aggregate per h/side/stage with concatenated samples and per-row fold-specific
fit-mean/stage-mean reference vectors. Never average fold skill ratios. Pooled
stage-oracle MSE uses cell-specific stage means, NOT a newly fitted global mean.

Do not calculate in-sample trade PnL from overlapping fitted rows. Do not apply
calibration coefficients trained on later rows to the apparent training fit.
No screen upgrade or promotion. Report sign pattern of train/calibration/outer
skill for ALL12 models. Strong apparent fit but later poor skill points to lack
of transfer for this recipe, which can include overfitting or regime/sampling
shift; it cannot distinguish these alone. Poor apparent fit is also ambiguous
between regularization/capacity/optimization/noise. Neither proves an NN issue.

Fixed budget12modelloads per execution and three predictions each, zero fitting.
Exact verification may repeat inference only. Five-hour/20minute cooling applies
if reached, though this should be short. Preserve all existing artifacts and
failed gates. Tests before implementation: literal MSE decomposition, shifted
mean, zero variance, unequal-weight pooling, purge/membership tamper, prediction
tamper and no-fit replay. Full suite, exact arrays/JSON replay and independent
pre/post review. No external API, financial advice or profitability assertion.

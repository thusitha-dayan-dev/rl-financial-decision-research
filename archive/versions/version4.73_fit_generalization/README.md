# Frozen-model fit versus later development: apparent fit does not transfer

Completed 2026-10-07 (Asia/Colombo). All twelve existing direct-net mean
tree models beat their fitted-label mean on the exact rows they trained on.
All twelve are worse than that same fixed mean in both later calibration
and outer development periods. This is a consistent lack of useful MSE
transfer for this saved recipe. It does not identify a neural-layer defect,
prove memorization or separate overfitting from temporal/sampling changes.
No new model was fitted and no trading policy or production code changed.

## Matched frozen models

Models: v4.63 mean_0/mean_1 HistGradientBoostingRegressor, both 1h and4h,
all three folds. Each exact estimator is applied to its original fitted
rows, next calibration block and subsequent outer block, using original
60 features and delayed net labels: t+1 entry, t+1+h exit, taker5 +
crossing5 bps/leg and historical funding. No calibrated model is applied
backwards to the training period; that would contaminate this comparison.

The apparent-fit observations are genuinely used by the saved fit. All
three stages still lie inside the repeatedly reused TRAIN dataset; the
later periods are development evidence, not newly untouched holdout data.

## Pooled skill relative to each model's fitted-label mean

Skill = 1 - model MSE / fixed training-mean MSE. Positive means smaller
squared prediction error; it is NOT return, accuracy, profit or confidence.
Each pooled observation keeps its own fold-specific baseline mean.

| Horizon | Direction | Apparent train skill | Later calibration skill | Later outer skill |
|---|---|---:|---:|---:|
| 1h | long | 7.252% | -1.151% | -3.206% |
| 1h | short | 7.252% | -1.151% | -3.206% |
| 4h | long | 12.385% | -2.866% | -6.427% |
| 4h | short | 12.385% | -2.866% | -6.427% |

The train improvement is modest, roughly7.25% at1h and12.39% at4h;
this is not a near-perfect fit. Later outer errors are approximately3.21%
and6.43% worse than the fixed mean. Raw MSE can be lower in later periods
because those targets have lower variance; compare normalized skill as
well as absolute error, rather than treating raw train/outer MSE as equal
difficulty. All twelve per-model signs agree with the pooled finding.

## Every model, not just a selected fold

| Horizon | Fold | Side | Train skill | Calibration skill | Outer skill |
|---|---:|---|---:|---:|---:|
| 1h | 1 | long | 9.266% | -3.120% | -4.978% |
| 1h | 1 | short | 9.266% | -3.120% | -4.978% |
| 1h | 2 | long | 6.881% | -0.340% | -0.249% |
| 1h | 2 | short | 6.881% | -0.340% | -0.249% |
| 1h | 3 | long | 6.111% | -0.283% | -2.286% |
| 1h | 3 | short | 6.111% | -0.283% | -2.286% |
| 4h | 1 | long | 14.969% | -3.952% | -9.966% |
| 4h | 1 | short | 14.969% | -3.952% | -9.966% |
| 4h | 2 | long | 12.179% | -3.249% | -3.374% |
| 4h | 2 | short | 12.179% | -3.249% | -3.374% |
| 4h | 3 | long | 10.697% | -1.247% | -0.664% |
| 4h | 3 | short | 10.697% | -1.247% | -0.664% |

## Error and alignment details

| Horizon | Side | Stage | Memberships | RMSE (bps) | Correlation | Mean error (bps) | Amplitude | Twice alignment |
|---|---|---|---:|---:|---:|---:|---:|---:|
| 1h | long | train | 44638 | 82.063 | 0.33447 | -0.001 | 134.459 | 661.049 |
| 1h | short | train | 44638 | 82.227 | 0.33447 | 0.001 | 134.996 | 663.693 |
| 1h | long | calibration | 13957 | 66.206 | 0.03517 | 1.891 | 94.055 | 44.166 |
| 1h | short | calibration | 13957 | 66.339 | 0.03517 | -1.895 | 94.430 | 44.343 |
| 1h | long | outer | 14948 | 58.963 | 0.03021 | 2.399 | 147.651 | 39.648 |
| 1h | short | outer | 14948 | 59.081 | 0.03021 | -2.404 | 148.238 | 39.806 |
| 4h | long | train | 44632 | 157.374 | 0.41557 | -0.010 | 1069.769 | 4570.800 |
| 4h | short | train | 44632 | 157.689 | 0.41557 | 0.010 | 1074.044 | 4589.087 |
| 4h | long | calibration | 3489 | 131.538 | 0.03921 | 3.492 | 788.107 | 306.066 |
| 4h | short | calibration | 3489 | 131.801 | 0.03921 | -3.500 | 791.263 | 307.299 |
| 4h | long | outer | 3736 | 114.236 | 0.02519 | 5.027 | 953.709 | 165.639 |
| 4h | short | outer | 3736 | 114.465 | 0.02519 | -5.039 | 957.519 | 166.306 |

For training-mean reference m, exact MSE excess is
`mean((prediction-m)^2) - 2*mean((prediction-m)*(target-m))`.
Amplitude and twice-alignment columns use squared-bps units. On fitted
rows alignment exceeds amplitude, reducing MSE. On later stages amplitude
exceeds alignment, increasing MSE. This is an arithmetic decomposition,
not independent causal effects or evidence for a chosen shrinkage factor.
Pooled correlations also combine folds/regimes and are descriptive.

## Limits that matter for the architecture question

- These are tree forecasts, not PPO neural-network outputs. This study
  does not directly test extra neural layers, sufficient neural capacity
  or an RL learning objective. It gives no justification to deepen PPO.
- Fitted rows use stride5: 4h label horizons overlap, whereas 1h labels
  do not overlap. Later scoring uses stride h. Regimes, sampling and
  target variance differ. Failure to
  transfer may involve overfitting, nonstationarity, sampling or weak
  signal. This experiment does not distinguish them causally.
- Fit prefixes overlap across folds. Pooled training counts44,638/44,632
  are repeated fit-memberships, not unique independent observations.
  Long/short targets are also strongly mechanically related; twelve
  estimators are not twelve independent experiments.
- Retrospective stage-mean oracle metrics are saved in results.json. The
  oracle uses each cell's outcome mean and is unavailable prospectively.
  Pooled oracle errors preserve those cell means, not one fitted global mean.
- No training-row trading PnL is calculated; overlapping targets cannot
  be treated as independent sequential roundtrip trades. MSE skill alone
  cannot establish economic value, even if it becomes positive.

## Decision

Do not increase production neural depth or repeat a2M PPO run on the claim
that these forecasts cannot fit their own observations. They do achieve
some apparent fit; its benefit fails to transfer even to the next block.
v4.72 identified forecast-realization mismatch beyond the small rebate
approximation; this version adds direct apparent-fit evidence without
training anything or improving a failed gate after seeing results.

The next implementation, if undertaken, should target generalization and
be evaluated against the same frozen baseline under a single predeclared
change. A simpler/stronger-regularized predictor is a testable candidate,
not a demonstrated fix. First account for existing regularization and
recency studies; do not repeat them or sweep until one result looks good.
A matched sampling check may clarify the stride difference if needed.
No new fitting study is launched by this report. Protected test/September
reservations and all prior failed promotion gates remain unchanged.

## Verification

Run and exact inference replay were executed under a guard that raises if
HistGradientBoostingRegressor.fit is called: zero fit calls. Twelve saved
estimators loaded per execution; all recipe parameters and60 input columns
checked. Parent source/data/runtime recipe matched before deserialization;
all24 used model/label artifact hashes also matched. Exact train/calibration/
outer memberships, every delayed target and purge cutoff were verified.
All calibration and outer predictions reproduced saved v4.63 arrays exactly.
20 output hashes and 29 immediate pins plus nested parent recipe are recorded.
No protected dataset was loaded. The existing training environment builds
features from the same TRAIN parquet; that file and source/runtime are pinned.
Six focused tests pass; final full suite 374 tests pass in 61.998s.
Tests include literal shifted-mean arithmetic, zero-variance handling,
unequal weights with different fold-specific means, membership/prediction
tamper rejection, finite-input guards and prediction without fitting.
Existing joblib/NumPy warnings are retained in logs, not hidden as failures.
Independent pre/post review scope is recorded in review.md.

No training command is needed. Verification only (reads TRAIN, no fitting):
`python experiments/fit_generalization.py verify`

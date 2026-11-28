# One fixed tree interaction-capacity comparison

2026-10-13. Design only. User selected protocol preparation and independent review after the completed v4.96 readout. No fit is authorized by this document alone: runner implementation, independent implementation review and a verified no-fit preflight remain necessary.

## Question, novelty and decision value

Does restricting the existing 32-frame history tree to additive boosted stumps improve chronological forecast transfer **and** the economics of one fixed positive-net-forecast entry rule? Change only `max_leaf_nodes=7` to `max_leaf_nodes=2`; hold data, transformations, labels, iteration budget, shuffle, parameters and evaluation memberships fixed. A stump cannot make a within-tree interaction; a sum of stumps remains additive across the transformed lagged features. Existing input features can themselves embody interactions, so this does not remove all interactions from information supplied to the model.

The discriminating prediction is lower later squared error than the saved seven-leaf baseline with useful, sufficiently supported positive-cost economic decisions. Lower error from nearly constant forecasts or all-HOLD is not economic success. Failure closes this exact intervention without another leaf count, horizon, threshold, seed, window or regularization trial. Success earns only an exploratory development lead and a separately designed confirmation proposal.

This is selected prospectively now, not an automatic consequence of v4.96. The tree was already small and near its fixed-mean baseline (pooled outer skill -0.193%); the neural failures do not identify tree interactions as the cause. The evidence motivates a cheap, falsifiable last contrast for this specific capacity idea, not an expectation of profit. The result cannot diagnose or fix the production PPO reward or sampled-risk failure.

Alternatives reviewed: additional neural epochs/layers do not follow from apparent fit with failed transfer; v4.65 affine forecast correction and v4.60 recent-window work already failed their own gates. This contrast alters learned interaction capacity before fitting rather than tuning saved predictions. The optional idea in v4.74 was never executed; here it becomes a single designed comparison at h=4 only, using the completed history-tree reference rather than old current-frame trees.

## Scope and unchanged data contract

Use consumed TRAIN only. The sole original data path permitted for future preparation is `data/processed/version4.11/BTC_USDT_multi_tf_train.parquet`, with `require_access(path, 'development', registry)` before open, current registry read first, and byte hash matching the v4.94 preflight provenance. No VAL, TEST, raw archives, collector records, downloads or September outcomes. Derived artifacts must be explicitly allowlisted to the hash-verified v4.94 registered-run and v4.63 h4 reference directories; an arbitrary NPZ path is not an access bypass. Design/review uses source, metadata and receipts only, not market rows.

Inherit [v4.93 sections 2–4](../version4.93_neural_transfer_protocol/protocol.md) exactly: 132,938 rows at 15 minutes; 60 features; 32 completed frames ending at anchor t; flattened oldest-first 32x60=1,920 inputs; deterministic environment clipping; fit-only normalization of the first 56 columns on the union of fit windows; four time channels unchanged; per-side fit-label mean/std with floor 1e-6. Reuse each frozen v4.94 transform, column ordering, feature array and split; no refitting scalers on a different row set.

| Fold | Fit boundary B | Outer start S | Exclusive end E | Fit n | Calibration n | Outer n |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 58506 | 73133 | 93061 | 11691 | 3656 | 4981 |
| 2 | 74448 | 93061 | 112989 | 14879 | 4652 | 4981 |
| 3 | 90391 | 112989 | 132937 | 18068 | 5649 | 4986 |

Exact anchors and purge remain as v4.93: fit `arange(48,N-5,5)` with t+5<B; calibration `arange(B,S-5,4)`; outer `arange(S,E-4,4)` with exits before E. All arrays must match frozen memberships. Fit/score strides still differ, equally for both tree arms; the intervention does not identify sampling versus regime effects. Folds share fit history; both sides are coupled. All periods are reused development, never called independent confirmation.

No upstream pipeline changes. Provenance and prefix-causality evidence are inherited from the reviewed v4.94 preflight; check their hashes. A changed source/runtime/data contract stops readiness; never silently regenerate a supposedly matched baseline with different semantics.

## Exact arms and fitted models

Saved baseline: the 12 v4.94 history-tree scalar estimators (real/shuffled x 3 folds x 2 sides), their transforms and all-stage predictions. Verify completion/cell manifests and source/runtime recipe identity before reuse. Do not refit these seven-leaf estimators. Do not substitute v4.63's 60-input trees.

Candidate: exactly **12 new scalar estimators**, 2 label kinds x 3 folds x 2 sides. Same `HistGradientBoostingRegressor`: max_iter=100, max_leaf_nodes=2, min_samples_leaf=64, l2_regularization=10, learning_rate=0.05, early_stopping=False, random_state=42, loss='squared_error'. All other constructor/default parameters and package versions must equal the saved baseline; save the expanded `get_params()` for both and assert only max_leaf_nodes differs. CPU, one thread in each numerical library. One sequential fit at a time.

Targets are standardized stress-cost net labels, both sides ordered LONG, SHORT. Identical real fit rows. Shuffled candidate uses the same saved paired-label permutation `default_rng(10000+fold).permutation(n_fit)` as its seven-leaf control. No neural models, calibration coefficients or extra seed. Save all 12 final estimators before outcome scoring; no early outcome peek to adjust or stop favorable/unfavorable cells. Fixed resource/integrity failure may stop incomplete.

Economic comparison arms: real2, real7, shuffle2, shuffle7, fit_mean, calibration_mean, HOLD. Fit/calibration means are two-component stress-net label means from their respective earlier segments; compute and pin them for all folds before candidate fits and before this study's outer evaluation. Calibration mean is an economic mean-shift comparator only; primary forecast skill always uses the original fit mean. No correction of either model.

## Economics and timing

Exactly one hour h=4; decision after completed bar t, entry close t+1, exit close t+5. No intrabar stop/take-profit. For side s in {+1,-1}, p=close[t+1], q=close[t+5], crossing c in {0.0001,0.0005}, set a=p*(1+s*c), b=q*(1-s*c). Per reference notional at p (quantity 1/p), bps components are:

```
gross    = 10000*s*(q-p)/p
crossing = 10000*s*((a-p)+(q-b))/p
fees     = 10000*0.0005*(a+b)/p
funding  = 10000*s*sum(event*rate*mark at t+2..t+5)/p
net      = gross-crossing-fees-funding
```

User-reported taker=5 bps/leg; maker=2 is unused. Crossing 1 and 5 bps/leg are fixed scenarios, not measured fills. Funding at entry excluded, exit included. Fit/evaluate forecasts against stress c=.0005 labels; c=.0001 changes realized economics only, never training target or chosen actions. Do not subtract a flat 8 bps to fabricate the low-cost label; recompute both from the same guarded prices/events. Stress labels must match v4.94 and pinned v4.63 h4 labels to absolute1e-7 bps, rtol0, in all stages. Check low-cost components against a literal independent order/cash calculation before fitting; positive prices and finite inputs required.

Fixed action rule for every forecasting arm: LONG if long prediction is strictly greater than both short prediction and zero; SHORT symmetrically; otherwise HOLD, including exact positive ties. Zero threshold; no optimization, ranking or chosen subset. Use stress predictions and identical actions for both crossing scenarios. HOLD cashflow is zero.

Economic endpoint uses outer periods only; fit and calibration forecast diagnostics do not choose actions/rules/thresholds. Report all outer folds, pooled chronological opportunities and both directions. No retrospective trade-time filtering.

Consecutive outer anchors differ by4; one trade's close t+5 can equal the next trade's entry close. Treat them as two separately accounted closed trades (not statistically independent), close first then open, charge both orders even on same-side continuation. No netting, overlapping positions, hidden leverage, compounding, liquidation or reinvestment. End each fold flat with its specified last exit; do not carry positions between folds. Units are summed constant-reference-notional bps, not account-return percentages. Closed-trade drawdown cannot establish intratrade or live account risk. Report this limitation alongside all economic results.

## Readout and fixed progression rules

Retain original v4.94/v4.96 NO_GO. The following is a **new** engineering screen on already consumed data, not a revised old pass and not an independent profitability test. No support count or bootstrap threshold here establishes adequate power universally.

Forecast outputs: both candidate kinds and saved baselines on exact fit/calibration/outer anchors; side/fold/pooled MSE, MAE, bias, variance, correlation and skill. Sum squared errors with each row's original fold mean; never average skill ratios. Nonfinite inputs, labels, predictions or error totals stop as inconclusive. A zero prediction/target variance makes correlation undefined: report null with an explicit reason, without invalidating otherwise finite error/economic results. A zero reference squared-error denominator makes its required skill undefined and the corresponding gate inconclusive; never replace it with a passing value. Shuffled true-label apparent-fit scores are labeled separately from shuffled optimization loss.

Forecast gate F requires all:
1. real2 apparent pooled fit skill >=0.01 and outer pooled two-side skill >=0.01.
2. real2 outer two-side skill >0 in every fold; both pooled side skills >0.
3. real2 outer pooled skill minus real7 >=0.005, and real2 minus real7 >0 in every fold.
4. shuffle2 and shuffle7 outer pooled skills each <0.01; real2 minus shuffle2 pooled skill >=0.01. The exact null-veto predicate is shuffle2 OR shuffle7 pooled outer skill >=0.01: this yields INCONCLUSIVE_NULL, not a lead. A real2-minus-shuffle2 margin <0.01 alone is ordinary F failure, not a null veto.

Report paired real-minus-shuffle7 margins as descriptive; the candidate cannot pass simply by beating a negative shuffled model.

Economic outputs: actions/opportunity count, LONG/SHORT trades, entry days/weeks/span, sum gross/crossing/fees/funding/net, mean/median trade net, selected forecasts versus realized stress net, closed-trade drawdown, max loss streak, top-five-winner removal, leave-one-UTC-week-out totals, concentration by week/fold. Positive trade count is episodes, not intermediate bars. For an arm with no selected trades, counts, summed cashflows, closed-trade drawdown and loss streak are zero; trade mean/median, selected-forecast summaries, first/last entry and span are null with explicit no-trades reasons. Support fails before interpreting those unavailable summaries; valid all-HOLD output is not an integrity error. Time is UTC entry close t+1. Epoch weeks use floor(timestamp_seconds/604800), not local calendar weeks.

Economic gate E requires all at both crossing scenarios:
1. real2 has >=30 trades, >=8 distinct active epoch weeks, and >=90 days between first and last selected entry in each fold; net >0 in each fold. Insufficient activity is INSUFFICIENT_SUPPORT, never a pass from HOLD.
2. Pooled real2 net strictly exceeds every comparator (real7, shuffle2, shuffle7, fit_mean, calibration_mean, HOLD).
3. Pooled real2 net stays >0 after deleting its five largest positive trade nets (delete all positives if fewer than5). Every leave-one-week-out pooled real2 total remains >0. Deletions are diagnostics, never strategy filters.
4. The paired block-bootstrap 95% lower percentile for pooled net-per-opportunity improvement over each comparator is >0, using the single procedure below.

Uncertainty question: is the positive net-per-opportunity difference stable to resampling observed weeks, rather than being driven by one favorable block? Include all opportunities with HOLD zeros; use exactly2,000 replicates and `default_rng(49701)`. For each replicate and fold in order1,2,3, resample with replacement the same number of observed epoch-week groups as that fold contains, ordered by week ID. Include partial boundary weeks, keep their original opportunity counts, and never omit zero-trade weeks. Keep bootstrap draws with no selected trades as zero net: never omit or redraw them. Their opportunity denominators remain strictly positive because every sampled group contains observed opportunities. Use the same sampled groups for every arm and both costs; combine folds by summed net divided by summed opportunities (not the average of fold/week means). Report quantiles .025/.5/.975 via NumPy method='linear' for each paired difference. Save sampled week-index matrix per fold for exact replay. Dependence within each fold-week fragment is retained. Fragments of the same epoch week crossing a fold boundary are sampled independently, so their cross-fold dependence is not preserved. Dependence across weeks, shared training history and repeated development selection are not corrected. These are descriptive robustness intervals, not p-values or confirmatory coverage guarantees. No alternate block sizes, confidence levels or seed runs.

Decision precedence: integrity/completeness first; then null discrimination; then F and E. F and E both pass => DEVELOPMENT_CAPACITY_AND_ECONOMIC_LEAD (no deployment); F only => FORECAST_ONLY_NO_ECONOMIC_LEAD; E only => ECONOMIC_ONLY_NOT_CAPACITY_SUPPORTED; neither => NO_GO. Insufficient trade support is explicitly named under E failure. E-only cannot choose a trading candidate or bypass the forecast test in this study. Every non-joint-pass closes this exact intervention without a next setting. A joint pass permits only a separately gated confirmation design, not protected-data access, a PPO gate waiver or orders.

## Budget, interruption and readiness

Hard total budget **3,600 active seconds** for future preparation, all12 candidate fits, scoring, saved-model replay and independent numerical verification combined; maximum600 active seconds per scalar fit. Conservative persistent accounting, including unclean restart gaps; no reset or extension. One-time design/source review is not model-run time. Default old5h/20min cooling policy is retained but cannot be reached under this one-hour cap. Run sequentially and check active processes plus a run lock before launch. Do not disturb unrelated processes.

Tree fitting is not checkpoint-resumable. Persist a per-cell attempt marker before fit; on interruption with an unreceipted attempt, stop INCOMPLETE and preserve files. Never automatically refit that cell. Fully completed, hash-verified cells may be reused on a verified recovery within the original total cap; verification interruption may resume with fitting disabled. No baseline retraining. Twelve fits is an absolute inventory, not a per-retry allowance.

No-fit preflight must bind: this reviewed protocol; exact v4.94 baseline manifests/models/normalizers/predictions; saved runtime; current dependency source closure; original TRAIN hash; transforms,60 ordered columns,1,920 input schema; memberships/permutation; all earlier means; both-cost label/component arrays and cash-identity tests; output location and caps. Check fixed interval coverage and report clairvoyant max(0,net_LONG,net_SHORT) opportunity count/sum as a feasibility bound only. If a fold has zero stress-cost profitable opportunities, stop before fitting; hindsight positives do not prove predictable opportunity. No data-based gate retuning.

Tests required before fits: fixed leaf-only parameter diff; exact saved-baseline identity/zero baseline fits; prohibited input rejected before open; memberships and purge; two-side shuffle; flat-price and nonzero-funding literal cash identities; low/high crossing with identical actions; tie and nonpositive forecasts HOLD; zero-activity/support gates; all-stage saved replay; correct fold pooling; partial/zero-trade week bootstrap weighting and deterministic replay; constant/all-HOLD fixture with better MSE fails E through insufficient support; the exact fit-mean predictor fails F; null veto; interrupted tree not duplicated; cap exhaustion cannot yield complete; source/artifact tampering rejected. Use synthetic cases for tests, not protected outcomes.

Independent protocol review, then independent runner/test review and successful hashed no-fit readiness receipt are required. Baseline functional replay can be performed with inference only during preflight and charged to budget. New candidate replay and literal economics must complete before declaring results valid. An unavailable reviewer is pending, not passed. No implementation or training command is provided by this design stage.

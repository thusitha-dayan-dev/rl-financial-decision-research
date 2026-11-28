# Matched neural fit and chronological transfer — prospective protocol

Date: 2026-10-13. This specifies one supervised diagnostic. No model has been fitted under it. **GO for isolated runner implementation; NOT READY for market fitting until the implementation/readiness checks below pass.** This is the explicit ordering revision recorded in [v4.92](../version4.92_research_decision/README.md), not a waiver of the failed PPO sampled-risk gate.

## 1. Question, alternatives and scope

Test whether the current custom feature extractor plus recurrence improves apparent fit and later forecast skill over a simple recurrent representation with identical information, labels, sample memberships, optimization budget and heads. A history-matched tree and a fixed fit-label mean are controls. No depth search, PPO training, actor-loss change, feature addition or trading-policy selection.

Alternatives considered: reusing only the old current-frame tree would confound history access; a market PPO actor-loss pilot would combine market forecasting and policy-learning uncertainties. Choose the matched supervised comparison first. The earlier tree fit/generalization experiment is not repeated: its results are context and label/membership references; new trees receive 32-frame histories rather than its one-frame input.

Choose only h=4 (one hour on 15-minute bars), prospectively, to keep a finite experiment and avoid the h=16 training-label overlap described in v4.73. This is a design choice after reviewing development evidence, not an independent confirmation or an unbiased horizon selection. Both LONG/SHORT outputs are reported, but they are mechanically related and not independent experiments.

## 2. Data access, membership and causality

Only `data/processed/version4.11/BTC_USDT_multi_tf_train.parquet`; require `require_access(path, 'development', registry)` before opening data. Do not open VAL, TEST, raw archives, collector data or September reserved outcomes. TRAIN is already consumed development data. Expect 132,938 contiguous 15-minute rows. Reuse `net_downside.membership(N,start,end,4)` exactly, and compare its arrays to the pinned v4.63 h4 artifacts before fitting.

| Fold | Fit boundary B | Outer start S | Exclusive outer end E | Fit count | Calibration count | Outer count |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 58506 | 73133 | 93061 | 11691 | 3656 | 4981 |
| 2 | 74448 | 93061 | 112989 | 14879 | 4652 | 4981 |
| 3 | 90391 | 112989 | 132937 | 18068 | 5649 | 4986 |

Exact anchors: fit `arange(48,N-5,5)` filtered to `t+5 < B`; calibration `arange(B,S-5,4)`; outer `arange(S,E-4,4)`. Expected last anchors fit 58498/74438/90383, calibration 73126/93052/112983, outer 93053/112981/132929. Label exits must satisfy `< B`, `< S`, `< E` respectively. No gap filling or dropping rows to make assertions pass.

Every anchor t receives completed-bar market features from `[t-31,t]`, ordered oldest to newest. Hidden/cell state starts at zero for each independent 32-row window; it never persists between anchors or stages. Historical feature context may cross a stage boundary because it was available by t; future features/labels cannot. Fit labels end before calibration begins. Fit prefixes and input windows overlap across folds, so pooled sample counts are not independent observations. Retain the original fit stride 5 and scoring stride 4 identically for every model; stage comparisons can still reflect sampling/regime changes.

Use the existing pinned `CryptoTradingEnv` feature construction without stepping or trading. Require 60 columns and the exact ordered column-name manifest written at preflight; last four must be `hour_sin,hour_cos,dow_sin,dow_cos`. Reject any surviving `fractional_days`/`fractional_weeks` feature because its global standardization would be unsuitable here. Run a prefix-causality test before use: feature rows through t must be identical when later rows are changed/removed. This new prefix test checks environment preprocessing of the existing parquet only, not raw-to-feature generation. Upstream completed-bar/HTF availability relies on the inherited [data provenance audit](../version4.74_research_plan/data_audit.md) and v4.11 dataset manifest; pin the current feature builder/merger and manifest as reference provenance, without claiming a fresh full pipeline audit. A causal preprocessing failure stops this study; do not silently fix production and continue with different data semantics.

Feature preprocessing is shared by every model: retain existing deterministic clipping, fit mean/std (ddof=0) for the first 56 columns only on the unique union of fit input windows (indices 17 through the last fit anchor), divide by `max(std,1e-6)`, then clip those scaled values to [-10,10]. Keep the four time features unchanged. Fit no transform on calibration/outer rows. Transform stats are float64; model inputs float32. Target centering/scaling is per side, from exact fit labels, using `max(std,1e-6)`. Revert predictions to bps before reporting.

## 3. Economic label, not simulated account profit

Copy the frozen v4.63 h4 direct-net target with delayed **close at t+1** entry and close at t+5 exit. This is not the v4.82 next-open execution adapter and not production ATR exits. Let p=close[t+1], q=close[t+5], side s in {+1,-1}, c=0.0005. Entry `a=p*(1+s*c)`, exit `b=q*(1-s*c)`.

`gross = 10000*s*(q-p)/p`

`crossing = 10000*s*((a-p)+(q-b))/p`

`fees = 10000*0.0005*(a+b)/p`

`funding = 10000*s*sum(event*rate*mark at rows t+2..t+5)/p`

`net = gross-crossing-fees-funding`

LONG/SHORT output order is `[+1,-1]`. Funding at the entry row is excluded; exit-row funding included, matching the old label. Taker 5 bps per leg matches the user's reported taker fee; crossing 5 bps per leg is a fixed research stress assumption, not measured live fills. Maker 2 bps is user-reported but unused because this label uses taker entries and exits. No leverage, compounding, account sizing, SL/TP, liquidation, cooldown or invented account state enters the labels. There is no aggregate PnL or drawdown gate in this forecast study. HOLD has zero trading payoff but is not a zero-net-return forecast for either side; the forecast reference is the fit-label mean.

Reconstruct labels with the existing vectorized function and independently verify the scalar formula, then require all train/calibration/outer label arrays to match pinned v4.63 artifacts (absolute tolerance 1e-7 bps, rtol=0). A mismatch stops before fitting. Do not interpret skill as profitability.

## 4. Fixed model families

Both neural models receive identical `[batch,32,77]` inputs: 60 transformed market features plus 17 literal zeros per frame. These zeros hold account input constant to reuse the exact custom extractor interface; they are not a valid live account state. The test is a supervised representation adapter, not the complete production PPO policy.

- **simple:** per-frame `Linear(77,128)` then Tanh.
- **custom:** unmodified `CryptoSotaFeatureExtractor(Box(shape=(77,)), features_dim=128, n_market_features=60, n_account_features=17, n_time_features=4, use_attention=False)`. Flatten batch and time to `[batch*32,77]` before calling it, then reshape to `[batch,32,128]`; do not pass a 3D tensor directly to this extractor. Preserve its default GRN dropout 0.2 in training; eval mode disables dropout.
- Shared backbone/head: one unidirectional `LSTM(128,128,batch_first=True)`, zero initial states, final time output, `Linear(128,128),Tanh,Linear(128,128),Tanh,Linear(128,2)`. No critic, policy logits, reward, advantage or PPO clipping. Parameter counts and exact module shapes are reported; equal update count does not mean equal compute or capacity.
- **history tree:** two scalar `HistGradientBoostingRegressor`s on the same transformed 32x60 history flattened oldest-first to 1,920 inputs. Fixed parameters: max_iter=100, max_leaf_nodes=7, min_samples_leaf=64, l2_regularization=10, learning_rate=.05, early_stopping=False, random_state=42, loss='squared_error'. Same standardized side targets, inverted for reports. Do not substitute the old 60-input saved estimator as this control.
- **mean:** fixed per-fold two-component fit-label mean, no later recalibration.

## 5. Fits, controls, optimizer and finite budget

Main real neural fits: 2 families x 3 folds x seeds [42,43,44] = 18. Shuffled-label negative controls: 2 families x 3 folds x seed 42 = 6. History trees: real and shuffled, 3 folds x 2 sides = 12 scalar fits. No grid or fallback model.

For each fold, shuffle paired LONG/SHORT fit labels together with `default_rng(10000+fold).permutation(n_fit)`. Apply that identical permutation to every shuffled family; scoring always uses true later labels. Save it. Real/shuffled seed-42 pairs share initial weights and anchor batches. All neural arms for a fold/seed share the batch-index stream `default_rng(20000+100*fold+seed).integers(0,n_fit,size=(2048,64))`. Use separate RNG for model initialization/dropout; copy common LSTM/head initialization from a separately seeded shared template for matching fold/seed. Use shared-template seed `60000+100*fold+seed` in an isolated Torch RNG context; frontend initialization seed `70000+100*fold+seed+family_offset`, where simple offset=0 and custom=10000. Use PyTorch module default initialization, then copy common LSTM/head weights from the shared template. Reset Python/NumPy/Torch training RNG to `90000+100*fold+seed` after construction, before update 1; never reset during a cell except exact checkpoint restoration. Generated controls use fold=0 and the same formulas; their batch stream remains seed 50001. Real/shuffled and generated signal/null pairs reset to identical initial training RNG state per family. Save initial-state hashes and the batch stream. No accidental RNG consumption by one extractor may change the shared components.

Every neural fit: exactly 2,048 AdamW updates, batch 64 windows, MSE averaged across batch and both standardized targets; lr=3e-4, betas=(.9,.999), eps=1e-8, weight_decay=1e-4, max gradient norm=1.0. Float32, CPU, torch threads=1 and interop threads=1, no AMP, no LR schedule, no early stopping. Seeds initialize Python/NumPy/Torch; set `torch.use_deterministic_algorithms(True)` and fail on unsupported operations; log versions and the enforced setting. Inference is eval mode, ordered batches of 256. Save training-loss/gradient telemetry every 128 updates; retain only the final model for outcome comparison. No outcome-selected checkpoint.

Before any market fit run four **new adapter controls**, necessary because this supervised adapter is new: simple/custom x known-signal/independent-null, seed 42, same 2,048-update optimizer and batch sizes. Generate 4,096 fit and 2,048 fresh evaluation windows from independent RNG seeds 30001/30002, with 56 iid uniform[-1,1] quantitative channels and four sin/cos time channels from two independent uniform angles per row. Targets are `[z-20,-z-20]`, where `z=10*x[last,0]+5*mean(x[last-7:last+1,1])`. For null, derive z from an independent identically generated window set using seeds 40001/40002. Fit transforms on generated fit windows only. Use fixed batch stream seed 50001 for all four; same initialization per family between signal/null. No synthetic targets use market outcomes.

Adapter-control acceptance: each signal family's fresh-evaluation pooled two-side MSE skill >=0.90 against its fit-mean reference; each null skill <=0.02. Nonfinite values or failure of the stated signal/null thresholds stop before any market fit. A null predictor approaching the fit mean is expected, not a collapse failure. This establishes only this regression harness, not the failed PPO economic gate. No automatic rerun with a new seed/LR/budget if it fails.

Total maximum: **28 neural fits = 57,344 updates**, plus 12 scalar tree fits. Each neural fit capped at 45 active minutes; whole study (preflight, controls, all fits, evaluation and required numerical verification) capped at **6 active hours**. Whichever cap is reached first stops the run as incomplete; do not compare shorter checkpoints with complete endpoints. Pause for 20 minutes after each 5 active hours. Time limits are ceilings, not a runtime estimate. A future runner must persist cumulative active time and honor it across interruption/resume. Resume only from exact saved model/optimizer/RNG/batch cursor state without resetting the budget; otherwise stop and report incomplete. No duplicate training process.

## 6. Readout and fixed decision table

Once all endpoint artifacts are fixed, score every model on exact fit, calibration and outer memberships. Calibration is a diagnostic middle period only: no calibration transform, threshold choice or checkpoint selection. Do not use any stage outcomes to choose training hyperparameters or rerun an arm.

Primary metric: outer pooled `skill = 1 - sum((prediction-y)^2)/sum((fold_fit_mean-y)^2)` across all outer anchors and the two sides, separately per model family/seed. Preserve each row's fold-specific mean. Report every fold/side/stage MSE, MAE, bias, prediction variance, target variance, correlation and skill, plus pooled scores. Zero reference squared-error sum (the denominator, not merely zero target variance) produces undefined skill and an inconclusive cell, not infinity or a pass. Never average fold skill ratios. No ensemble across seeds or test on a chosen seed. All reported stage skills, including shuffled apparent-fit skill, use true labels; optionally report shuffled training-objective loss separately with its permuted-label designation. Decision precedence: integrity/control/completeness first, then apparent-fit prerequisite, then transfer; a FORECAST LEAD requires apparent-fit skill >=0.01 for every seed as well as all criteria in its row. Relative custom superiority is a separate descriptive designation and never overrides a failed prerequisite.

| Observation | Registered decision |
|---|---|
| Access/pin/label/causality/nonfinite check fails, adapter controls fail, or budget/integrity incomplete | NOT READY/INCOMPLETE. No market inference claim or replacement sweep. |
| Apparent pooled fit skill <0.01 for a neural family in any seed | That recipe did not show the minimum apparent-fit improvement at this budget. Cannot distinguish weak signal, optimization or regularization/capacity solely from this. No default deeper network. |
| Apparent fit >=0.01 in all seeds, but later criteria below fail | Apparent learning did not establish robust chronological transfer for that recipe. Close this specified recipe; inspect recorded fold behavior without tuning consumed outcomes. |
| A neural family has outer pooled skill >=0.01 for all 3 seeds; every fold's two-side skill >0 for each seed; pooled skill exceeds the history tree for every seed; its seed-42 shuffled pooled skill <=0.01 and every real seed's pooled skill minus that family's single seed-42 shuffled pooled skill >=0.01 | DEVELOPMENT FORECAST LEAD only. Consider a separately registered economic/policy question; no profit/promotion claim. |
| Custom minus simple pooled skill >=0.005 for every paired seed, with median across seeds of per-fold differences >0 in every fold | Evidence favoring the custom representation in this fixed diagnostic. Claim useful transfer only if custom also satisfies the previous row; relative superiority can occur while both fail. |
| Neither family meets the transfer rule | NO-GO for carrying either tested supervised recipe forward on a forecast-strength claim. Do not launch 2M PPO, more layers or entropy tuning automatically. |

The thresholds are prospective engineering progression criteria, not p-values or a profitability guarantee. The three folds share fit history and long/short labels are coupled. Shuffled controls are finite sanity checks, not exhaustive null-distribution estimates. Readout includes history-tree real/shuffled results; if the shuffled tree's pooled two-side outer skill is >=0.01, flag inconclusive null discrimination and withhold any forecast-lead designation. No bootstrap confidence claim is planned.

## 7. Implementation and prelaunch integrity gate

Pin this protocol, new runner/tests, exact ordered feature list, runtime, source dependency closure, TRAIN byte hash, array memberships, transform state, label references and model schema before training. Existing source pins are in [source_pins.json](source_pins.json); inherited data hashes are references only until fresh preflight checks them. Verify v4.63 completion/artifact hashes before loading its NPZ label arrays. No saved estimator needs deserialization to design or run this new study.

Required tests: literal delayed price/fee/funding labels; exact index counts and purge; future-prefix causality; shared fit-only transforms and time tail; 2D extractor adapter and zero recurrent reset; matching RNG/batches across arms; signal/null generation independence; fixed endpoint and resume budget; forbidden path denied before open; tamper rejection; correct fold-weighted metrics and decision thresholds including negative-but-relative-better cases. Post-fit verify reload predictions, model/normalizer pairing, all cell counts/endpoints and literal metrics from saved arrays with fitting disabled.

Independent review of the implemented runner/tests and a successful no-fit preflight are still required. Protocol review is not runner approval. If passed, the single bounded run above is the candidate to launch; do not add unregistered cells. Protected outcomes, production code, collector state and old failed gates remain untouched.

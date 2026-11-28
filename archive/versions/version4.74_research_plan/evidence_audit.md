# Research evidence audit and decision boundaries

Prepared 2026-10-07, Asia/Colombo. Read-only review of existing reports, protocols, review receipts and selected source definitions. No model fitting, estimator deserialization, inference, protected-outcome access, collector action or production change was performed. This document is the only file written by this audit.

The research has demonstrated several limited predictive effects and several real diagnostic defects. It has not established a candidate with reproducible, executable, cost-adjusted out-of-sample value. The immediate need is to finish the specific missing review/control work and establish a finite learning gate. Another tree setting, neural layer or long market PPO run is not an automatic consequence of a negative result.

## Evidence strength and source limits

The principal sources are the reports/READMEs and frozen protocols in v4.15–18, v4.23–30 and v4.41–73; review records were searched across `versions`, `docs` and `scratch`. The v4.41 and v4.61 syntheses were checked against later receipts instead of being treated as current status. Selected v4.34/v4.37/v4.38 documents were also read to assess the unfinished learning-control work. This is a planning synthesis, not independent numerical replication of all those studies. Test counts and replay claims below are historical claims in the cited records unless explicitly described as freshly checked here.

One receipt was freshly checked: `version4.62_uncertainty_readiness/prior_review_resolution.md` matches its SHA256 in that version's `report_completion.json`: `04076a803b0fe3c7da7796e4ae8a314f69225dca46e1ea9b0f9d17fcb6947727`. This establishes that the retained closure receipt matches its recorded manifest, not that every assertion in it was independently repeated now.

Terminology must remain precise:

- A completed fit, exact model reload, literal accounting check, source/hash verification, and independent reviewer signoff are different evidence types.
- An independent reviewer checking saved arrays is not a new market replication or an upstream raw-feature causality audit.
- A favorable TRAIN result, or a favorable control rank within TRAIN, does not become confirmation because a protocol was written before that particular calculation.
- Most later PnL totals are sums of fixed-notional basis points, not compounded account returns. v4.15–18 native-environment portfolio percentages are different quantities and must not be combined with those sums.
- All-fold positivity/count requirements are engineering progression screens. Failure rejects a particular recipe under its rules; it does not prove the impossibility of positive expected return. Passing would not itself prove profitability.

## What the research actually tested

| Work | Observed result | Supported conclusion and limit |
|---|---|---|
| v4.15 current60 native-exit Ridge/Tree | Both negative in all three folds. Ridge −10.72/−9.20/−7.21%; Tree −13.48/−13.66/−12.32%. | Those fixed signals do not demonstrate net edge. They are not a direct test of recurrent PPO history. |
| v4.16 history/risk context | Current60, risk61, history300 and combined301 all fail; all real portfolio folds negative. | Four causal lag snapshots plus ATR/price did not rescue this recipe. This does not exhaust sequence modeling or observable state. |
| v4.17 frozen-signal cost/exit replays | Ridge without execution costs +1.68/+1.82/+3.11%; native result remains negative. Combined Tree has a losing fold even without those costs. Exit alternatives fail. | Costs materially consume weak edge, but do not alone explain every loss. Altered exits/costs also alter later portfolio paths. |
| v4.18 nested native-exit selection | Both real models and shuffles select HOLD in all outer folds. | The frozen threshold procedure cannot identify supported entries. Zero exposure is a null result, not learned profitability. |
| v4.23 cheaper-cost relabel/refit | All real model/fold matched-cost cases negative at 0x and 0.1x crossing. | Optimistic execution plus refitting does not solve the tested native-exit problem. Native exit pairs also change, so this is not a fixed-payoff fee subtraction. |
| v4.24 fixed horizons | All 18 real cases have negative MSE skill versus prior training mean; only 3 positive fee-only hurdles. | Removing native stops/trailing alone does not establish predictive value. Fee-only gross hurdles omit funding/crossing and feasible fills. |
| v4.25→26 training density | Stride4 introduced phase aliasing and extreme Ridge scaling. Corrected stride5 improves MSE 17/18 and fee hurdle 13/18, but all six screens fail. | Sampling was consequential; v4.25 is a preserved confounded diagnostic. More rows also change effective regularization and overlapping-label weight, not merely independent information. |
| v4.27 nested fixed-horizon selector | 13/18 real cases HOLD; all five trading cases lose. | Tested threshold filtering fails; its original close[t] target was not aligned with delayed execution. |
| v4.28–29 breakout/volume and attribution | Pooled +4.43 bps/trade at 1bp crossing, −3.57 at 5bps; two losing folds; positive sign disappears without largest winner. Volume ablation produces identical executed trades. | A low-cost, concentrated observation; no independent positive volume component or robust candidate. |
| v4.30 funding timing (v4.32 context) | Pooled +17.38/+9.37 bps/trade at 1/5bps crossing, 95 trades; first fold loses, robustness/gate fails. | Keep a separate unconfirmed lead; most net value is price movement, not funding receipts. Its September reservation is not free data for another hypothesis. |
| v4.41 synthesis | Optimizer coverage incomplete; target/execution mismatch prioritized. | Historical review does not establish one cause of all PPO losses. Its unfinished v4.34 warning remains valid. |
| v4.42 target alignment | 216 fixed-budget fits; both original/common-purge and aligned recipes fail all six screens. Two positive aligned cases have only 3 and 7 trades. | Closes this specific diagnostic mismatch. Does not establish an original PPO bug or justify reusing the failed folds for threshold rescue. |
| v4.43 L2 preparation | Original first-four-day quality gate becomes mathematically unreachable; no eligible market fit. | Data-quality failure, not a model-performance result. More elapsed time cannot repair a frozen-window failure. |
| v4.44 forecast attribution | Aligned: 16/18 positive correlations, only 1/18 beats prior-mean MSE, 15/18 positive gross, 0/18 positive stress net. | Some association exists, but amplitude/weak covariance and costs matter. These are descriptive decompositions, not proof of a scaling defect. |
| v4.45 short L2 comparison | Eight exploratory fits on 88/131 training rows; all real arms negative, augmented MSE worse. None of 32 scored intervals could pay the stated costs even with future-known direction. | This exact tiny 15m sample is economically infeasible and has severe feature extrapolation. It does not rule out L2 or all 15m opportunities. |
| v4.46 preflight | Historical prefixes do contain fee-covering future-known opportunities; tiny captured prefixes have poor support for slow features. | The v4.45 zero-opportunity ceiling is sample-specific. Retrospective opportunity is not a feasible predictor or a power calculation. |
| v4.47–48 feature bound | Post-scaler ±5 bound slightly improves pooled Ridge MSE at all horizons; every economic screen still fails. | This one extrapolation remedy is closed. It is not a tree-depth, tree-L2 or PPO VecNormalize intervention. |
| v4.49–50 funding target | Audit avoids redundant affine Ridge net refits. Added funding forecast worsens funding MSE versus zero at all horizons; all economic screens fail. | Target algebra matters; changing a label can merely re-express the same model. Gating improvements must not be attributed to new information. |
| v4.51–52 causal funding inputs | Delayed settled-rate/age improves errors versus prior Ridge but still worse than zero funding and mean gross controls; all screens fail. | Limited incremental improvement, without usable net signal. Publication delay and funding mark conventions remain assumptions. |
| v4.53 nonlinear funding inputs | Tree62 funding MSE ~51–53% below zero; gross MSE still worse than training mean. All screens fail. Sparse Tree60 1h/4h pockets positive. | A real prediction-metric improvement worth retaining, not demonstrated directional price edge or a funding-input trading benefit. |
| v4.54–55 robustness/matched controls | Tree60 1h/4h survive one-winner/month/fold removal but fail top-five removal. Joint timing/direction ranks 0.75%/0.55%; direction-only 6.40%/7.35%. | Stronger than some generic exposures, weaker direction-specific evidence. Conditional ranks are not calibrated p-values; both stronger-lead screens fail. |
| v4.56–57 frozen development transfer | Six multioutput candidate fits; one previously consumed validation evaluation. Both candidates lose before costs; 41/34 trades; all promotion screens fail. | Concrete rejection of these frozen transfer candidates. Costs alone cannot explain their losses. Validation is consumed development, not a fresh confirmation set. |
| v4.58–59 attribution/reliability | Selected price direction/net magnitudes unreliable; high-score bins not consistently better. Extreme positive bins sparse or fold-specific; marginal support lacks a broad range explosion. | Weak score reliability and temporal instability supported for this recipe. Joint/conditional shift still possible; sign reversal and best-bin selection untested and unjustified. |
| v4.60 fixed recent history | One 365-day window, 18 multioutput fits; 1h all HOLD, 4h one active losing fold; gross MSE worsens. | Reject this specific recency intervention. It does not reject all adaptation or prove absence of drift. |
| v4.61–62 checkpoint/calibration readiness | Existing selected trades insufficient for frozen uncertainty calibration in every fold; largest calibration sample 29 trades on 6 days. | Do not build a selected-trade confidence filter from this evidence or replace selected-population support with dense opportunity counts. |
| v4.63 direct-net mean versus q10 | 24 scalar fits. q10 pinball improves ~9.7–16.1%, but every raw q10 already negative and downside policy all HOLD. Mean arms lose; zero crossing does not rescue them. | Features contain limited downside information; the deliberately conservative positive-q10 trading rule fails. This is not a conditional coverage guarantee. |
| v4.64 trade activity | Four added features; 24 scalar estimators. 1h losses shrink slightly, 4h worsens; both screens fail. Shuffles can have lower MSE while still losing. | Extra activity information does not establish net value; current60 already includes volume/flow indicators. Lower MSE is not sufficient economic skill. |
| v4.65 chronological mean calibration | No new trees, 12 scalar calibrators. Corrected 4h +1,236.77 stress bps, 63/1/18 trades; 1h negative. Both gates fail. | Prior-data shrinkage improves error and removes many losing trades. The positive 4h subset has weak temporal support. |
| v4.66–67 robustness/thinning | Corrected4h exceeds 96.35% of count/month/direction-matched random subsets; top-five removal still negative. | Descriptive support beyond indiscriminate thinning under that reference family; not independent confirmation or permission to waive failed count gates. |
| v4.68 economic reward integration | Actual production env/network synthetic paths, reward→normalization→GAE→loss→Adam checks reconcile. Actor/critic/extractor move. | Narrows mechanical bug hypotheses on tested paths; not full learning, raw ledger verification, GPU equivalence, or completion of v4.34 clone ablations. |
| v4.69 readiness | No inspected eligible independent interval/candidate. TRAIN/validation consumed; reserved test prerequisites fail. | Confirmation is a scientific objective, not a currently runnable next evaluation. New archive files covering old periods do not create independence. |
| v4.70 same-exposure netting | Large modeled turnover savings; original stress arms still negative. Calibrated4h positive but only 26/1/7 episodes; all gates fail. | Correctly charging quantity changes matters for a persistent-exposure benchmark. PPO already retains positions; this is not a discovered PPO churn bug. |
| v4.71 state-aware continuation | Calibrated4h stress result falls to −1,773.11 bps; one short episode lasts 932h. All screens fail. | New exposure decisions cause deterioration; small cost savings cannot offset adverse price exposure. Do not select a hindsight holding cap. |
| v4.72 continuation attribution | Calibrated4h selected continuation predicted +9.325 versus realized −5.576 bps/interval; rebate approximation MAE ~0.072 vs forecast MAE ~86.0. | Forecast-realization mismatch dwarfs this arithmetic approximation, but MAE is not a causal fraction and selected mean mismatch is not proven conditional bias. |
| v4.73 frozen fit/generalization | All 12 direct-net mean trees have positive apparent training skill and negative calibration/outer skill. Pooled train +7.252%/+12.385%; outer −3.206%/−6.427% for 1h/4h. | Consistent failure of MSE transfer for this saved tree recipe. Cannot separate overfit, sampling, nonstationarity or weak signal; cannot identify neural depth/capacity. |

Sources for each row are the corresponding version's README or report; v4.15–18 additionally have `completion_review.md`, v4.26 has `full_comparison.md`, v4.42/54/59/67 have registered reports, and v4.50/52/53 have `paired_results.md`. v4.41's cross-study costs and v4.30–32 context were retained with their original scope rather than recomputed.

## Causes: what is narrowed, what remains possible

**Supported components of the failure:** weak and unstable forecast magnitudes; small gross gains relative to fees; sparsity and temporal concentration after selection; failed development transfer; state-dependent continuation errors; and insufficient novel evidence after repeated research on the same history. None needs a broken optimizer to occur.

**Real defects must be scoped to their origin:** v4.25 phase aliasing, v4.42 supervised target/execution alignment, L2 time/quality problems and new diagnostic serialization/ordering/adapter issues were addressed in their own experiments. They do not jointly prove the original PPO's root cause. v4.70 separate-trial turnover is a benchmark design choice, while the PPO environment preserves open positions.

**Still possible, not established:** unhelpful feature information for the desired action horizon; conditional/regime shift; finite-sample overfitting; loss/economic-decision mismatch; poor early PPO learning or confidence; inadequate learning budget; optimizer sensitivity and clipping/critic interactions; missed edge from a genuinely distinct information source; execution-model error. The current records do not justify ranking all of these numerically.

**Not supported conclusions:** “there is no signal,” “costs explain everything,” “the reward is definitely wrong,” “the network cannot fit,” “more layers will fix it,” “all optimizer questions are finished,” or “the project is profitable after calibration.” v4.73 uses trees, whose long/short targets are mechanically related; twelve estimators are not twelve independent market experiments. Training memberships overlap across folds; 4h stride5 labels overlap, 1h stride5 labels do not. Later stages use stride h and differ in regimes/variance.

## Review debt ledger

Review debt is a deliverable with an owner, attempted/completed state, evidence paths and scope; a test log cannot close it. Failure due service capacity must remain pending and be retried. The audit itself did not perform the outstanding reviews.

### Superseded pending notes: do not count these twice

| Historical note | Closure evidence | Exactly what is closed |
|---|---|---|
| v4.57–60 `independent_postrun_review:false`; v4.61 backlog | v4.62 `prior_review_resolution.md`, reviewer `/root/pending_research_review`; freshly checked receipt hash above | Scoped saved-artifact/code review: 61 registered hashes, 15 direct pins, v4.57 actions/ledger, v4.58 selected metrics, v4.59 bins, v4.60 18 saved-stage memberships/thresholds/actions. No actionable finding. |
| v4.62 own review pending | v4.63 `review.md`, paragraph beginning “The same reviewer completed…” | Four tests, membership/timestamp/prediction/action-based reconstruction, three artifact hashes. No full raw-data pins, payoff inspection, deserialization or upstream feature audit. |
| v4.52 `progress.md` says review pending | v4.52 final README and completed review record | Pre-run ordering correction reviewed before fits; post-run saved error/accounting/report reconciliation recorded. Preparation status is stale. |
| v4.65 initial usage-limit failure | v4.65 `pending_review.json` status `completed_post_run`, `review.md`, final README | Retried post-run review of code, chronology, coefficients/actions, both costs and reporting. Not an independent full-suite/whole-ancestry/raw-feature audit. |
| v4.72 post-run usage interruption | v4.72 `review.md`, “Post-run retry and completed numerical review” | Retried 12 cells, four pools, 24 delta partitions/eight pools, three output hashes/58 pins and seven tests; final prose reviewed. Not a learning or upstream provenance replay. |

v4.73 `next_study_boundary.md` states v4.60's README still records an unavailable reviewer. The README does retain that historical wording, but the later v4.62 receipt exists and is manifest-matched. Therefore it is misleading to infer current v4.60 scoped-review debt from that sentence. Preserve pinned history; put the superseding status in the central ledger.

### Known open groups in the inspected records

| Group | Versions and direct evidence | Finite review assignment and dependency |
|---|---|---|
| R1 native-exit research | v4.17 `completion_review.md` says reviewer could not finish; v4.18 same file says unavailable | One combined review packet: exact native reproduction, cost/exit counterfactual separation, inner-only selection/purge, all portfolio and HOLD results, claims. No closure receipt found. Block “independently reviewed” claims and decisions relying on these exact causal claims; does not block unrelated synthetic learning work. |
| R2 early execution collection | v4.19 depth-recorder README and v4.20 microstructure README explicitly disclaim review after usage-limit failures | One combined recorder/timing-quality packet, distinguishing subsequent v4.21/v4.36 corrections from retrospective review of these old outputs. Block relying on early measurements as calibrated historical fills. No closure receipt found. |
| R3 fixed-horizon final review | v4.24 README reports delivered pre-launch no-blocking review, final agent turn usage-limited, and completed independent arithmetic/topology checks | Recover original requested final scope/log or retry a scoped final review. Do not erase genuine pre-run review or call arithmetic absent; do not call the interrupted final reviewer turn successful. Whether any requested scope remains requires explicit resolution, not inference. |
| R4 selector and rule research | v4.27 `completion_review.json` unavailable; v4.28/29/30 completion JSON false and READMEs explicitly no independent agent review | One packet with four named sub-reviews: selector, breakout, trade attribution, funding timing. Review controls, label clocks, boundaries, costs, concentration and September gate. A later hash inventory is not their peer review. No closure receipts found. |
| R5 saved forecast attribution | v4.44 README explicitly says numerical checks are not independent peer review | One saved-array/report review if this attribution is used as an independently reviewed premise. This is a disclosed scope gap, not evidence that a promised reviewer failed. |

Other scope notes: v4.15/16, v4.23 and corrected v4.26 record independent review, so a absent `review.md` filename is not enough to declare debt. v4.25 is intentionally confounded and superseded; review its diagnosis through R3/corrected-density provenance if needed, not rerun the failed comparison. Design-only v4.41/47/49/51 and summaries are not all independent-run review obligations. Later v4.63–73 review receipts exist; their stated upstream/raw-data/whole-runtime exclusions remain limits, not silently completed coverage.

The known explicit unresolved or interrupted-review set is thus **v4.17–20, v4.24's final scope, v4.27–30**. **v4.44** is a disclosed additional independent-review gap. **v4.57–60 are not currently open within their documented scoped review.** This search is not a guarantee that no older pre-v4.15 or out-of-workspace conversation contains another request. Resolve such requests in the ledger when discovered.

Each packet should end with source/output hashes, literal checks performed, excluded checks, findings and disposition. Batch related artifacts to avoid repeated onboarding, but issue separate named closure statuses. Retry service-interrupted reviews on resumed capacity; leave pending otherwise. Do not advance a dependent market claim by relabeling tests as review. Synthetic studies may continue while independent market-review packets are pending because they do not depend on their economic conclusions.

## Ordered decision tree, not a parameter ladder

### 1. First work package: ledger, review retries and a bounded synthetic learning gate

1. Publish the data-use and review ledger, including the superseded closures above. Retry R1–R4 and address R5 as an explicit scope decision. Preserve the old immutable reports; append closure receipts. No new market fit is needed.
2. Complete the genuinely unexecuted `version4.34_gradient_attribution/protocol.md` scope or explicitly register a justified equivalent. The similarly named completed synthetic study, v4.39 shared-critic intervention, v4.40 Adam-memory reset and v4.68 integration test do not implement its exact full-loss/no-clipping/actor-plus-entropy clone comparison.
3. The original v4.34 budget is finite: six saved pairs; one 512-transition synthetic rollout each; four recurrent minibatches in each of two modes; three one-step counterfactuals using the same cloned Adam state. That is 3,072 rollout transitions, 48 minibatch/mode cells and 144 discarded cloned steps. No optimizer changes to original checkpoints, market rows or new long training. Record actor probability changes and actual parameter movement; gradient norm differences alone are insufficient.
4. Register one immediate-cue learning comparison that asks whether the actual sampled PPO policy acquires useful confidence, beyond a correct argmax. Prior v4.37 direct-label discrimination was 97.41%/88.59% for the custom actor, but confidence stayed below its gate and PPO response remained near uniform. This warrants a learning gate; it does not establish missing capacity.
5. Before that run, freeze exact synthetic signal/null generators, at least the existing two seeds, custom/flat matched controls, initialization/normalization, evaluation streams, scheduled checkpoint times, success criteria and numeric maximum training budget. State the total as arms × seeds × transitions, not “train until it learns.” Any direct-label comparison must disclose its different objective. Do not choose the maximum or checkpoints after seeing a favorable trace. The root plan must supply the numeric ceiling before this becomes a runnable protocol.

**Stop conditions:** a correctness failure halts the affected path, requires a minimal reproducing regression, repair and review before resuming. If the finite immediate-cue gate fails, no full market PPO training: attribute the observed failure under the same artifacts and permit only an explicitly justified isolated correction/comparison. Do not cycle through LR, depth, dropout, clipping and budget until something passes. If the gate passes, that clears only this learning prerequisite and opens the economic gate below. Synthetic success is never a profitability claim.

### 2. Economic/predictive gate before further market fits

Require a coherent candidate identity: exact feature order and causal availability, target/action/exit clock, training/calibration/scoring memberships and purge, loss, cost/funding assumptions, entry versus continuation semantics, state reset, sizing and realistic execution limits. Use one objective to decide the experiment; do not mix new features, new horizon, new loss and deeper network in a claimed capacity comparison.

Existing fee assumptions are taker5 plus crossing1/5 bps per leg and historical funding for these supervised studies. Actual maker fills are unverified. The old production PPO recipe has different preserved fee settings; any future market PPO comparison must declare its intended cost contract and apply it to all matched arms, rather than compare across mismatched recipes. Reward correctness and executable prices are separate questions.

Require all-opportunity prior-mean/constant and HOLD controls, matched real/shuffle sanity controls where relevant, both cost cases, and all periods. Use independent explicit-order/cash identities when persistent positions are involved. Report economic support as episodes and calendar coverage as appropriate; many intervals in one persistent trade do not create independent trades. Sample adequacy and dependence-aware uncertainty require an explicit effect/risk question, not just the old engineering count of20.

If current controls show the chosen interval has no possible net opportunity, or support/causality fails, stop before fitting. If a chosen predictor beats a weaker model but not a fixed prior-mean control, or only reduces activity to HOLD, report that without claiming usable edge. For a new market neural model, first compare the same economically aligned forecasting objective and held-later development evidence; only then ask whether sequential control via PPO adds something a fixed supervised policy cannot express.

### 3. Optional tree interaction-capacity branch

This is lower priority than the missing learning controls and scientific prerequisites. v4.73 makes it reasonable to ask whether apparent tree interactions transfer, but does not identify excessive model complexity. Current settings are already small/regularized: max_leaf_nodes7, max_iter100, min_samples_leaf64, l2_regularization10, learning_rate0.05, early_stoppingFalse, seed42 (v4.53 protocol; v4.63 imports that exact tree specification). v4.48's Ridge bound and v4.60's older G/F one-year window are not the same intervention.

A no-fit cadence/phase check on saved v4.73 predictions can first quantify whether the stride5 versus stride-h distinction changes the diagnosis. Freeze one feasible matching/thinning rule before computing summaries; preserve every side/horizon/fold and publish support. This cannot remove chronological regime differences or convert fitted observations into held-out data. It must not turn into a search for the phase with best MSE.

If a tree branch is then selected, one defensible mechanistic hypothesis is **additive boosted stumps versus the existing seven-leaf model**: max_leaf_nodes2 changes the permitted within-tree interactions, all other parameters/data/targets held fixed. It is an example of a single interpretable intervention, not a claimed optimal setting or instruction to start fitting now. A finite budget would be 12 real scalar estimators across two sides/two horizons/three folds, plus at most12 matched shuffled-label sanity estimators if registered; reuse verified frozen baselines and train-mean constants. Zero capacity/seed/window/threshold sweep, zero automatic follow-up after failure.

Freeze forecast transfer endpoints and economic progression criteria before the run. Report apparent fit, later calibration and later outer skill, not just lower training loss; all cells, both costs, activity and concentration remain visible. Better later MSE with all-HOLD or unsupported selected episodes is only a forecasting result. A failure closes this comparison. A positive reused-TRAIN outcome can justify a separate confirmation proposal only; it cannot rehabilitate v4.57 or v4.65's failed gates.

### 4. Out-of-sample eligibility and final stopping boundary

The last metadata-only inventory is v4.69, not a fresh inventory in this audit:

| Data | Recorded coverage | Permitted inference now |
|---|---|---|
| v4.11 TRAIN, 132,938 rows | 2020-01-27–2023-11-11 | Repeated development only. New splits are not independent of past hypothesis selection. |
| Validation, 43,187 rows | 2023-12-13–2025-03-06 | Consumed PPO/research development; v4.57 already used it for this transfer branch. No retune/retry selection loop. |
| Reserved test, 49,140 rows | 2025-04-07–2026-09-01 | Scientific prerequisites not satisfied; no performance opening now. Access history still needs audit before a qualified one-time study. |
| September reservation | 2026-09-02–2026-09-28 | Separate failed-gate funding hypothesis reservation; not reassigned here. |
| October L2 prepared capture | 2026-10-02–2026-10-04 | Already explored; original quality gate failed. Not fresh confirmation. |

Raw warmup prices overlapping a reserved calendar period have been fetched in prior L2 work; this differs from opening saved protected labels or evaluating a model, and must be disclosed accurately. New downloads, different features and archive packaging do not create new outcome independence. Metadata presence is not proof that nobody has inspected a period.

Before any confirmation, require: candidate passes its own unchanged development screen; complete frozen fit/calibration recipe and model/schema hashes; verified data eligibility/access ledger; exact calendar endpoint and scoring opportunities; effect/risk-derived support expectations; fixed dependence-aware uncertainty and multiple-candidate treatment; specified costs/fills/risk outputs; and one evaluation/report budget. Keep warmup/embargo separate from scoring. Sparse, negative or inconclusive data still consume that registered period. Do not extend it until it wins or lower counts after seeing activity.

A separately declared prospective exploration of a new mechanism is possible in principle, but is not confirmation of a failed old recipe. No promise that a few more collection days suffice is justified. If no candidate or eligible adequate data meets the gates, stop market fitting/evaluation and record the specific evidence gap. Continue only the independent review/control work or a genuinely new, fully justified study; do not manufacture a new experiment merely to keep a ladder moving.

## Completion statement for this audit

The evidence synthesis and review-debt inventory are complete at the documentary scope above. Outstanding reviews remain outstanding unless a named later receipt closes their stated scope. No market strategy is promoted; the profitable-model objective remains unresolved. No protected outcomes, new training run, live order or collector restart is needed to finish this document.

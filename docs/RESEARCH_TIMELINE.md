# Research timeline, changes and decisions

This timeline explains the evolution of the work, rather than presenting a sequence of increasingly profitable models. The selected records contain dated milestones from **19 September to 17 November 2026**, plus earlier undated version records. Public packaging occurred on **28 November 2026**. Exact start/end dates are not invented for undated stages. Dates inside market datasets are not research execution dates.

Use the [version catalogue](VERSION_CATALOG.md) for the original stage documents. The archive retains proposals, incidents and historical next-step text, with five approval passages translated into English; those are not the current queue. [Current conclusions](CONCLUSIONS.md) take precedence when interpreting the final state.

## Early development — v1 through v3, exact dates not established here

**Question:** Can a recurrent trading agent learn useful behavior from market observations and shaped incentives?

The early sequence explored continuous actions and reward shaping. The v3 changelog records a time-in-profit reward introduced in v2.9, an accidentally removed directional-balance penalty and resulting one-direction exposure. v3 restored the penalty and attempted to control the exploit.

**What changed:** Reward incentives and directional behavior constraints were repeatedly adjusted. These are legacy implementation/design records, not accepted evidence of profitable execution. Strong intermediate language in old changelogs is preserved as historical wording, not endorsed as a final conclusion.

**Lesson carried forward:** Improving shaped reward or producing a preferred action distribution does not establish positive account equity after friction. The later v4 reset explicitly addressed that distinction. [v3 original changelog](../archive/versions/version3.0/changelog.md).

## v4.0 reset — simplify the decision task and tie reward to equity

**Question:** Were reward incentives encouraging behavior disconnected from net account returns?

**What changed:** The recorded reset removed multiple shaped bonuses/penalties, moved from four continuous action dimensions to three discrete actions, fixed sizing and ATR stop/target rules, and used log equity change as the central reward. Execution and hold-enforcement corrections were documented alongside the reset.

**Outcome and limit:** This made the economic objective more explicit. It did not establish a profitable strategy, and later studies still had to test learning and cost-adjusted market performance. The changelog's audit of earlier checkpoints is a historical finding, not a fresh test performed for this release. [v4.0 changes](../archive/versions/version4.0/changelog.md).

## 19 September 2026 — v4.4 feature audit and scaling repairs

**Question:** Did feature construction distort the information supplied to the policy?

**What changed:** The dated changelog documents a broad feature audit. Changes included log-transforming volume ratio before standardization, using different rolling windows for different candle resolutions, handling scaling/clipping more carefully, and preserving meaningful trend direction instead of removing it through mean centering. Subsequent addenda and the original feature source give the implementation detail.

**Outcome and limit:** These are concrete representation corrections. Neither corrected scaling nor a cleaner feature matrix proves that the inputs contain a tradable signal. Later diagnostics continued to measure feature saturation and economic usefulness. [v4.4 changelog](../archive/versions/version4.4/changelog.md) · [original feature engineering](../archive/feature_engineering.py).

## Before the 7 October synthesis — data, funding, execution and targeted experiments

The numbered sequence through v4.73 covers multiple distinct lines of work. Exact execution dates are in individual records where available; this section does not assign one date to every version.

**Data/accounting changes:** v4.10 documents the rebuilt candle data pipeline. v4.11 retains chronological boundaries while adding execution-only historical funding event, rate and mark-price fields. Those fields support cashflow accounting rather than automatically expanding the market feature vector. Its implementation record describes 7,306 settlements and source verification; that is historical data coverage, not the project's research duration.

**Controlled comparisons:** The catalogue includes entropy, masking, critic weight, dropout, target/execution alignment, costs, horizons, density, entry selection, funding, calibration and continuation-state studies. Other stages examine reward/GAE/Adam behavior and generated positive controls. These versions contain designs, implementations, completed experiments and incidents; a version number is not a successful scientific result.

**Decision carried forward:** The later consolidated review did not find a qualifying candidate or one universal remaining arithmetic defect. It separated actual code corrections from proposed learning explanations and economic evidence. [v4.10 implementation](../archive/versions/version4.10/implementation.md) · [v4.11 implementation](../archive/versions/version4.11/implementation.md) · [full catalogue](VERSION_CATALOG.md).

## 7–8 October 2026 — v4.74/v4.75 evidence and access consolidation

**Question:** Which conclusions were supported, which work was already completed, and which data could legitimately be used next?

**What changed:** The 7 October synthesis reconciled RL, data/execution and experiment/review evidence. The access work formalized purpose-based dataset permissions and review closure. Consumed validation remained development-only; reserved outcomes retained their gates.

**Outcome:** No accepted candidate met promotion requirements. The synthesis explicitly rejected the idea that one demonstrated fix would make the model profitable. It cited 374 previously passing tests as software evidence, not profit evidence. That is a historical count and is separate from this public package's tests. [v4.74 synthesis](../archive/versions/version4.74_research_plan/README.md) · [v4.75 review closure](../archive/versions/version4.75_research_access/review_closure.md).

## By 13 October 2026 — v4.76–v4.100 learning and market-transfer synthesis

**Question:** Can the learning systems acquire a supplied signal, and does that ability transfer to real financial inputs?

The sequence includes frozen-gradient completion, synthetic economic controls, delayed execution/entry studies, entropy/actor work, supervised neural transfer and tree-capacity comparisons.

**Outcome:** The 13 October synthesis reports that generated positive controls were learnable, while all 18 real neural fold/seed comparisons failed to beat the fixed fit-mean forecast reference on later TRAIN periods. Reducing tree capacity also failed the registered forecast/economic gates. Cost changes and reduced activity had not produced a robust promoted candidate.

**Decision:** Close that feature/target/capacity tuning branch. A bounded information-source feasibility audit was selected rather than another generic optimizer sweep. This did not prove every feature set uninformative or isolate PPO as the cause of all losses. [v4.100 synthesis and evidence matrix](../archive/versions/version4.100_research_synthesis/README.md).

## 14 October 2026 — v4.106 objective reset

**What changed:** User direction explicitly returned scope to improving the existing BTCUSDT RL model. Standalone strategy exploration was not to displace that objective. The document clarified that research variants were not all incorporated into the root model.

**Outcome:** This was a scope/queue correction, not a new result. Completed reward, entropy, optimizer and accounting work was retained rather than reopened without a changed hypothesis. [Original scope correction](../archive/versions/version4.106_rl_objective_reset/README.md).

## Mid-to-late October — v4.107–v4.186 representation, matched learning and recovery

**Questions:** Do richer daily inputs, explicit risk/account state or different feature frontends change learning? Can CLOSE behavior be tested separately from entry selection?

**What changed:** The sequence separates hypothesis design, readiness, fitting, saved readout and recovery. It includes daily representation/EMA work, risk-state and policy-fitting comparisons, matched simple/custom PPO, recurrent-state sensitivity and frontend comparisons, followed by bounded CLOSE-learning work.

**Operational detail:** Interrupted/invalid stages are preserved. For example, v4.131 records a normalizer-serialization identity failure after all twelve fits; that stage alone could not support a scientific comparison. Later recovery stages have their own reports. Memory admission, worker exits, fixed budgets and artifact identities are recorded separately from scientific outcomes. The version catalogue keeps these changes visible instead of treating every launch note as a completed run.

**Interpretation:** Later syntheses retain synthetic learning findings and market failures separately. They do not turn a resource recovery into evidence of profitable trading. See the [v4.131 incident](../archive/versions/version4.131_matched_ppo_execution/incident_report.md), [v4.153 priority report](../archive/versions/version4.153_market_baseline_priority/report.md), [v4.186 ledger](../archive/versions/version4.186_resource_admission_recovery/progress.md), and the [complete version index](VERSION_CATALOG.md) for each intervening change and readout.

## 28–29 October and subsequent named studies — economic premises and reward alignment

**What changed:** Named studies replaced the long numbered sequence for several tasks. The 28 October strategy synthesis and 29 October objective/alignment work distinguish net economic value from generic prediction accuracy. Other named records cover CLOSE decisions, carry feasibility/participation and open-interest source quality; their individual protocols and final decisions remain in the catalogue.

**Outcome:** These records did not establish an execution-ready profitable candidate. Source-quality failures, negative market screens and generated controls remain different categories of evidence. Historical conditional proposals in those reports are not automatic authorizations or the current queue. [Named-study index](VERSION_CATALOG.md#named-research-studies).

## 1 November 2026 — reward-alignment final readout

**Question:** Does changing discount alignment consistently improve the registered economic outcome?

**Scope:** Six fresh native-CUDA fits at 1,048,576 transitions each; 72 unique policy streams, repeated streams and HOLD references. The ledger records 1,824 mandate passes and saved accounting identities.

**Outcome:** `NO_CONSISTENT_DISCOUNT_IMPROVEMENT`. Primary saved verification passed. The scoped result does not justify a production gamma change or an automatic longer run. The protocol's completed review status is retained; this release does not invent a new independent review. [Final report](../archive/research/reward_alignment_execution/final_readout/report.md).

## Early November through 8 November — recent history, daily history and temporal resolution

**What changed:** Separate comparisons exposed recent observation history, then 28 completed daily candles, then the 672 hourly candles inside the same days. The quarter-hour comparison tested finer detail over exactly the same completed calendar window. Keeping data age aligned helped distinguish extra resolution from fresher information.

**Outcomes:** The eight-hour comparison completed six fits and 36 negative-net streams. The daily comparison's 7 November readout completed six fits and 36 streams with `NO_CONSISTENT_IMPROVEMENT`. The hourly study completed on 8 November: seeds 42 and 44 improved while seed 43 deteriorated in aggregate. The subsequent matched hourly/15-minute study also failed its consistency gate.

**Decision:** Retain the reference and separate seed-specific improvements from accepted evidence. The chronology preserves preparation, interruption and final readout as different stages. [Recent-history report](../archive/research/ppo_history_comparison/final_readout.md) · [daily](../archive/research/ppo_calendar_history/final_readout.md) · [hourly](../archive/research/ppo_hourly_detail/final_readout.md) · [15-minute](../archive/research/ppo_quarter_hour_detail/comparison_readout.md).

## 8–10 November sequence — synthetic candle learning and market generalization

**Synthetic branch:** Generated candle-order studies examined participation boundaries, loss interference and protected direction learning. Later fresh-episode confirmation passed all 35 profitable and 37 WAIT groups for every protected actor. The source reports do not all carry exact timestamps, so their internal ordering is retained without inventing per-stage dates. These controls tested specified learning mechanisms, not market alpha. [Fresh confirmation](../archive/research/ppo_candle_pattern/fresh_protected/report.md).

**Market branch:** The BTC/ETH/SOL study launched on 9 November and completed its report on 10 November. Nine policies each reached 1,048,576 transitions; all 54 streams lost. Neither altcoin consistently improved on BTC. [Matched result](../archive/research/ppo_eth_sol/final_readout/report.md).

**Operational change:** On 9 November the user removed automatic cooling breaks. Subsequent work uses continuous execution within the applicable fixed budget. This was an operating preference change, not a model improvement.

## 10 November onward — recurrent Double DQN and native decision diagnostics

**Synthetic comparison:** Three seeds each completed 327,680 transitions and 4,065 updates. All learned the profitable direction on 29/29 groups, but only seed 43 passed the complete WAIT/economic gate. Seed 44 overvalued losing choices even on seen inputs. Frozen settlement and boundary readouts narrowed explanations without resolving the training-time cause. The failed three-seed synthetic gate remained failed.

**BTC change:** The user selected a separate three-seed BTC study. Recurrent replay and Double DQN targets replaced PPO's policy-gradient recipe, while retaining matched observation/execution context. It used 1,000,000 transitions per seed versus 1,048,576 for the PPO controls, with final-only evaluation.

**BTC outcome:** All three fits and 18 streams completed; all 18 streams lost. `NO_CONSISTENT_IMPROVEMENT` remained the final classification. Relative improvement in selected cells was insufficient.

**Subsequent diagnostics:** Native WAIT margins, one-bar continuation and peer agreement were tested from saved policies/evidence. The exact rules failed their economic screens; no new profitable sequential policy was demonstrated. [Synthetic ledger](../archive/research/dqn_comparison/progress.md) · [BTC protocol](../archive/research/dqn_comparison/double_dqn/btc/README.md) · [completed BTC ledger](../archive/research/dqn_comparison/double_dqn/btc/progress.md).

## 16 November 2026 — feature usefulness beyond correlation

The descriptive fit review covered 45,581 rows and 60 market features, finding no missing/nonfinite market values or constant market columns. Nine of 1,770 pairs reached absolute Pearson correlation 0.90; none reached 0.95. Such correlations do not by themselves justify feature removal.

**New question:** Do feature associations improve direction or WAIT decisions economically?

**Scope:** 2,547 saved counterfactual entry rows joined to request-time features; selection on base block 1 and frozen later scoring. Daily-close log distance selected direction and weekday cosine selected WAIT.

**Outcome:** Each frozen rule passed 0/12 later economic screens. Exploratory CVD/MACD and RSI/weekday associations were recorded as exploratory, not promoted. Original WAIT states, nonlinear interactions and hourly tensors were outside this screen. [Feature/outcome report](../archive/research/dqn_comparison/double_dqn/btc/feature_outcomes/report.md).

## 17 November 2026 — joint-feature screen and eligible-WAIT coverage

**Joint change:** Three fixed alpha=100 Ridge models combined all 60 market features to predict isolated LONG/SHORT cash outcomes. Coefficients and scaling were frozen on base block 1 before scoring 1,677 later saved opportunities in 12 dependent cells.

**Joint outcome:** 1/12 cells passed; all stress cells lost. A verification tolerance correction resumed from unchanged saved coefficients without refitting or changing decisions. The exact additive predictor was closed. Independent review remains pending before promotion. [Joint report](../archive/research/dqn_comparison/double_dqn/btc/joint_cash_screen/report.md).

**Coverage change:** Entry-only labels could not characterize all eligible WAIT states. A frozen diagnostic sampled that omitted population, first requiring exact native parity on 342 original mandates.

**Coverage outcome:** Evaluated 8,197 WAIT samples and 2,547 entries. Both directions had negative mean in all nine stress cells; only one of 18 WAIT cells had a positive constant-side mean. Hindsight positive branches did not identify an observable executable strategy. Internal verification passed; independent review remains pending. [WAIT report](../archive/research/dqn_comparison/double_dqn/btc/eligible_wait_execution/report.md).

## 17 November 2026 — final source-feasibility decision

An options-expiry-conditioned reversal candidate was selected for source feasibility only. Six bounded primary-document requests could not establish full methods, pre-decision exposure construction and cost treatment. A related conference abstract did not supply enough information for replication.

**Final outcome:** `SOURCE_NOT_ESTABLISHED`. Stop before market-payload acquisition. Zero market-data requests, fits, replays or collector restarts occurred. The negative model gates remain unchanged; no new executable strategy is queued. Reopening requires accessible primary methods and a reproducible signal definition. [Final prerequisite report](../archive/research/options_expiry_feasibility/report.md).

## 28 November 2026 — public research release

**What changed:** A separate public repository was created with original source snapshots, versioned research documents, a consolidated timeline, transparent conclusions, source hashes, a saved-results chart and a generated-data PPO demonstration. The original repository remains private; its full history, datasets and model artifacts were not published.

**What did not become new evidence:** Packaging, code compilation, unit tests and synthetic smoke training do not rerun the old market studies or change their conclusions. No new market fit, protected-data access, collector restart or live-order integration was part of this release.

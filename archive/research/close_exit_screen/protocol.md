# Native CLOSE information screen — fixed design

2026-10-28. DESIGN COMPLETE; implementation and execution have not occurred. This is one research question, not a new training/recovery framework. No PPO model or production code is changed.

## Question and decision

Does the first observable post-entry price movement, expressed relative to position direction and protective levels, contain useful information for CLOSE now versus native continuation after costs?

The reviewed [v186 result](../../versions/version4.186_resource_admission_recovery/report.md) establishes supplied-cue learnability only. This hypothesis is unverified. A valid negative screen closes this exact age-one, small-state hypothesis; it does not reject every possible exit policy. A pass is grounds to design a sequential comparison, not proof of a profitable deployable model.

## Fixed population, chronology and economics

- Use the original custom seed42, ordinary entry actor, deterministic, base-cost schedule. Seed42 is the first registered seed, not the best result. The existing v141 evaluation job receipts identify indices006/010/014 as blocks1/2/3 with arm=false, cost=0, mode=0. Use all entry timestamps/directions in those three streams; do not rank trades by outcome. Existing summaries/ledgers remain historical evidence, never rewritten.
- Map local entry indices to the exact global intervals in [v174 data contract](../../versions/version4.174_evaluation_only_recovery/data_contract.py): [73325,93061), [93253,112989), [113181,132937). Fit the one exit predictor on block1 only; score it without refitting on blocks2 and3 separately. There is no calibration or tuning split because the threshold and parameters below are fixed. Each replay ends within its block; no outcome crosses a split. The original entry policy was fitted earlier, on [0,73133). These later blocks have been repeatedly consumed: all conclusions are development-only.
- Only the registry-approved version4.11 TRAIN payload and necessary pinned schema/source are proposed. No VAL, TEST, September, new live collection or old model inference. Saved entry schedules are experiment design inputs; their old prices, sizes and profits are not used as new native outcomes.
- Reconstruct each scheduled trade independently with 10,000 starting cash, actual native same-close entry, leverage3, margin8%, maker2bps/taker5bps, base spread/slippage, signed funding, original SL1.5/TP3 ATR-floor rules, trailing-freeze48, and the v176 correction shared by every branch. Use the v178 isolated CLOSE semantics. No parameter change or stress sweep.
- Resetting each trade intentionally removes sequential resizing/reentry effects. Trades may overlap in wall-clock time under corrected continuation; treat them as separate counterfactual samples, not an executable portfolio. Report per-trade means and dependence; never call summed independent trade profits account returns.

## One causal decision and target

Enter at close t. Apply the native transition to t+1, including stops/funding. If a position survives, decide at that close, before t+2. Age1 is chosen because it is the earliest new information after entry, not from results; no age search.

Trades stopped on the first next candle stay in whole-population outcome accounting identically for every rule. They have no CLOSE decision and are excluded only from predictor fitting. Any terminal/data-gap/liquidation event before the decision also remains recorded; it is not silently removed as an inconvenient trade.

From the identical age1 state, produce CLOSE-now and native-continue-to-exit outcomes. Continue means no discretionary management; original protection, funding, trailing and the block-end settlement remain active. Restore identical state for both branches, including cash, funding and active stops. Do not infer stop state from later exits. No hypothetical entry is introduced by early closing.

Target y = (full net PnL_CLOSE - full net PnL_CONTINUE)/10000. Both full outcomes include entry costs; common sunk costs cancel in y but remain in reported whole-trade net. Future rows create labels only. At true end-of-block there may be no alternative decision; record that as no eligible action rather than extending the block.

## Fixed observable features and single predictor

At decision time let D be held direction, P current raw close, Pprev prior raw close, E adjusted entry fill, SL/TP active native barriers, and A=max(current ATR,0.005*P). Validate finite positive prices and A; no filling from future rows.

Exactly four dimensionless features:

1. D*(P-Pprev)/A — last observed directional move.
2. D*(P-E)/A — current directional unrealized displacement, before a prospective exit fill.
3. D*(P-SL)/A — current signed stop distance.
4. D*(TP-P)/A — current signed target distance.

No extra timeframe, volume/order-book stream, future maximum excursion or eventual exit reason. Age is constant and omitted. These explanatory state features are for this screen only; they are not silently added to the PPO observations.

Fit one DecisionTreeRegressor(max_depth=2,min_samples_leaf=20,criterion='squared_error',random_state=42) on block1 eligible trades. Other library defaults must be recorded before fitting. No scaling is needed for the tree. Predict CLOSE iff predicted y>0; exact zero means continue. No depth/leaf/threshold/feature sweep, no post-result refit. This model is a deliberately small falsification screen, not a claim that a tree is the best exit learner.

Controls: always CLOSE at the eligible decision; always CONTINUE; and a fixed random-action control with CLOSE probability equal to the predictor's block1 CLOSE fraction. Use a deterministic SHA256 mapping of global entry index and direction (fixed salt 'close-screen-2026-10-28') to a uniform value for that control. It matches expected training frequency, not exact evaluation trade counts. No random-seed search or significance claim from one random control.

## Prespecified interpretation

These are conservative engineering screen thresholds, not a statistical power calculation:

- Fit needs >=100 eligible trades and >=20 in each direction. Each scored block needs >=50 total scheduled trades, >=30 eligible trades and >=10 eligible in each direction. The learned rule must choose >=10 CLOSE and >=10 CONTINUE decisions per scored block; otherwise return INSUFFICIENT_SUPPORT rather than retune.
- In BOTH blocks2 and3, the learned rule must have positive mean full-trade net PnL over the full scheduled population, and improve that mean over EACH blind rule and the fixed random control by more than0.01 account unit per scheduled trade. The0.01 is an arithmetic screen margin, not a meaningful return target or confidence interval.
- For BOTH scored blocks require maximum within-trade marked-equity drawdown <=1% and no greater than the never-close comparator. This is an independent-reset risk screen, NOT portfolio drawdown. Report fees, signed funding, exit count/timing, fraction of early unavoidable stops, paired deltas, direction and calendar-month breakdown, and trade count. Do not remove failed periods.
- Any unmet economic/risk criterion is NOT_SUPPORTED_FOR_THIS_SCREEN. Invalid branching, data access/timing or accounting gives INVALID; insufficient observations give INSUFFICIENT_SUPPORT. No threshold relaxation or new fit after observing either outcome.
- PASS supports this narrowly defined incremental management signal in consumed development data. It is not independent confirmation, proof that the current PPO can observe these same features, or a profitable sequential strategy. A later sequential design must address observation availability and changed exits/cooldown/entries separately; do not combine a risk-state feature change and CLOSE into one allegedly isolated treatment.

## Finite execution scope, only after implementation is reviewable

One selected entry population, three fixed periods, one predictor fit, two native outcomes per eligible trade. No loaded RL model, policy inference, new PPO fit, extra seeds or replay retries. Hard cap2,000,000 native transitions,4,096 scheduled trade entries and1GiB new artifacts, including failed attempts; stop INCOMPLETE rather than truncate/select trades or silently expand. Existing five-hour/twenty-minute cooling applies if needed; no arbitrary healthy-fit wall-time kill. Exact observed sizes and source/data identities must be checked before execution.

Implementation checks must be limited to causal feature prefix invariance, exact state restoration, native CLOSE/continue accounting, unavoidable first-bar stop inclusion, chronological boundaries and fixed predictor/control selection. Reuse v176/v178 already-tested mechanics. Use one saved-result check after execution; no new watcher, budget framework or repeated historical review.

## Novelty and next action

[v175](../../versions/version4.175_saved_trade_audit/report.md) already audited the chosen losses; [v17](../../versions/version4.17_cost_exit_audit/report.md) tested two fixed exits for frozen non-PPO signals; [v71](../../versions/version4.71_position_state/protocol.md) used fixed-horizon forecasts with approximate inventory utilities. This screen changes the target to a native, causally available post-entry decision. Those negative results remain opposing evidence. Small support, a weak cue or failure of this four-feature predictor are plausible outcomes, not reasons to add a search.

Next task: implement this isolated screen and the few listed correctness tests; no production edits. Priority High / Thinking High, because state restoration, timing and economic interpretation matter. Market replay and the one small predictor fit require a concrete execution decision after implementation; this design does not itself launch them. No further PPO training, seven-action expansion, new data collection or live orders.

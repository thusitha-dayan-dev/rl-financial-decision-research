# Next task: native post-entry exit information — design only

2026-10-28. v186 execution is complete and its saved classification is a learning pass; independent final saved-result verification passed. This design does not authorize market replay, model fitting or production changes.

## One question

Can already-observed deterioration in price movement, expressed relative to the held direction and current protective barriers, identify occupied positions for which CLOSE now improves net outcome over native continuation?

This is a candidate hypothesis, not an observed market fact. The generated test supplies the answer-bearing cue directly; it supplies no evidence that the candidate market cue exists. Previous failed forecast/continuation work is evidence against assuming success.

The proposed observable state is limited to past direction-adjusted price movement, current unrealized return, age and current distances to SL/TP. Values must come from the state immediately before the decision. Entry price and held direction define the coordinate system; active stops must be reconstructed from past events, never inferred from the eventual exit. No new external stream, latent future price or hindsight trade selection is allowed. This small state asks whether management information matters; it is not a broad new feature search. Exact features and lookback must be justified and frozen before any outcomes are generated, not selected from v186 synthetic performance.

## Minimum scientific design to resolve before implementation

1. **Entry population:** select one existing frozen entry schedule using an ex-ante rule independent of its profit ranking. Use the full selected schedule, both directions and all eligible trades. Never select only losers. Reconstruct positions under one shared corrected economic contract; these are fresh matched branches, not a claim to reproduce the old erroneous economics exactly.
2. **Decision timing:** choose one prespecified causally available occupied-state time per trade, before viewing alternative outcomes. Trades stopped before that time remain in complete-strategy accounting; they cannot be rescued retrospectively. Do not search multiple ages for a winner. If there is no defensible single schedule, reject this design rather than add an age sweep.
3. **Target:** matched native net outcome from CLOSE-now minus native continuation to its original protection/end boundary, with the same entry and state. Future prices construct the target only. Preserve entry costs and funding for full-trade PnL even where they cancel in the incremental target. Save active barriers and decision timestamp so this estimand is reviewable.
4. **Controls and predictor:** one fixed small model or rule, fit only on earlier development periods, against always-close, never-close and an action-frequency control. Predictor choice, regularization and decision threshold are fixed before scored evaluation; no model-family competition. Split by time, purge overlapping outcome intervals and report trade/time dependence. Avoid aggregating repeated seeds or adjacent states as independent market evidence.
5. **Adoption criterion:** require a prespecified positive incremental advantage over the appropriate blind comparator, adequate independent trade/time support, acceptable drawdown and positive complete-trade net outcomes across the fixed scored periods. Define numeric floors before execution. A positive incremental advantage with an overall losing strategy is a limited exit finding, not grounds to train or deploy another PPO model.
6. **Sequential limit:** this first screen fixes entries and does not allow earlier closing to create extra reentries. It therefore cannot prove full sequential policy profit. Only if it passes should a separate matched CLOSE ON/OFF strategy comparison include changed cooldown and future entry opportunities.

## What is already closed

Do not repeat [v175 descriptive trade auditing](../version4.175_saved_trade_audit/report.md), [v176 correction tests](../version4.176_false_gap_correction/report.md), or [v178 action mechanics](../version4.178_close_capability/report.md). [v71](../version4.71_position_state/protocol.md) used frozen roundtrip forecasts and an approximate fixed-horizon inventory utility; this candidate instead targets an incremental native exit decision. [v96](../version4.96_neural_transfer_readout/README.md) failed market forecast transfer despite successful generated learning. These differences justify evaluating the design, not declaring the hypothesis promising or proven.

The old saved trade ledgers lack the required native alternative outcomes and barrier histories. They cannot be patched by negating returns, joining old fixed-horizon targets or subtracting a fee constant. Existing consumed TRAIN is the only proposed payload source; protected TEST/September remain excluded under the registry. No data access beyond source/report review has occurred for this design.

## Next decision and limits

**Task:** Finish the minimal native post-entry information comparison design.

**Objective:** Decide whether one causal, nonredundant management-information hypothesis can be tested economically before another PPO market fit.

**Priority:** High.

**Thinking Level:** High — causal state, outcome construction and costs need careful reasoning; no new infrastructure is needed.

**Training Required:** No for this design. A later approved screen may require one small predictor fit and native replay; no PPO training at this stage.

**Code Changes:** No for this design.

**Expected Evidence:** A concrete entry population, one fixed decision time, exact causal feature list, chronological partitions, numeric economic/support gates and finite work bound, or an explicit REJECT if these cannot be justified without a search. These execution choices are currently unresolved, so this note is not launch-ready.

**Authorization:** Current user request authorizes this planning. Future market replay/fitting remains a separate execution decision after a concrete design; do not ask the user to approve an unfinished or vague experiment.

No additional PPO optimization, seven-action expansion, TP/SL/cooldown sweep, new data collection or production adoption follows automatically. If a valid test later fails, close this hypothesis without searching nearby choices until one passes.

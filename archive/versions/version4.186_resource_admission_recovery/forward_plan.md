# Forward research plan — 2026-10-28

Planning only. Finish the current authorized assay; this document does not launch another experiment, change its gates, or modify production code. Keep this plan in the current version. No additional recovery framework or administrative version is needed.

## Current result

v186 completed and independently verified: all three signal seeds pass both evaluation modes. Follow the pass branch below, limited to the [next design](next_task_design.md). No new market experiment has started. [Reviewed report](report.md).

## Objective and present evidence

The objective is a potentially profitable BTCUSDT USDT-M Futures strategy, demonstrated after realistic costs on chronological data. A better synthetic score or smaller market loss is not that outcome.

- [v174 market readout](../version4.174_evaluation_only_recovery/result_closure/report.md): all 72 policy streams net-negative; 71 executed-price gross-negative. The matched simple frontend did not consistently improve the custom frontend at 1M transitions. Neither candidate qualifies for deployment.
- [v175 saved-trade audit](../version4.175_saved_trade_audit/report.md): 18,184 trades audited; 78.32% exited through age48. Cooldown timing reconciled. Loss concentration does not establish that wider stops, different targets, or shorter cooldown would help. Do not repeat this audit.
- [v176 correction](../version4.176_false_gap_correction/report.md) and [v178 capability](../version4.178_close_capability/report.md): isolated false-gap correction and CLOSE mechanics are verified within their generated scope. These are not demonstrated market-profit fixes.
- [v177 evidence map](../version4.177_next_research_decision/evidence_matrix.md) covers completed direction, opportunity, native-payoff, cost and exit studies. [v71](../version4.71_position_state/protocol.md) already considered frozen-forecast inventory control. A generic CLOSE rule, entry predictor or hindsight opportunity audit is not automatically novel.
- [v96 transfer](../version4.96_neural_transfer_readout/README.md): strong generated-cue learning did not transfer to the tested market forecasts. This is a direct warning against treating a new synthetic pass as permission for an expensive market PPO run.

## Priority 1 — completed: current discriminating question

Complete the existing [v179 protocol](../version4.179_close_learning_design/protocol.md) through v186: can the fixed custom PPO recipe learn a supplied profitable close/continue cue? Preserve the exact controls, six cells, budgets and classification order. Reuse completed readiness and retained references. One scoped independent saved-result review remains necessary at completion; do not repeat earlier implementation reviews without a changed defect.

Report the fixed classification, signal/null and reference results, full net economics, support, early close/continue behavior and initial-to-final improvement. Use the saved results rather than another inference run. No changes based on intermediate scores.

| Current assay outcome | Decision | Work that can follow without another fit |
|---|---|---|
| Valid learning pass under every original gate | Synthetic learnability supported only. Consider the narrow market-information question below. | Check whether the required causal occupied-state observations and alternative native outcomes can be constructed from permitted development data; do not pretend existing trade ledgers contain missing fields. |
| Complete, valid learning failure | Stop this exact PPO CLOSE recipe at this budget. Do not claim PPO is impossible or automatically increase steps/layers. | Explain the failure from already-saved learning/decision telemetry. A future algorithm change needs a specific mechanism and an untouched matched baseline, not a generic optimization proposal. |
| Insufficient support or invalid null/control/integrity | Inconclusive about learning. | State exactly which condition failed; do not relax gates, pick seeds or add runs. |
| Resource/runtime failure | Stop this attempt and preserve partial work. | Record a concise blocker. No automatic recovery version or repeated retry chain. |

## Priority 2 — only after a valid pass: test native post-entry information

**Candidate task:** Development-only CLOSE-versus-continue signal screen.

**Question:** At a genuinely occupied, causally observable state, can currently available information select CLOSE now versus continuation under the shared native exit rules, improving full net economics after fees, crossing/slippage and signed funding?

**Why new:** v175 describes chosen paths but lacks alternative paths and active barrier histories. v17 tested different fixed exits for frozen non-PPO signals; v71 used a different frozen-forecast inventory policy; v96 tested different forecast targets. None of these establishes the proposed native occupied-state incremental decision target. Their negative findings remain opposing evidence, not grounds to forget them.

**Before spending on this candidate:** name one observable continuation-value hypothesis and why it could survive costs. A new target name alone is insufficient. Any candidate cue must exist at the decision time, before the adverse event; being able to identify a losing trade afterwards is not evidence. If the current results and existing reports supply no defensible hypothesis, reject this branch rather than run another generic signal search. The read-only cross-check found this question unresolved, not a verified market cue.

**Minimum comparison, to be specified before any execution:**

1. Use permitted chronological development periods only. Fix the entry generator/state population and one decision schedule in advance; never select only losing trades or retrospectively ideal close times. Include both directions and account state. First-candle stops with no available intervening action are not rescuable CLOSE opportunities.
2. Form matched CLOSE-now versus native-continue outcomes from the same causal state, entry basis and current economic contract. Future paths are targets only, never inputs. Saved timestamps, negated long returns and old fixed-horizon labels cannot substitute for these outcomes. New environment replay may be required; no replay is authorized by this plan.
3. Use one small, preselected predictor/rule, with frozen preprocessing and chronological fit/calibration/evaluation separation. Purge overlapping outcome windows. No architecture search, fee-free proxy or threshold sweep over evaluation results.
4. Compare against blind close/continue references and a cost-aware action-frequency control fixed without future outcomes. Report incremental net advantage, complete trade net PnL including entry costs, turnover, funding, drawdown, support and variation across periods. Aggregate dependent observations by trade/time when describing uncertainty. These repeatedly consumed periods remain development evidence.
5. A positive incremental exit advantage alone is insufficient if complete trades remain net-negative. Adopt no new PPO market run unless the prospective support, risk and absolute economic criteria also pass consistently. Exact numeric thresholds, partitions and work bounds must be fixed before running this candidate; they are intentionally not invented after current results.

**Thinking level:** High, because causal state construction, native settlement, leakage and the difference between a local exit benefit and a profitable strategy determine whether this test means anything. No additional infrastructure design is part of it.

**Stop condition:** If this comparison cannot be made nonredundant and valid, reject it. If a valid screen fails its fixed criteria, stop the current feature/entry/exit recipe rather than tune until a positive window appears. The user can then decide whether a materially different strategy premise warrants further investment.

## Priority 3 — only after market-information evidence

If the market-information screen clears its predeclared absolute and relative criteria, consider one matched market CLOSE ON/OFF comparison. Share the corrected execution contract, observations, sampler, initial seeds, PPO settings, training opportunities and evaluation rules. Old v174 models are historical context, not fresh matched controls under changed economics. Change only the occupied CLOSE capability; do not simultaneously change TP/SL, cooldown, reward, network and action head.

Choose the training budget using the current completed learning evidence and prior 1M results; no automatic 2M extension. This remains a future decision requiring a concrete scientific comparison, not approval to run it now.

Only a candidate that passes development economics, drawdown, stability and support should reach the existing independent confirmation gate, and then paper/shadow execution. Protected TEST/September require their existing access gates. No live orders are authorized. Do not collect more data unless the selected hypothesis identifies a concrete missing input.

## Postponed work and working discipline

- No generic entropy/critic/EMA/risk/recurrent-state repeats, deeper-network proposal or PPO rewrite without a new demonstrated mechanism.
- No seven-action expansion, EXTEND_TP or CANCEL_TP now. The current three-action adapter already isolates discretionary closing; adding several controls would confound the question.
- No TP/SL/cooldown/min-hold sweep based on descriptive losses. Existing timing/correctness evidence is preserved.
- No automatic new collection, broad external-archive review or production integration.
- Every further experiment needs one adoption/stop decision, an explicit novelty check and prospective economic criteria. Prefer existing artifacts. Update this plan and the current ledger; do not create a version merely to restate approval, hashing or accounting.

This is a sequence of conditional decisions, not a commitment to run every stage or a promise of profitability.

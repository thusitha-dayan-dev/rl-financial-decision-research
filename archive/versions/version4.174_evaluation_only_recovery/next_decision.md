# Current decision

The v174 comparison is complete and independently verified: NO_CONSISTENT_FRONTEND_IMPROVEMENT. Close this exact frontend contrast at 1,048,576 transitions; do not launch another training batch or repeat prior architecture/entropy/EMA/risk studies without a new supported question. [Report](result_closure/report.md) | [Independent result review](final_review/review.json).

**Task:** Saved-trade exit, cost and eligibility audit of the completed matched PPO policies.

**Objective:** Decide whether existing records justify one specific execution-correctness or exit/opportunity intervention, or reject it for insufficient evidence. Reuse the current cost totals; examine exit reasons/ages, the known false-gap condition where recorded fields permit, and occupied/cooldown/capital restrictions. Missing fields remain unavailable; no inferred counterfactual profit or new market replay.

**Priority:** High

**Thinking Level:** High

**Reason:** Both frontend families remain net-negative, while earlier v17 frozen ridge/tree exit tests and v81 generated timing tests do not describe these newly completed PPO trajectories. This is a narrow use of new saved evidence to select one causal hypothesis; careful distinction between descriptive attribution and intervention effects is necessary. It does not assume TP/SL, cooldown or trailing freeze is the primary cause.

**Training Required:** No

**Code Changes:** No production changes; any analysis utility must be isolated and read-only with respect to existing evidence.

**Expected Evidence:** Per-policy/block exit-age/reason and net/gross/cost breakdown, state-restriction counts, recoverability of false-gap events, explicit missing fields, and one PROCEED/REJECT recommendation for a single future intervention. No parameter sweep, threshold tuning or protected data.

**Approval:** User approval is required before starting this new diagnostic. It has not been run.

Defer generic 2M extensions, deeper networks, repeating completed optimizer/attribution tests, new data collection and live/production adoption. Prior v142/v123 negative gates and v154/v171 interpretation rules remain unchanged. Existing v17 sensitivity results are not a tradable cost-free return or PPO exit-retraining result. [Conditional plan](../version4.171_frontend_execution/post_result_decision_plan.md).

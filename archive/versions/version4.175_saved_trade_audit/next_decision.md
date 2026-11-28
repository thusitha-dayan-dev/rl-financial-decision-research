# Next decision after the saved-trade audit

v175 final independent review passed with no actionable findings. This next-task proposal was reviewed; it is not authorization or an implementation.

**Task:** Isolated false-gap stop-surcharge correction and generated boundary regression.

**Objective:** Define and enforce when a stop deserves an extra gap-label surcharge, including the known `stop == prior close == next open` no-discontinuity case. Preserve legitimate protective exits and explicitly distinguish a true adverse opening gap from equality without a gap. Keep every completed experiment's source/results immutable.

**Priority:** High for execution correctness; this is not ranked as a high-probability profitability fix.

**Thinking Level:** High

**Reason:** Current source retains a confirmed local bias. v175 adds scope: the broad direct-component envelope is only0.31â€“4.78%of recorded losses, and exact affected events are not identifiable from saved fields. A narrow correction is justified; widening stops, reducing cooldown or changing freeze values is not selected by these descriptive results. Care is needed to avoid confusing real gaps, equality, stop priority and float32 boundaries.

**Training Required:** No

**Code Changes:** Yes, isolated research implementation and tests only; no in-place production/pinned predecessor edit.

**Expected Evidence:** Explicit gap/equality contract; hand-computed long/short no-gap-equality and genuine-gap boundary cases; retained non-gap/TP/funding/stop-order behavior; literal fee/slippage/quantity accounting; independent review. No market replay, model loading, profitability gate promotion or automatic training.

**Approval:** Separate user approval is required before starting this task. The approved v175 task is the saved-artifact audit only.

Reject immediate TP/SL/cooldown/freeze parameter experiments because no direction/value or retrained-policy causal effect is identified. Preserve v174 NO_CONSISTENT_FRONTEND_IMPROVEMENT and previous negative gates. The broader economic task remains unresolved even after this small correctness repair; no profitable model is promised.

# One next task after completed v177

Independent design review PASSED; this proposal is ready for separate implementation approval only. [Review](final_review/review.json). No code or training has started.

**Task:** Isolated matched CLOSE-capability adapter and generated transition verification.

**Objective:** Implement controlOFF/treatmentON under the reviewed v177 contract so only an occupied opposite-direction request gains the ability to close. Keep flat entry behavior, the three-action head, the81-field hardclip/riskOFF observations, in-transition reward accounting, protection and economics matched; do not train a policy.

**Priority:** High for deciding task feasibility, not a prediction of profit.

**Thinking Level:** High

**Reason:** Existing matched entry/null/cost/feature studies do not test current PPO discretionary exit control. The design must preserve timing, cash/funding and action semantics while acknowledging action-multiplicity effects. Historical manual closing and failed fixed-exit/continuation work prevent an unsupported novelty or profitability claim.

**Training Required:** No

**Code Changes:** Yes, isolated new version only; no production or pinned-source edit.

**Expected Evidence:** Independent READY/NOT_READY verdict from pairedOFF/no-close parity, hand-computed long/short voluntary settlements, first-candle/age/cooldown/funding/terminal/future-data boundary tests, exact pins and cumulative4096transition/512settlement cap. Zero model loads, inference, optimizer updates or market replay. Mechanical success is not approval for training.

**Approval:** Separate approval is required for this new implementation; v177's source review/design did not execute it. No market training, protected data, collector, production adoption or orders are authorized.

[Design contract](protocol.md) | [Decision rationale](report.md) | [Earlier experiment mapping](evidence_matrix.md)

# Single next decision

Current implementation review is COMPLETE; launch readiness is NOT_READY because the old budget charge became stale. Do not repeat completed scientific tests or start the12fits.

Task: Resource-budget amendment and launch-readiness reconciliation.
Objective: Preserve measured readiness debt and unchanged scientific matrix, while replacing stale launch accounting with a reviewed current receipt.
Priority: High.
Thinking Level: Medium.
Reason: Remaining issue is a bounded resource/accounting amendment, not a new RL hypothesis or architecture design. Current conservative debt plus15402s future projection and1800s closure margin exceeds original28800s envelope. Proposed amended total ceiling36000active seconds (10hours), all existing debt retained;2GiB and5hour/20minute cooling unchanged. This is a cap, not a predicted10hour training duration.
Training Required: No.
Code Changes: Yes, successor-local resource/approval guards only; no production or scientific changes.
Expected Evidence: Current carried charge from readiness_stop.json; fixed-matrix timing/storage feasibility; explicit no-hidden-reset accounting; targeted resource-guard verification; independent readiness receipt bound to updated identity.
Approval: Separate explicit user approval is required to amend the original8hour resource envelope. No amendment or registered training is authorized yet. Any eventual12fit launch requires its own explicit approval.

Preserve v128protocol and v129pins/artifacts exactly. Use successor-local documentation/source as needed, linking immutable originals. If approved, exclude only the precisely recorded idle interval after readiness_stop.json, charge resumed work, and do not repeat model smoke/tests unless a changed code path requires it. If not approved, retain NOT_READY and do not fit. No new predictive experiment, market access, protected outcomes, collector or orders.

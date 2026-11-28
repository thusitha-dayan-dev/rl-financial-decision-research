# Resource/recovery design outcome

The highest-value next work is a narrowly scoped operational repair so the already registered frontend comparison can finish. v162 supplies no new scientific result: its first fit hit the 7,200-second guard, with 58 saved updates and no learned final checkpoint. The [reviewed incident](../version4.163_frontend_fit_cap_incident/report.md) remains unchanged.

The [proposed amendment](amendment.md) retains all scientific settings, final endpoints, three seeds, retained comparators and economic/support gates. It proposes a 10,800-second per-fit cap, supported by the approximately 8,000-second saved-timing projection with 35% headroom. Three fresh fits are necessary; no usable updated checkpoint exists. This is a resource estimate, not evidence of successful learning or profitability.

Proposed future allocation is 64,800 active seconds (18 hours), covering implementation/readiness and eventual execution/review. At least 54,000 must remain before the first fit. The post-readiness planning estimate is about 10h33m including two cooling breaks; it is not a completion guarantee. The proposed allocation is not currently granted.

The second change is prospective terminal accounting. A controller would stop scheduling on failure, verify owned-process cleanup, durably close execution accounting and expose failed status immediately. Later analysis/review opens a separately charged session; closed idle waiting does not keep a finished execution session running. Missing or invalid closure remains conservative and charged. Historical debt, including the v163 overrun, is never refunded. Immediate remote push notification is not promised by an ETA-based heartbeat.

Independent review found one counting issue: persisted failed-attempt telemetry was initially described as an upper bound. Corrected: unsaved interrupted progress is unknown, so the proposal reserves the full old fit authorization in failed-attempt quota accounting. See [review receipt](design_review.json) for final disposition and exact reviewed hashes; the [numerical check](numerical_checks.json) verifies proposal arithmetic only.

No training, model loading, inference, executable modification, new data collection or protected-outcome access occurred in this stage. Prior files are preserved through [baseline mapping](baseline_mapping.json). The [initial design closure](design_closure.json) and [interruption follow-up](design_closure_followup.json) record this stage separately and carries its debit forward; it does not reopen the old scientific budget.

Next: separately approve version-local implementation and readiness under this proposal. A later exact-hash launch approval is still required. See [single next decision](next_decision.md). Scientific classification remains incomplete; no additional market experiment is proposed.

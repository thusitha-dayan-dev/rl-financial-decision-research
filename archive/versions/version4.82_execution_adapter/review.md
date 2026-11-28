# Verification ledger

Initial16-test interface package developed in stages: missing adapter/harness
failed first, then implementation passed. A matched-entry RNG test exposed that
the parent draws even when partial_fill_prob=0; the adapter now preserves that
draw. Focused16tests pass. A reward assertion was corrected to cast NumPy equity
to Python float before the independent ratio, avoiding float32 division rounding.

Registered contract run passed:16saved traces,8exact parent replays and48total
recorded transitions. Full regression suite passed456tests in37.923seconds.
Independent source/evidence review completed in independent_review.md. No
critical/important source finding; one test-sensitivity finding was resolved
as required contract coverage in the main session. The new explicit friction
stress test fails if the exemption is removed and passes with the real adapter
(gap_mutation_red.log / final_focused_tests.log).17focused tests pass. This
synthetic stress verifies branch sensitivity, not exchange realism. No source
behavior fix or second review was needed. Prior evidence is preserved in
pre_review_check; accepted final evidence is registered_check with new test pins.
Final full-suite rerun passed457tests in41.573seconds (final_full_tests.log).
Final registered traces exactly equal the pre-review traces; only the pinned
test source changed. Its original bytes are preserved in
baseline/test_execution_clock_adapter_pre_review.py and match the original
evidence manifest. All review findings are resolved; none deferred.
Test success is not a profitability claim.

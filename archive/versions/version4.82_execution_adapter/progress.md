# Execution ledger — isolated fill timing

User approved implementing the next adapter contract. Follow executing-plans
inline with test-first changes and one final independent review. Existing
research branch preserves all pinned parent files. Scope is contract code/tests,
not a new training run or live deployment.

Ruling: new positions record actual fill row as entry_step; decision_step is
separate. Age0at entry-bar close makes trailing age auditable and avoids pretending
the trade existed at the prior close. This timing consequence must be disclosed
in any comparison; it can change when trailing begins.

Ruling: restrict both modes to one position, historical funding, shaping0 and
full deterministic fills for this first bridge. Unsupported combinations fail
closed, rather than silently claiming untested parity. It limits adapter scope.

- Registered protocol before implementation. No market/fit work planned.
- Adapter and saved-evidence harness implemented;16focused tests passed after
  observed RED cases. Parent full-fill RNG draw parity repaired in the new
  adapter only; future matched episodes require explicit seed schedules.
- Registered contract run/full suite launched. Report lists limitations and
  actual entry-age semantics. Independent final review pending.
- Registered16trace/8exact parent replay/48transition check passed; full suite
 456tests passed in37.923seconds. Saved old root guidance before current updates.
  Production trading_env/config/train_agent source diff remains empty.
- Independent review: no critical/important source findings, one test coverage
  finding. Ruling: treat gap-exemption sensitivity as required contract coverage,
  despite reviewer grading it minor; this is the adapter's central timing rule.
  Added an explicit friction-stress branch test. A temporary mutation removing
  the exemption fails with gap_sl; the real adapter passes with sl. No production
  or adapter economic behavior was changed by this review fix.
- Final focused17tests pass. Preserve the prior accepted evidence under
  pre_review_check because its manifest pins the old test source. Rerun the
  inexpensive no-fit evidence with final pins; full regression rerun underway.
- Final full suite passed457tests in41.573seconds. All16final traces equal the
  original traces. Exact original test bytes reconstructed and hash-checked into
  baseline/test_execution_clock_adapter_pre_review.py. Review gap resolved with
  mutation-sensitive test; no deferred findings. Adapter milestone complete.

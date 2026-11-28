# Review and completion record

Independent reviewer: /root/tree_controls_review (read-only).

Pre-run review found reversed arguments to target_alignment.json_record in
the new execute wrapper. The helper expects (path, fit, value); reversed
arguments would save a boolean and mutate output during verify. Reproduced
in a failing synthetic execute test, corrected before any real control run,
then verified full JSON, byte-identical replay, and tampering rejection.
This was a new diagnostic integration bug, not a historical trading bug.

Reviewer also requested explicit mobility fractions alongside counts; added
them and report tables before registration. Eight focused tests pass. Full
291-test suite passes. A temporary test-placement NameError was corrected
before final test runs. No failed diagnostic output was used as evidence.

Post-run review found no blockers and independently verified:
- All 16 registered artifact hashes.
- 2,220,000 draw/stratum/side count checks.
- Fixed direction-only entry times and nonoverlapping opportunity grids.
- Frozen observed actions and parent totals.
- Every saved fold total, pooled total, global top-five removal, quantile and
  conditional reference fraction.

Both stronger-exploratory-lead gates fail at both costs because direction-only
pooled p95 is above observed. The 1h first fold additionally lacks direction
mobility. Joint timing/direction controls are favorable. Top-five omission
remains negative for both horizons. No profitability confirmation or promotion.

Completed frozen protocol, implementation, tests, registered controls, exact
replay, independent code/results review and readable findings. No new model
fits, collection, live orders, protected data or background long runs.

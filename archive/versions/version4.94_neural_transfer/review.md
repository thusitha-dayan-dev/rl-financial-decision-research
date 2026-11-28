# v4.94 implementation review

2026-10-13. Independent reviewer: `neural_runner_review`, fresh context. Read the fixed v4.93 protocol/plan and all three new research modules/tests. Production files and historical pinned research were not edited.

## Findings and corrections

1. Tree fitting could continue while the parent slept for cooling. Now a live tree worker reaching the cooling boundary fails closed and is terminated/joined; no excluded worker compute.
2. Parent failure could leave an orphan tree and allow duplicate fitting. A persisted attempt marker prohibits any automatic retry of an unfinished tree; child watchdog exits when its parent dies. Native Windows hard-parent-death behavior was not tested end to end, but the durable marker independently prevents duplicate restart.
3. Numerical verification reused the report arithmetic. Added literal scalar `math.fsum` metrics and separately coded decision rules on saved arrays, with a test that forbids shared metric/classifier calls and detects tampered metrics.
4. An interruption before the first 128 updates lacked a checkpoint. Update-zero model/optimizer/RNG state now exists before any optimizer step; the budget-stop test checks it.
5. Runtime fingerprint omitted frontend/numerical dependencies. Added stable-baselines3, SciPy and PyArrow.

Regression tests cover each correction. The reviewer independently reran all **24 focused tests**, exit 0, and confirmed exact source/test fingerprints. Relevant existing access/target/execution tests also passed: 43 tests (one is the new status test). This is not a whole-project fresh test claim.

## Disposition

GO for guarded no-fit TRAIN preparation on the reviewed source. The machine receipt is [prelaunch_review.json](prelaunch_review.json). No market rows or registered fits were run by the reviewer. Actual preflight must still succeed; a launch receipt must bind its exact hash. Generated adapter controls must pass before any market model is fitted.

Fitting is not approved by unit tests alone. Parent-control/cooling stops may leave an incomplete experiment rather than force completion. No old PPO gate is changed, and supervised forecast skill would not establish profitability.

## Final preflight receipt review

Reviewer verified all five prepared artifact byte hashes, reviewed source/test fingerprints inside 130 source pins, the 60-feature time-tail/scaler metadata and retained 16.497-second budget. Approved preflight SHA256 `7ef28a6761b6ab9a258cc59398e9e98b59c02e7861688c385dfd7d64fa630389`. Final disposition: GO for the single registered run, four generated controls first; market fitting conditional on their fixed gate. This supports [launch_review.json](launch_review.json). No NPZ arrays/raw market/model content was loaded by the reviewer for this receipt review.

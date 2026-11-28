# v4.95 continuation source review

Independent review of the Windows `budget.json` persistence mitigation only. No training was run and no market, validation, test, or September data was accessed.

**Disposition: GO after the continuation receipts below are bound; do not invoke the runner on the older v4.94 receipts.**

The runner retries a Windows `PermissionError` around `os.replace` up to 25 times with 100 ms waits. Budget state persists at transitions and at most every two seconds, while its in-memory cap check still runs before and after every optimizer update. If a process stops before a delayed write completes, its already-persisted `running: true` record charges the restart wall-time gap. This is conservative: the six-hour total and 45-minute neural-cell budgets cannot reset through the delayed persistence, although one already-running update is necessarily not preempted mid-computation.

The retained `simple_f0_s42_signal` checkpoint is hash-valid at update 1024 of 2048 with family `simple`, fold 0, and seed 42. At review time there was no `neural_transfer.py run` process. The stored budget had 176.217 active seconds; the restart must add the then-current unclean wall gap.

`python -m unittest tests.test_neural_transfer_runner` passed all 14 tests. The complete source map and exact reviewed module fingerprints are in [resume_review.json](resume_review.json).

Before restarting, preserve the v4.94 records in this successor baseline, bind the full current source map and prepared-artifact hashes in a continuation preflight receipt, refresh the prelaunch-review and launch bindings to that receipt, and correct status/ledger text to report the actual interruption. The prior preflight and review pin the old runner/test hashes, so they are not valid authorization for this source.

Two implementation concerns remain documented in the receipt: retry exhaustion leaves the temporary file behind, and a failed `Budget.close()` can mask the original persistence exception. They do not invalidate exact checkpoint resume or the cumulative budget cap, but add an exhausted-retry/cleanup test and preserve both error contexts when hardening the runner.


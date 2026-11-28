# Independent interim implementation review

Verdict: **NOT_READY / PARTIAL**. This completes a limited source and saved-receipt review of the current partial v4.155 implementation. It is not final implementation readiness, a launch approval, a closed accounting stop, or an architecture/performance result.

The genuinely new work is the version-local fixed frontend comparison contract, safety/resource/lifecycle scaffolding and an unexecuted historical-initialization reconstruction. Historical frontend, optimizer, reward, attribution and market findings are not repeated or overturned. The remaining scientific matching uncertainty is whether all three native custom initial tensors and pre-learn RNG/environment states can actually be reconstructed and coupled to Padding. Source inspection cannot establish that result.

## Scope and evidence

Reviewed safety.py, contract.py, resource_guard.py, lifecycle.py, frontend.py, provenance.py and their four named test files; inspected the six inherited source copies, v154 protocol/next-task/design review, v155 implementation/ledger/approval/accounting records, and saved test/provenance receipts. Exact final reviewed code identities are in interim_review.json. No project/scientific module was imported or executed by this reviewer. No tests, models, inference, environment transitions, optimizer calls, market/protected payload reads, or heavy workers were run.

The original eight lightweight cases have saved passing logs. Three additional lifecycle fault cases have saved RED evidence and the revised combined log records 11 passing tests. The additional tests mock process creation; their passing result is not proof of real Windows process cleanup or model execution. I inspected the revised source and the saved test receipts rather than rerunning them.

All 54 completion.json digests referenced by retained_integrity.json independently match current JSON bytes. All six inherited source copies match their historical recorded source hashes. All ten design-document identities in the v154 independent review match. The existing retained_integrity receipt reports full historical source/runtime/binary verification; this reviewer did not repeat binary hashing, deserialize payloads, or independently execute its provenance verifier. That limitation does not reopen completed historical scoped reviews.

The initialization controller log fails at the 6 GiB physical-memory floor before destination creation and Popen. At the independent check at 2026-10-19T10:22:02Z, mechanical/ and initialization_receipt.json were absent. A contemporaneous Windows process inventory returned no Python process with Final-ml in its command line. These are time-bounded observations, not a continuing process-absence guarantee or a current RAM measurement. The missing-frontend RED test is not an initialization/model run.

## Findings and reviewed fixes

1. **Startup cleanup gap — resolved in reviewed source and mocked receipt.** Initially Popen, child identity lookup and lease publication preceded the cleanup try/finally. A lease-publication failure could leave a launched child outside cleanup. The revised supervisor places those operations inside the protected scope, tracks a possibly absent child, terminates/reaps an existing child, and preserves the original failure if cleanup-record writing also fails. The saved lease-write-failure test fails before the fix and passes afterward.

2. **Budget failure could suppress its own failure record — resolved in reviewed source and mocked receipt.** Initially the exception path called budget.check() while constructing failure.json. Repeated budget/storage exhaustion raised again before the failure receipt could be written. The revised path records the original exception, last successful active-time observation and failure timestamps without another enforcing budget check. The durable open session remains authoritative for ongoing debt; last_successful_active is not the final debt. Saved RED and GREEN cases support this change.

3. **Parent ownership checked only once — resolved in reviewed source and mocked receipt.** Initially a worker could continue after its controller disappeared, beyond resource supervision. claim() now starts a daemon watchdog that checks parent existence, liveness and creation time, writes an orphan-failure receipt where possible, and exits the owned worker on ownership loss. The saved missing-parent mock verifies this branch. Real worker lifecycle/fresh-parent finalization remains an unexecuted integration obligation.

No further established blocking defect was found in the inspected partial scientific initialization source. This is not a claim that the unexecuted code passes. The fixed matrix, native gate mapping, Padding dimensions, shared aliases, common-tensor copy, empty-Adam checks and RNG save/restore intent are consistent with the reviewed design by inspection.

## Pending work, distinguished from bugs

- Historical reconstruction for seeds 42/43/44 has NOT RUN. Initial tensors, native RNG reconstruction, fresh RMS/reset/action seed states and save/load purity have no successful mechanical receipt.
- Family-aware pair handling, generated integration/native ordinary-PPO parity and the planned wrong-family/schema/tensor/RMS/RNG/source/runtime/inventory fault cases remain pending. In particular, comparing pre/post RMS is not an independent contaminated/fresh-RMS fault test.
- The market controller/runner, complete evaluation/readout assembly, retained-array arithmetic verification, full resource/storage forecast, final source/runtime/data pins, complete no-concurrency and fresh-parent finalization checks remain pending.
- Final independent readiness review and post-review accounting closure are pending. Missing components are unfinished plan tasks, not evidence that the completed design review failed. No READY, launch or profitability conclusion follows from this interim review.

## Durable budget while RAM-blocked

budget_origin.json retains the 86,400-second ceiling and the 600-second orientation debit. session.json is OPEN; cooling.json is empty at review. The test quota record remains zero generated transitions and zero optimizer calls. This review does not alter any of these records.

The open interval continues charging conservatively, including this review, repairs, failures and an interruption. Do not freeze it at the last budget.json sample, refund elapsed waiting, reset the origin, or relabel unrecorded waiting as cooling. The protocol's explicit idle exemption is for a verified closed readiness stop awaiting separate launch approval; the current incomplete RAM block is not such a stop. This review is not authorization to suspend accounting.

A later protocol-consistent closure/recovery must preserve the original origin, all accrued debt, historical cooling and quota consumption; bind the exact reviewed artifacts and a verified absence of owned work; and charge all closure/review work. Any subsequent preparation requires a new charged interval with accumulated debt retained and another valid closure before launch approval. The five-active-hour/20-minute cooling arrangement and the 43,200-second first-fit reserve still apply. A failed guard is not permission to reset debt or launch market work. Current disposition: preserve partial artifacts and OPEN accounting, await the user's RAM update, then apply the reviewed readiness/recovery gates before any worker.
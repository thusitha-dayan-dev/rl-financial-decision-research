# Independent RT1/RT2 guard-repair review

Reviewer: `/root/v156_synthesis_review`. Completed 2026-10-19.

**PASS at source and pure mocked-test scope. `final_ready=false`.** The current guard changes resolve the v156 RT1/RT2 findings in the inspected paths. This does not certify model integration, final scientific readiness, a market launch or profitability. Exact source/test identities and predecessor mappings are bound in `guard_review.json`.

The original safety/lifecycle/test bytes and unchanged actual accounting records match v157's preservation mapping. The already completed 1,200.0008646-second cooling pause retains its exact bytes and full prior credit. New pauses bind the session epoch and controller identity, cap excluded credit at 1,200 seconds, validate clock/order/finite fields, and leave later elapsed time charged. Any unclosed record rejects a new worker boundary. A reboot with cooling evidence remains a reviewed-recovery case, not an automatic debt rebase.

The controller takes an exclusive `controller.lock` before shared accounting or cooling work. PID creation time and a random token bind continuing ownership. Duplicate/stale/torn claims fail closed; no stale lock is silently stolen. Process checks resolve relative script paths using each process's working directory, recognize version-local controllers and module invocations, and reject unavailable identities. This covers the registered Python launch paths, not every arbitrary custom executable/import route. Unrelated identified processes are not terminated.

Cooling requested by a worker is mediated by its controller at the existing update boundary. The parent continues liveness/resource checks and ownership validation during the pause. Atomic request/ack publication and exclusive claims prevent partially written JSON from being consumed. The request is bound to the worker PID/token; completion is bound to the cooling-file hash. Only one pause request per worker is supported; a second fails before reading the old ack. This fits the fixed 7,200-active-second fit cap and does not authorize longer workers or an automatic retry.

The review found and the implementation corrected these additional faults before this PASS:

- Missing process names were skipped instead of failing closed.
- The inherited worker update boundary initially attempted the new controller-only pause directly; it now delegates through the parent.
- Visible-before-complete request/ack JSON could abort a legitimate worker; publication is now atomic.
- Denied termination could lose the original failure, mark a live worker ended and release ownership. The repaired path records the original and cleanup errors, marks the unreaped worker unfinished, retains the lock and blocks further work.
- A healthy parent with retained ownership needed an explicit worker stop signal after cleanup failure. The watchdog now rejects the durable cleanup-blocked marker and exits even with matching parent/token.
- A resource hook crossing the pause deadline could cause negative sleep; the delay is clamped.

I independently reproduced the cleanup failure using temporary files and a fake process before repair. After the repairs I reran all 19 explicitly selected tests in `test_audit_guards` and `test_lifecycle`: zero failures/errors. This includes unavailable identity, relative/controller discovery, exclusive/stale/tampered ownership, bounded cooling and epoch rejection, preserved legacy pause, worker delegation, wrong-token request rejection, atomic publication, denied cleanup, healthy-parent revocation and deadline-crossing tests. The coordinator's separate 27-test receipt is retained as `guards_revocation_green.log`; I do not claim to have independently rerun its other eight tests.

No scientific module was imported by my tests; no NumPy/Torch/pandas/model/frontend import, model/data payload, environment transition, Adam call, actual child worker, process termination or live accounting mutation occurred. Test filesystem changes were confined to temporary directories. The auxiliary ownership reviewer identified useful edge cases but its final follow-up was usage-interrupted; this completed independent review personally rechecked the final fixes and tests rather than treating that missing follow-up as a PASS.

Remaining boundary: these are source/mock proofs, not a real process-fault or OS-failure certification. If OS termination and durable revocation recording both fail, shutdown cannot be guaranteed by these checks; the retained ownership marker and explicit recovery requirement still apply. Final source/runtime pins, generated integration and scientific readiness remain separate. No unresolved actionable blocker remains within this guard-review scope.

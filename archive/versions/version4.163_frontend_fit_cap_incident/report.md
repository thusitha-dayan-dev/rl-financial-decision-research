# v162 per-fit time-cap incident

The first simple model stopped on2026-10-20 at22:13:30Asia/Colombo because the controller enforced its registered7200active-second per-fit cap. Saved controller and worker failures both identify `Per-fit active cap`; cleanup reports no unreaped worker and no cleanup error. Current process inspection found no owned controller/worker. The immutable run/status.json still says running and is stale; it is not runtime evidence.

## Saved work and scientific limits

There are58saved update records through950272of1048576transitions (90.625%),4640reported Adam steps (80at every saved update), and21690eligible rollout entries. Six updates/98304transitions remain beyond the last saved boundary. These are saved metric/telemetry claims, not independently rerun model learning. The last directory has the expected9telemetry files.

No final model/normalizer pair, training_summary, fit completion, new evaluation, seed43/44fit, batch completion or result exists. The only saved model pair is the initial zero-step pair. Update directories contain rollout/metric/RMS evidence; they are not serialized updated policy/optimizer checkpoints. Therefore950272is not a verified resumable model state. No partial resume or retry is authorized. The experiment remains incomplete, with no new frontend economic classification or profitability conclusion.

## Cause and runtime planning

The worker ran approximately7200.88wallseconds from its recorded start. The controller's active clock crossed the literal7200guard and terminated it.6768resource samples stayed within registered running limits: minimumphysicalavailable6359158784bytes, minimumcommit29316259840, maximumRSS2196606976 andprivate3485954048. Sampling cannot prove continuous bounds or diagnose all host contention, but no saved OOM/resource failure explains this stop.

Saved metric timestamps imply a last10 median update interval137.17seconds; the missing6updates would be about823seconds at that pace. A linear whole-fit projection is about7946seconds; a recent-cadence projection about8000seconds (roughly2h13m). These are filesystem-timestamp planning proxies, not an exact finish promise or measured future performance. The inherited resource plan used older custom-cell timings around6369seconds; that estimate and7200cap did not provide sufficient headroom for this actual simple fit. This is a resource-planning failure, not evidence that training itself mathematically failed.

At the user's prior21:58status query,835584savedsteps and approaching2hcap risk were reported. No runtime amendment was authorized; the source remained pinned. The original ETA+10heartbeat was still scheduled for05:15, which did not catch this earlier stop promptly. Completion-time scheduling was not a failure-alert mechanism. This reporting/closure limitation must be addressed in any recovery design, without introducing frequent polling or retroactively changing the failure.

## Preservation and accounting

All643v162files are frozen by failed_inventory.json. Exact mutable root predecessors are preserved by baseline_mapping.json. Earlier434predecessors and scientific/runtime bindings remain separately verifiable. No oldsource/output is edited, no model/data deserialization or market replay is performed, and the collector stays stopped.

Cumulative active accounting at failure was119098.00632717677seconds. The existing whole-session rule continues charging max wall/monotonic elapsed until reviewed closure, including the unattended waiting/interrupted-review interval. Those later charges are administrative session accounting, not GPU/CPU learning time. The renewed continuation arrived at11:03after the05:18inspection; any resulting whole-cap overrun must be recorded, not refunded, hidden or treated as an authorized extension. Successor accounting_closure.json fixesdebit165537.3870336564 including180closuretail; remaining-1226.929473400116. The overrun is disclosed, not permission for further work. Independent closure verification PASSED.

## Next decision

Do not blindly repeat this batch under the same cap. The highest-value next task is a resource/recovery amendment design based on these saved timings: justify adequate per-fit and whole-run reserve (a3hper-fit ceiling is a candidate, not an approved change), define failure-triggered accounting closure/notification, and explicitly decide checkpoint/restart semantics. Keep scientific endpoints and original v154 comparison unchanged. This task needs no new training. Any later implementation/launch or budget extension needs a concrete separately reviewed authorization. All previous negative scientific gates remain unchanged.

# v159 startup failure: artifact hashing conflicts with the payload guard

The approved recovery did not start learning. Controller 36292 launched at 08:22:54 Asia/Colombo on 2026-10-20, completed its recorded 1,200-second initial cooling pause, then worker 39420 exited with code 1. The controller saved `failure.json` at 08:43:20. No new model, rollout, optimizer update or evaluation was saved. Owned processes were absent at the incident inspection.

## Direct cause and scope

`v159/runner.py:worker` calls `require_launch()` before installing the market audit hook. It then installs that hook and calls `source_verify()` again. The latter hashes the full predecessor inventory and source/artifact pins. The audit hook deliberately denies reading ancestor `.npz`, `.npy`, `.zip` and `.pkl` payloads other than specifically authorized model/data paths.

The saved traceback ends in `recovery_integrity.verify_predecessors -> safety.sha -> safety.audit` with `PermissionError: Unapproved model/data payload`. Inventory order and the exact guard predicate identify the first denied path as `versions/version4.155_market_frontend_readiness/integration/trace.npz`. This path attribution is source/inventory inference; the exception did not print its path. Eighteen ancestor readiness binaries conflict with the guard. They also appear in the inherited pins loop, so deleting only the newly added predecessor check would not solve the complete problem.

The prior readiness review checked full hashing outside the payload guard, guard behavior separately, and a mocked failing predecessor check. It did not test successful complete startup verification under the installed audit hook. Its statement that no readiness blocker remained was therefore incomplete. The error belongs to the recovery infrastructure, not to evidence about market learning or the user's laptop use.

## Sleep timing

`power_events.json` preserves Windows event evidence. Power-Troubleshooter reports first sleep at 03:35:50 UTC (09:05:50 local), with wake at 12:46:38 local; a second sleep begins at 12:49:00 local and ends at 19:01:58 local. The saved failure precedes the first recorded sleep by about 22 minutes 30 seconds. These events cannot establish all external power conditions, but they do not support sleep as the cause of this saved exception.

## Integrity and accounting

`failed_inventory.json` freezes all 97 v159 files. `baseline_mapping.json` preserves exact root README/status bytes before correction. No v159 source, receipt, session, log or partial output is modified. No denied ancestor binary is deserialized or read through a bypass during this diagnosis. Independent review distinguishes fresh nonbinary verification from inherited binary identity evidence.

At the failure event, cumulative accounting was 71,831.26393560803 seconds. The inherited fit session remained marked open, so its specified maximum wall/monotonic elapsed-time rule continues charging the gap until reviewed successor closure, including sleep and waiting. This is administrative whole-session accounting, not actual GPU/CPU training time. No retrospective refund or exclusion is applied. `accounting_observation.json` records the first incident observation; `accounting_closure.json` fixes the authoritative debit at109569.05203845631 seconds including180seconds reservedclosuretail, leaving15323.433724658738. `independent_closure_verification.json` confirms arithmetic, preservation and processabsence.

## Scientific conclusion and next decision

No new scientific conclusion is possible. The v154 frontend comparison remains unperformed for all three new simple fits; the retained custom controls and all earlier negative findings remain unchanged. This failure does not show that the model cannot become profitable.

The highest-value next task is a narrowly scoped repair of the integrity-check/payload-guard interaction, with a pure subprocess regression exercising the actual ordered startup verification and asserting that protected payload access and predecessor writes still fail closed. Broadly allowing ancestor binaries or disabling the guard is not an acceptable shortcut. No new architecture, feature or training experiment is justified by this incident. A new reviewed recovery/budget decision is required before another launch; no automatic retry is authorized.

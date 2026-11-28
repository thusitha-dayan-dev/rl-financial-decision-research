# Reward-alignment implementation — complete, not launched

**Implementation and primary technical readiness passed. No market training or market inference has started.** The next scientific work is the six-cell comparison in the unchanged [design](../reward_alignment_design/protocol.md), not another reward sweep or synthetic learnability study.

## Implemented behavior

- Research-local [MandateEnv](adapter.py) adds the unnormalized time-to-go field, selects only starts with a complete contiguous mandate, and uses true settlement at exactly 1,024 transitions. Native TP/SL/liquidation precedes final settlement; already closed/flat positions are not charged again. Sampling-limit bootstrap is absent at the genuine mandate end.
- Both arms keep the cost-inclusive raw log-equity reward with fixed divisor one. The [normalizer](adapter.py) updates only observation statistics; return-RMS does not adapt, reward clipping at ±10 is not applied, and account/clock fields retain their fixed scale. The inherited insolvency floor and raw ±1,000 reward clipping remain.
- [PPO factory](runner.py) changes only gamma (.999 versus 1) between arms. Both use 82 observations and **488,740 parameters**. Ordinary native recurrent collection/GAE/PPO losses remain in use. The update wrapper supplies telemetry only.
- [Fit/evaluation/readout](study.py) implements paired initialization, actual entry/occupied support and unique eligible timestamps, reset schedules, exact final endpoints, saved pair hashes, 19 mandates per stream, long/short/funding accounting, HOLD references, repeats and the prescribed gate order. It reports costs and separate-account PnL without pretending mandates form one compounded account.
- [Controller](controller.py) serializes the fixed 102 jobs: six fits plus 96 evaluation passes. Existing resource/clock primitives are reused, including five-hour / twenty-minute cooling; no healthy-fit wall-clock timeout, automatic retry or partial-cell resume. A missing/stale readiness receipt refuses launch before creating a run. Failed workers stop dispatch. A completed worker disappearing during a resource check is handled as a process-exit race rather than automatically called a scientific crash.

The old CLOSE import chain could not safely be reused unchanged: its pinned root source identities predated the fee correction. Instead, this implementation binds the current parent source and statically reuses the reviewed gap-execution methods. Their full method ASTs match the original v176 methods; no historical guard is disabled or bypassed. Model/reward/PPO production sources were not edited.

## Completed verification

| Scope | Result |
|---|---|
| Initial generated integration | Exact 1,024 endpoint/reward telescope; final TP/SL, flat, short, insolvency; gap refusal; clock; paired weights; GAE masks; fixed rewards; reload checks passed |
| Final changed-path integration | Recorder plus native update count, GAE, paired tensor/reset schedules, actual model/normalizer pair saving, 19-window aggregation, repeat paths, long/short/funding ledger mutation rejection, HOLD and classification checks passed |
| Full saved-readout fixture | All 102 job receipts, 96 passes, 19 files per pass and 18 repeats checked on synthetic saved arrays; invalid endpoint rejected even when its file hashes were refreshed |
| Controller checks | Missing readiness refused before data/process creation; a simulated failed worker halted dispatch after one call |
| Research access compatibility | 13 focused tests and all 9 existing access tests passed |
| Timestamp-only preflight | Exact TRAIN/transform hashes; 132,938 TRAIN timestamps; 72,109 eligible fitting starts; all 57 fixed evaluation windows contiguous; no reserved-calendar overlap |

**Total actual generated execution, including failed attempts: 1,438 environment transitions and eight Adam calls**, below the 2,048/64 allowance. The 8,159,232 transitions reported inside the all-job synthetic readout fixture are deliberately fabricated accounting inputs, not real fits/evaluations and not charged as executed market work. No old model was loaded. Only disposable generated models were constructed/updated/reloaded.

Receipts: [initial checks](generated/checks.json), [final integration](generated/final_checks/result.json), [saved/controller tests](generated/saved_checks/result.json), [timestamp preflight](data_preflight.json), [implementation verification](implementation_verification.json), [source/runtime manifest](manifest.json). The manifest binds project source, relevant runtime modules/package versions and completed proof files; it is not a claim to hash every installed binary or dependency.

Retained issues corrected during development:

1. Pandas timestamps can have units other than nanoseconds: the new start selector now explicitly converts to ns before comparing the 15-minute interval. First attempt used zero transitions.
2. The generated reward oracle initially divided float32 values rather than the environment's explicit Python floats. Its precision mismatch was fixed; that attempt used one transition. No reward formula was changed to satisfy the test.
3. AST equality initially detected copied docstring indentation only. Restoring the original docstring made the static equality exact; no execution transitions occurred in that attempt.
4. The machine has no pytest in this interpreter. The access tests use the available standard-library unittest runner; 22 tests passed. No package installation was needed.

## Access-reader compatibility fix

The first timestamp admission failed **before payload reading** because the current registry contains completed carry-study roles/purposes that the older global validator rejected while validating unrelated records. [Original failure](data_preflight_failure.json) is retained.

The minimal repair in [research_access.py](../../research_access.py) recognizes the two existing scoped-record schemas and validates their provenance. Its caller still accepts **only `development`**; carry files cannot be opened through that purpose, unknown roles/purposes still fail, and TEST/reserved/escaped/alias paths remain denied. This is a research utility compatibility change, not a reward/environment/PPO change or a new access grant. The registry itself was not altered. Exact previous reader/manifest/readiness bytes are preserved in [access_compatibility_mapping.json](access_compatibility_mapping.json). The initial blocked receipt remains historical; the current readiness receipt supersedes it explicitly.

The subsequent preflight read only the TRAIN timestamp column and schema. Whole-file cryptographic hashes also checked TRAIN and the inherited transform; no price/feature outcome columns were interpreted, no policy ran and no protected data was used. No separate alpha inference follows from contiguous timestamps.

## Current decision and practical limits

Technical readiness is recorded in [launch_ready.json](launch_ready.json). The actual market run directory does not exist at closure, and process inspection found no Python worker/controller. No collector, unrelated process or live order was touched. Root status and README now point here, with exact previous root bytes preserved.

**Next task: execute the one registered D/U comparison, High priority within the reward branch / High thinking level for readout.** Future command, from the project root:

```powershell
python -B -u -m research.reward_alignment_execution.runner run
```

This command has not been run. Resource admission is checked at execution time; a readiness receipt is not a guarantee that free RAM will remain sufficient or that a run cannot fail. The fixed six 1,048,576-step endpoints and original decision criteria remain binding. Standing user research authorization persists; no renewed permission is requested by this completed implementation stage.

Review scope is primary code review plus generated integration and saved-array verification. No independent review of this new implementation is claimed. Previous independent reward reviews retain their already completed scopes; they do not certify these new files. Generated tests establish mechanical behavior, not profitable learning, market convergence or a root-cause claim. A real completed comparison will still need its saved endpoint/accounting/repeat verification before an economic conclusion. All prior negative classifications remain unchanged.

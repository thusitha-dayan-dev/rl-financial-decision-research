# v4.98 — Tree-capacity runner ready, not started

2026-10-13. Implementation, synthetic tests, independent implementation review, guarded no-fit preflight and independent readiness review are COMPLETE. **The exact registered comparison is ready to run; zero candidate fits have started.** This stage implements the [reviewed v4.97 protocol](../version4.97_tree_capacity_protocol/protocol.md) without changing its gates or inherited source files.

## What is ready

Four new modules separate numeric scoring, guarded data/baseline preparation, the bounded runner and independent numerical verification. The candidate changes only max_leaf_nodes from 7 to 2; twelve frozen scalar baseline estimators are reused and exactly twelve candidate estimators are permitted. All candidates must be saved before outcome scoring. Shuffled optimization loss is reported separately from true-label forecast error. Both forecast and economic rules remain required for a development lead.

The [independent implementation review](prelaunch_review.md) has no blocking findings. The combined targeted suite passed **64 tests**: 35 new tests plus 29 inherited data/runner/access checks. Tests cover costs/funding/timing, ties/HOLD/support, pooled errors, paired bootstrap, source/path tampering, interruption/cap refusal, independently recomputed reports and constant-prediction numerical edge cases. This is a targeted suite, not a claim that every legacy project test was run.

The [no-fit preflight](registered_run/preflight.json) completed with zero fits. It replayed all twelve saved baseline models across eighteen paired stage prediction files, verified all frozen transformations/memberships/shuffle/targets, rebuilt both cost scenarios from guarded TRAIN prices and funding, and checked independent literal cash arithmetic. Current runtime matches baseline. All 130 inherited source files remain byte-identical; current source closure contains 143 entries. Five prepared artifacts and 59 baseline artifacts were hash-verified. Hindsight profitable opportunities exist in each fold; this is feasibility only, not evidence the model can predict them.

[Independent readiness review](launch_review.json) is complete. Its scope is actual byte hashes plus source/runtime/metadata checks; it relies on the reviewed preflight for functional inference and literal market calculations instead of repeating them. There is no pending review debt within that scope.

## Next runnable command

From `D:\Project\Final-ml`:

```powershell
python experiments/tree_capacity.py run
```

This starts the single bounded stump comparison, not production PPO or another full neural training batch. To inspect progress from another terminal:

```powershell
python experiments/tree_capacity.py status
```

The persistent combined budget has used 17.998 active seconds and has about 3,582 seconds remaining for fits, scoring, replay and independent numerical verification. Total ceiling is 3,600 seconds and each scalar fit has a 600-second ceiling; these limits are not an ETA or guarantee of completion. The five-hour cooling threshold is unreachable under this smaller cap.

If a fit is interrupted, keep its files and inspect status: the runner refuses to silently retry an unreceipted tree. If scoring has finished but verification was interrupted, the fitting-disabled command is `python experiments/tree_capacity.py verify`. Once complete, repeating run is rejected. Completed verify checks bound artifact hashes without rewriting its original numerical/replay receipt.

No candidate result or economic conclusion exists yet. Earlier neural NO_GO and PPO sampled-risk failures remain unchanged. Only consumed TRAIN was accessed; protected outcomes, collector restart, live orders and deployment remain outside this work. See [completed-work ledger](completed_work.md), [readiness snapshot](readiness_snapshot.json) and [parent integrity](parent_integrity.json).

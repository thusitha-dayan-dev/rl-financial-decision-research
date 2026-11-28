# Ready-to-run entropy comparison

Preparation complete. The full training batch has **not** been started.

From `D:\Project\Final-ml`, in the existing Python environment, run:

```powershell
python experiments/entropy_comparison.py run
```

No config edit or separate evaluation command is needed. Keep the computer awake
and the terminal open. Approximate duration is 21-26 hours including scheduled
breaks, based on the previous local run; this is not an ETA guarantee.

## Automatic cooling breaks

After five hours of active worker time, the runner saves a verified checkpoint
at the next completed PPO update and pauses computation for 20 minutes. It then
continues in the same process with model, optimizer, simulator and RNG state
still in memory. The clock spans sequential cells and includes evaluations;
an evaluation already in progress finishes before the next break boundary.
The update/evaluation boundary can delay the break slightly beyond five hours.

This is a training pause, not Windows sleep. Keep Windows awake and the terminal
open. GPU allocations remain in memory while this process stops computing;
other applications can still use the GPU. Scheduled breaks are not temperature
monitoring or a guarantee against overheating.

`rest_state.json` and the `status` command show accumulated active time,
completed breaks and the scheduled return time while cooling. Active time is
saved at update and worker boundaries, so an abrupt crash can lose the time
since the last boundary. Normal pauses do not count as resumed training.
If interrupted during cooling, rerunning the same command waits only for the
remaining scheduled rest, then uses the usual checkpoint recovery rules.

## What runs

The runner compares entropy coefficients .03 and .003 with paired seeds 42, 43
and 44. All other learning, observation, environment, funding, cost and data
settings are held fixed. Runs execute sequentially, one GPU job at a time.

The existing version4.11 .03/seed42 final model passed exact recipe/source/data
verification and is reused. Its **final** snapshot is freshly evaluated on
validation; the earlier 2M checkpoint's score is not substituted. Five new
2M-budget models are trained, with the same scheduled validation callbacks as
the baseline, followed by exact final-snapshot evaluation.

All final snapshots must have **2,015,232** timesteps: 2M rounded to 123 complete
16,384-transition PPO rollouts. No best-checkpoint selection is used for the
primary comparison. The held-out test is hash-registered for artifact integrity
but is not evaluated. Models with negative returns are reported, not discarded.

## Outputs and progress

- `logs/<arm>_seed<seed>.log`: live per-cell training/evaluation logs.
- `workspace/models/<arm>_seed<seed>/`: isolated models and paired normalizers.
- `results/<arm>_seed<seed>/`: exact final validation metrics, trades and equity.
- `status.json`: current cell/stage.
- `comparison.md` and `comparison.json`: generated when all six cells complete,
  with paired seed deltas and every arm's return/drawdown/trade count.

Check current status in another terminal:

```powershell
python experiments/entropy_comparison.py status
```

Initially all six cells appear pending because even the reused baseline still
needs its exact final evaluation. It is not retrained.

## Stop and restart

Use Ctrl+C to stop. Start again with the same `run` command. Completed cells are
hash-verified and skipped. Interrupted cells recover from verified post-update,
rollout-aligned checkpoints; this avoids mismatched final training budgets.
Recovery saves occur after the first rollout and then when a completed update
crosses another 100k-step boundary. Recent work since the last safe checkpoint
may need repeating. A failure stops the batch rather than silently skipping a cell.

Recovery does not restore simulator or process RNG state; it is not bitwise
identical to uninterrupted training. Every resumed cell is flagged in results.
Do not use the original generic mid-rollout checkpoint for this comparison.
If interrupted before any safe checkpoint is completed, an artifact-free cell
can start fresh. Unpaired/corrupt artifacts cause a clear failure for inspection.

OS file locks prevent concurrent batch or duplicate-cell runs and automatically
release when the process ends; the presence of the lock file alone is harmless.

## Provenance and limits

`manifest.json` pins Python/package versions, runner and production source hashes,
dataset manifest, baseline pair and run matrix. Changing them after preparation
stops the runner. Do not edit `config.py` or production code during the batch.
The original baseline did not record full package/hardware metadata, so its
historical runtime equivalence cannot be proven despite identical recipe/data/code.

The original `models/version4.11` and production config are not overwritten.
This experiment tests a hypothesis; reducing entropy is not a demonstrated fix
or profitability guarantee. Flat/no-trade return zero remains the economic reference.

## Preparation verification

- 77 regression tests passed, including comparison guards and four break-clock tests.
- Six-cell smoke batch passed with actual production training/evaluation code,
  two workers, 128-step rollouts and a 512-step endpoint per cell.
- First smoke cell deliberately interrupted after a complete 256-step update,
  then resumed to 512. The second full invocation verified/skipped all completed
  cells without modifying model ZIPs.
- Shortened cooling intervals exercised actual checkpoint-save, pause and
  automatic continuation in the six-cell smoke batch.
- All smoke fixtures came from training rows. They are integration evidence only.
- Real preparation verified baseline reuse and five remaining new training runs.

Evidence: `smoke_verification.json`, `readiness.json`, the isolated `smoke/`
directory, and `../entropy_comparison_tests.log` / `../entropy_comparison_smoke.log`.

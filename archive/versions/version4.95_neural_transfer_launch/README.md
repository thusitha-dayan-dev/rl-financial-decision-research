# v4.95 — Windows writer recovery and resumed neural-transfer run

2026-10-13. This continuation repairs a transient Windows file-sharing failure from the first registered v4.94 run and resumes that same run. It does not change the protocol, labels, models, data split, gates, or six-hour budget.

## Result so far

The first process failed while atomically replacing `registered_run/budget.json`; the read-only terminal monitor could briefly hold the file during the runner's per-update write. The valid checkpoint remained at `simple_f0_s42_signal`, update 1024/2048. The code now retries transient `PermissionError` replacements and persists budget snapshots at transitions or at most every two seconds, while checking caps in memory before/after every optimizer update.

The 26 focused neural-transfer tests pass. An independent reviewer reran the 14 runner tests, verified the checkpoint hash, examined the budget/cap behavior, and approved continuation after receipts were refreshed. The exact pre-change preflight/review/launch records, budget and checkpoint files are preserved with hashes in `baseline/continuation_state_20261013/`. The continuation preflight binds 130 source hashes, five unchanged prepared artifacts, the checkpoint, and the cumulative budget snapshot.

The same registered run resumed from the checkpoint. At the latest check, the live monitor was open, the simple signal and simple null controls were complete, and the custom signal control was fitting. The budget had charged about 855 active seconds including conservative downtime charging. No market fitting had started. Use `python experiments/neural_transfer.py status` for current counts and budget.

## Run controls

The watch terminal is `watch_run.ps1`; it checks for duplicates, launches the bounded run once, and displays saved state every ten seconds. Logs and process identity are stored in this folder. Closing the monitor does not intentionally stop the training child. Do not launch another run.

The original limits remain: six active hours total, 45 minutes per neural fit, cooling for 20 minutes after five active hours. The runner's per-update cap checks remain active; a resumed run charges downtime conservatively from its last persisted wall timestamp.

## Review boundary

The independent review addressed only the Windows writer mitigation, current source hashes, checkpoint and budget continuity. It did not repeat protocol/data/model review or access market, validation, test, or September rows. The original v4.94 protocol and review remain the governing scope. Remaining non-blocking hardening notes: retry exhaustion can leave a temporary file, and `Budget.close()` could mask an earlier persistence error if disk replacement continues failing.

See [continuation review](resume_review.md), [continuation preflight](continuation_preflight.json), and [original v4.94 protocol](../version4.93_neural_transfer_protocol/protocol.md).

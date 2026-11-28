# v4.94 — neural transfer runner

2026-10-13. Implements the fixed [v4.93 protocol](../version4.93_neural_transfer_protocol/protocol.md) in isolated research modules. Production PPO/environment/config files remain unchanged.

## Completed

- Guarded TRAIN-only preprocessing, exact memberships/labels and fit-only scaling.
- Simple/custom 32-frame supervised models, paired RNG and exact checkpoint resume.
- Fixed tree/neural cell inventory, persistent time budget, cooling and duplicate-fit protection.
- Saved-prediction replay plus independent scalar numerical/decision checks.
- Independent source review: five findings resolved, 24 focused tests passed by both implementer and reviewer; 43 relevant regression tests passed.
- Actual no-fit preflight passed: original TRAIN fingerprint and reference labels/memberships agree, 60 ordered features, five prepared artifacts, 130 source pins, about 16.5 active seconds. No registered fits were performed.

See [review](review.md), [preflight receipt](registered_run/preflight.json), [progress](progress.md) and [completed-work ledger](completed_work.md). The original root guidance is preserved under `baseline/` and checked through [parent integrity](parent_integrity.json).

## Single experiment

Once the successful preflight's exact hash is covered by `launch_review.json`, the command is:

```powershell
python experiments/neural_transfer.py run
```

The runner first trains four generated adapter controls. It fits market models only if both signal controls reach the fixed 90% skill gate and null controls meet their fixed gate. Failure closes this recipe before market fitting; no automatic hyperparameter retry. If they pass, it executes the registered 24 market neural fits and 12 scalar tree fits, then verifies all endpoints and results. This is a new supervised diagnostic, not production PPO retraining.

Maximum six active hours for the entire study, including preflight/evaluation/numerical verification; 45 minutes per neural cell. A 20-minute cooling pause applies after five active hours. These are ceilings, not measured estimates. If a tree worker reaches a cooling boundary or is interrupted, the study stops incomplete rather than running through cooling or silently duplicating the fit. Neural resume uses exact saved model/optimizer/RNG/cursor with cumulative time preserved.

Status command:

```powershell
python experiments/neural_transfer.py status
```

It shows completed/remaining cells, current stage, active/cooling time and saved errors/verification. Reusing `run` cannot restart a closed experiment. `verify` uses the same remaining time budget and performs no fits; do not repeat it unnecessarily after a verified completion.

## Limits

No current result from this study exists yet. Forecast skill is not profit, and the earlier PPO sampled-risk gate remains failed. The collector stays stopped; VAL/TEST/September outcomes are excluded. Native Windows hard-parent-death watchdog behavior is not verified end to end; the separate durable attempt marker prevents automatic duplicate tree fitting even if watchdog behavior differs.

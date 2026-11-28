# Recurrent entry-mask pilot

Completed 2026-09-30: both arms reached 262144 steps. Final validation returns
were -23.111% without masking and -30.410% with masking. See
[completion_review.md](completion_review.md) for verification, frozen-policy
diagnostics and the decision not to promote masking or extend this pilot blindly.
The subsequent [entry-credit audit](entry_credit_audit/report.md) is also complete:
98304 fresh training-data transitions, with model weights unchanged.

This isolated pilot compares masking off/on using the same recurrent policy adapter,
seed 42, entropy .03 and 262144 transitions per arm. Each arm runs 16 complete
16384-transition PPO rollouts. It does not replace production configuration.

The only policy change forces HOLD when a position is already open or post-exit
cooldown remains. All market bars, recurrent updates, funding, protective exits,
rewards and critic training remain. Available entry states retain all three actions.

The adapter guards the 60-market/17-account, single-position schema. It is not
compatible with older models or alternate normalization. Adapter source hashes
and mask mode are bound to model contracts; on/off models cannot cross-resume.

## Commands

From the project root:

```powershell
python experiments/action_mask_pilot.py status
python experiments/action_mask_pilot.py run
```

Do not launch a second run while the current process is active. The same run
command resumes verified completed-update checkpoints and skips verified results.
Every completed update saves a paired checkpoint. Recovery restarts simulator/RNG
state and is flagged; normal 5-hour/20-minute cooling pauses preserve live state.

Sources, data manifests, baseline hashes and Python/package versions are pinned.
Do not edit the adapter or runner during the pilot. A changed source fails closed.

## Outputs

- `status.json`: batch phase and active arm.
- `logs/arm_0.log`, `logs/arm_1.log`: worker output; the parent launch log also captures output.
- `workspace/models/`: new models only, normalizers, checkpoints and TensorBoard logs.
- `telemetry/`: one record per completed optimizer update, including entry eligibility,
  blocked non-HOLD actions, sampled entropies and finite PPO losses.
- `results/`: exact final validation on the existing validation split.
- `comparison.md` / `comparison.json`: both arms and mechanistic metrics.

Scheduled production evaluation at 250000 transitions is retained. The primary
endpoint is the final 262144 snapshot, not the best intermediate checkpoint.
Held-out test hashes are registered for integrity; test performance is not evaluated.

## Verification

84 regression tests passed. Seven adapter tests cover original-policy equivalence
when off, available/blocked states, collection/evaluation/inference, actor and
critic gradients, recurrent sequence ordering, save/reload and real-environment gates.
Both 512-step smoke arms completed; masked interruption/recovery and completed-result
reuse passed. Smoke returns are not performance evidence.

This short single-seed pilot tests a learning-efficiency hypothesis. Removing
redundant actions does not establish a profitable signal. Do not automatically
extend to 2M steps based on its result. See the prior diagnostic report at
`../version4.12_entropy_comparison/matched_policy_probe/report.md`.

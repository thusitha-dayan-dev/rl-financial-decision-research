# Entry-state critic weighting comparison

**Completed:** both full runs reached 262144 steps without recovery. Baseline
return -23.111%, balanced critic return -30.072%; balanced weighting was not
promoted. See [completion_review.md](completion_review.md) and
completion_verification.json for post-run checks and interpretation.

Two fresh seed-42 runs, 262144 transitions each. Baseline uses the original global
non-padding mean squared value error. The comparison gives eligible and blocked
states equal group weight: 0.5 * mean eligible MSE + 0.5 * mean blocked MSE. If
only one group exists in a recurrent minibatch, use that group's mean. Padding
never contributes. Value coefficient remains 0.5.

Both policies are **unmasked**, preserving the production actor. Entropy .03,
global advantage normalization, gamma/GAE, network, dropout, historical funding,
execution costs, data and 8-env/2048-step/2048-batch/10-epoch geometry are unchanged.
The experiment tests critic coverage; it is not a diagnosed profit-restoring fix.

## Run from the project root

```powershell
python experiments/critic_weight_comparison.py run
```

The command trains the baseline followed by the balanced model, evaluates both
exact final snapshots on validation, and creates comparison.md/json here. No held-out
test performance is used. The scheduled 250000-step evaluation remains; the primary
endpoint is 262144, not a selected best checkpoint. For status:

```powershell
python experiments/critic_weight_comparison.py status
```

If interrupted, rerun the same run command. Only verified post-optimizer paired
checkpoints can resume. Recovery restarts environment/RNG state and is marked in
the result, so it is not bitwise equivalent to uninterrupted training. Finished
verified arms are skipped. Do not start duplicate runs or edit pinned sources.
If final serialization was interrupted, partial files are preserved under
incomplete_final and a verified checkpoint is used to finish the save/run.
The comparison report explicitly flags any resumed arm.

The existing 5-hour active / 20-minute cooling schedule remains, shared across
the two arms. It pauses work rather than suspending Windows; keep the computer
awake. Recovery checkpoints are saved after each complete optimizer update.

## Implementation and guards

The isolated adapter replaces exactly one value-loss expression in a reviewed,
SHA256-pinned installed RecurrentPPO.train method. Other algorithm logic is kept
verbatim. Both arms use the adapter. Original model type is preserved for recurrent
evaluation. No site-packages or production source is edited. A library/source
change fails closed rather than silently patching another method.

Saved model metadata includes weighting mode, adapter hash and upstream method
hash, and the experiment contract distinguishes the two recipes. The controlled
runner is required for resumed training to reinstall the isolated hook.

Telemetry records entry eligibility, losses and critic MSE/explained variance split
by eligible/blocked states on each **pre-update** rollout. Optimizer metrics include
repeated minibatches and should not be confused with independent critic validation.
GAE targets are bootstrapped and policy trajectories differ between arms. Improving
critic fit alone is insufficient: inspect real-cost return, drawdown and turnover.

## Verification and readiness

See readiness.json for the final preparation record and smoke_verification.json
for the smoke experiment. The smoke runs are 512 steps per arm using existing
TRAIN-only fixtures, not profitability evidence. They include balanced-arm
interruption/recovery, cross-arm contract rejection, and no model mutation when
completed results are reused. Tiny cooling intervals exercise automatic resume.
The final-save interruption path is also exercised by injecting a partial ZIP
and confirming recovery preserves the incomplete file for inspection.

Tests cover analytic weighting gradients, padding, empty-group fallback, save/load
guards and bitwise baseline equivalence to upstream through actual GRN-dropout
optimizer updates, including Adam state. The readiness record describes the
earlier preparation state; full runs have since completed. No automatic long
training or production promotion follows from a
single pilot result.

Previous audit: ../version4.13_action_mask_pilot/entry_credit_audit/report.md.

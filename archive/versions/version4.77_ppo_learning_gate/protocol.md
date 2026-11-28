# Fixed-budget immediate-cue PPO learning gate

This is a bounded extension of the v4.33 reduced rollout recipe, not production
market training. All inputs are generated synthetic77-dimensional observations.
Signal target is the observed3-class cue; null target is an independent RNG.
Reward is+1/-1 with32-step terminal episodes. No market data, test, September,
collector or production checkpoints are used or changed.

Nine fresh cells: custom_signal, flat_signal, custom_null × seeds42/43/44.
65,536 training transitions/cell;589,824 total. CPU one Torch thread. Four
environments, rollout128/env, batch128, epochs4; lr3e-5, gamma.999, lambda.95,
clip.15, entropy.03, value.5, maxgrad.5, targetKL.05, Adam weight decay1e-4.
Architectures and normalization exactly match the pinned v4.33 parent helpers.
No changes selected from v4.76 clone responses. Frozen checkpoints after updates
at0,16,384,32,768,65,536, each with its own normalizer and final optimizer state.

Evaluate16,384 transitions/stream in16envs at each checkpoint, with normalizer
frozen and raw reward. Deterministic stream seed10,000,000+seed*100 and sampled
stream20,000,000+seed*100; sample actions using independent fixed RNG. Restore
Python/NumPy/Torch RNG and policy mode after evaluation. Verify the cue oracle
from normalized inputs before fitting and at every endpoint; signal100%, null
accuracy<=.38. Check episode reset and reward/target alignment. Save probabilities,
actions, labels, starts and input hashes, with separate deterministic/sampled
metrics. Training inputs must match between arms within a seed.

Final signal gates per seed: deterministic accuracy>=.90 AND correct-target
probability>=.80. Null deterministic accuracy and target probability<=.38;
sampled accuracy and oracle null checks must also remain<=.38. Passing both
signal architectures plus null across all seeds clears only this easy task.
Mixed/failed outcomes are reported per architecture; no best-checkpoint selection.
Nonfinite values, invalid oracle/reward/reset or paired inputs invalidate the
harness. Incomplete final pairs or numerical verification cannot pass.

Six active compute hours including fit/evaluation/replay;20min cooling after5h
active. Stop fitting at completed update and evaluation at completed vectorstep;
report one-unit overshoot. Hash/status closure after cap is allowed, expensive
verification is not. Fixed endpoints, no automatic budget extension, no hidden
resume that loses optimizer/RNG state. Output locking and no overwrite.

Review refinement before first launch: preserve interrupted completed-update
model/normalizer plus actual step/Adam counts, and completed evaluation vector
steps in partial NPZ. A final-trained model lacking evaluation/replay is
incomplete_verification. Saved-array arithmetic executes inside the shared
budget in bounded checkpoint-file units; stopping may overshoot by that single
unit as well as a training update/evaluation vectorstep. Report actual overshoot.

Main run verifies final saved pairs numerically and saved-array arithmetic before
final completion under the same active clock. CLI verify checks hashes and
metadata receipts after completion; it performs no extra numerical replay/model
inference. Any separately requested inference replay
must be registered and budgeted explicitly.

## Operational recovery, 2026-10-08

The initial process completed custom_signal_seed42 and flat_signal_seed42, then
failed with Windows WinError5 replacing budget.json during custom_null_seed42's
zero-step evaluation. That third cell had no optimizer updates. Preserve all
51original files and initial source/tests/protocol under their saved SHA256s.

Add bounded atomic-write retry (10attempts, capped0.5s wait) and throttle progress
file replacement to at most once/10active seconds, while checking budget at every
boundary as before. This changes monitoring robustness, not learning or selection.
Explicit `recover` creates recovered_run, verifies the original pinned recipe and
source snapshots, copies only the two completed verified cells, replays their
final model/normalizer pairs under the shared remaining budget, and trains the
remaining seven fresh cells at their original fixed seeds. No arbitrary partial
optimizer resume. Prior314.51233379985206active seconds count toward the same6h
cap and5h cooling threshold; no extra training transitions or budget extension.
Saved-file copying/reverification time also consumes the new active clock.

CLI verify targets recovered_run. Final independent saved-array review uses
scratch/v477_independent_verify.py; record its active duration in addition to
the runner's duration and keep total under the same6hcap. It never fits or loads
models. If no time remains, that review stays pending rather than claiming pass.

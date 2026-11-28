# Shared critic gradient isolation — registered before results

Use all twelve frozen v4.38 rollout buffers: custom_signal, flat_signal,
custom_null; seeds42/43 and replicas0/1. No data collection. For each buffer
compare full PPO against a single intervention: detach features at the critic
LSTM input during the ordinary PPO train call. Keep critic-exclusive learning,
actor/entropy paths, values in the first forward pass, rewards, advantages,
returns, minibatch ordering, dropout RNG, starting parameters and Adam state
unchanged. Every variant starts independently from its original v4.33 pair.

One four-epoch train call per variant, original batch128 and settings. Hook
critic LSTM inputs without copying or editing SB3's train implementation.
Run full and blocked variants on all12 buffers, including flat controls (no
trainable feature extractor: intervention must have exactly zero effect).
Measure correct-action probability on the identical frozen6,144-step eval
stream, parameter/optimizer hashes, and actual updates; save predictions.

This estimates the total local effect of removing the critic gradient route
under the existing Adam history and global norm clipping. Clipping scale and
later values/gradients may change as a consequence. Critic contributions
already stored in Adam moments are not erased. A null result cannot rule out
longer-term interference or interference during early training.

Require full-PPO exact reproduction of v4.38 final weights, optimizer state,
metrics and evaluation arrays. Require identical initial weights/optimizer,
same minibatch signal summaries, same step counts, same evaluation inputs,
and exact flat-control equality. Unit test blocked shared critic gradients,
unchanged actor/entropy and critic-exclusive gradients on the first identical
forward pass, unchanged outputs/dropout draws, and hook cleanup on failure.

Interpretation: report per-cell paired probability differences in percentage
points; consistent positive effects in all four custom signal cells support
local critic interference, but only if they are distinct from numerical noise
and assessed alongside null control. No significance, learning-curve or
profitability claim from two seeds/two rollout replicas. Mixed/negative effects
do not justify production unsharing. Do not select seeds or extend budgets.

Pin script/tests/protocol/SB3 policy source and all parent sources/artifacts.
Save final policy+optimizer hashes and evaluation arrays; replay all24 variants
from frozen inputs to verify exact reproducibility and output hashes. Preserve
collector and original model files. Single CPU thread, one run lock, existing
five-hour/20-minute cooling arrangement if necessary. No production edits,
market datasets, held-out test access, external orders or full retraining.

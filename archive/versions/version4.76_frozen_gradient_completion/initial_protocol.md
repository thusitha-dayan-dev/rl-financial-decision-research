# Frozen-gradient completion

Complete the exact original v4.34_gradient_attribution/protocol.md in a new
output folder without editing its history. Six v4.33 saved model/normalizer
pairs, one512-transition synthetic rollout each (4x128), four128-transition
minibatches, eval/train modes and three one-step variants =144 discarded clones.

Collection seed2,000,000+seed*100; minibatch ordering3,000,000+seed;
dropout seed4,000,000+seed+batch. Keep Adam moments/weight decay. Modes do not
change parameters. Full clipped, full unclipped and actor+entropy clipped
steps use cloned Adam state. Verify the first train minibatch via installed
PPO train interception before optimizer mutation. Compare gradient sums and
preserve source weights/optimizer state and checkpoint bytes.

Supplemental probability/KL measurements use fixed batch observations and
initial recurrent states in eval mode for every alternative. These are local
responses, not fresh generalization or a hyperparameter-selection criterion.
Report sampled-action probability (not correct-cue probability) and full
distribution KL; the separate forthcoming learning control measures correctness.

Save all batches and rollout actions/targets/rewards plus metadata, source/pair
hashes, metrics and deterministic replays. No market paths, model fitting,
source/checkpoint overwrite or production hyperparameter promotion. Repeated
verify replays discard their144 clones too and do not create additional arms.

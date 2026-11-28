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

Review correction: initial registered_run completed the clone comparisons and
replayed, but omitted saved component/group norms and shared actor/critic cosine;
its verifier also needed exact unique topology and zero-parent-update checks.
Preserve that exploratory output plus initial_runner.py; it is not the accepted
completion. reviewed_run repeats the same fixed seeds/batches with those report
and integrity corrections only. No hyperparameters or selection gates changed.

Final review additionally requires verify-time rollout shape/reward alignment
and128-valid-row checks. second_runner.py/reviewed_run are retained as the
intermediate version. accepted_run is the sole accepted output for the final
runner. The repeated144-clone executions correct reporting/verification defects,
not a search over optimizer choices. Parent model updates remain zero throughout.

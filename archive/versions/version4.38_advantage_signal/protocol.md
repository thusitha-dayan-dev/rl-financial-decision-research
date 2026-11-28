# Synthetic reward-to-advantage and actual update probe

Frozen before collection/updates. Use all six v4.33 final model/normalizer
pairs: custom_signal, flat_signal, custom_null, seeds42 and43. Two independent
512-transition rollouts per pair, each starting from the same saved parent
parameters and optimizer state. Collection seeds 5,000,000+seed*100+replica.
No market data or live collector data. No new hyperparameter search.

Record complete rewards, normalized rewards, values, observations, actions,
targets, episode starts, dones, stored advantages, returns and final bootstrap.
Independently reconstruct GAE (.999 gamma/.95 lambda) and verify its arithmetic,
reward/target alignment, terminal resets and normalization's reward sign.
Describe correlation and mean separation between correct versus incorrect
actions for raw rewards, normalized rewards, GAE, and actual minibatch-centered
advantages. GAE is not required to have positive sign on every correct action.
Counterfactual gamma=0 advantages (r-V) are diagnostic arithmetic only; no
training uses them. Reward normalization and values remain fixed in that check.

On a disposable model copy run exactly one ordinary RecurrentPPO.train call,
four epochs and batch128 using original settings, dropout, Adam state and norm
clipping. Fix update RNG to 6,000,000+seed*100+replica. Record actual optimizer
steps, valid minibatch rows, actor/shared/critic parameter displacement and
before/after probabilities on the same frozen 6,144-transition evaluation
stream and same post-collection normalizer. Null evaluation preserves independent
hidden targets. Labels are used only by measurement, never the optimizer.

This measures local learning dynamics at trained synthetic checkpoints, not a
new learning curve or a market-return comparison. Two rollout replicas per
seed are descriptive; do not call them independent trained seeds. Reused
synthetic evaluation is exploratory. Signal correlation loss can be expected
under multi-step returns; neither attenuation nor an isolated bad update is
proof of an implementation bug. Report every cell, including mixed findings.

Save full frozen rollout buffers for exact update replay, normalizers, output
arrays, weight hashes, metrics, source/runtime and parent hashes. Preserve
original model/optimizer artifacts. Verify every cell by reloading the original
parent model, replaying the saved buffer with the same RNG, and matching final
weights, optimizer state, evaluations and measurement metrics. Hash all outputs.
Single-thread CPU, one run lock, standard five-hour/20-minute cooling if needed.
No production configuration changes, orders, test-set access or collector edits.

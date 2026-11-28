# v4.34 frozen synthetic gradient attribution

Approved follow-up to v4.33: measure actor/critic gradients, global clipping and
actual Adam parameter displacement without retraining or changing saved models.

Use all six v4.33 saved pairs, each with one NEW 512-transition synthetic rollout
(4 environments x128), seed2,000,000 + original seed*100. Matched observations;
different policies can sample different actions/rewards. Restore the saved
normalizer, then update its statistics in memory as training would. Reset
episode/return accumulators. No market datasets or protected holdouts.

Freeze each rollout and use its four128-transition recurrent minibatches once,
in both eval mode (dropout disabled) and normal training mode. Minibatch ordering
seed3,000,000 + original seed; dropout seed4,000,000 + original seed + batch.
No optimizer steps on the loaded policy. Each hypothetical Adam step occurs on
cloned parameters and the checkpoint's cloned optimizer state and is discarded.

Reproduce installed RecurrentPPO losses exactly, with padding masks, sample-std
advantage normalization, clip range, weighted entropy and weighted value loss.
Decompose gradients into actor surrogate, entropy and weighted critic, grouped
by shared extractor, actor-only and critic-only parameters. Measure norms,
shared actor/critic cosine, policy-ratio drift, clipping fractions and scales.

On each fixed minibatch compare three one-step counterfactuals with SAME saved
Adam moments: full loss+global clipping, full loss without clipping, actor+
entropy without critic with clipping. Keep existing Adam weight decay. Record
actual parameter displacement by group; raw-gradient attenuation is not the
same as Adam displacement attenuation. Existing momentum/weight decay prevent
attributing the whole displacement to this minibatch's gradient alone.

Verify first training-mode minibatch gradients against the installed PPO train
method, intercepting optimizer.step BEFORE mutation. Check decomposed gradients
sum to the total and saved weights/optimizer/checkpoint files remain unchanged.
Require eval-mode replay ratios near1; record train-mode/dropout mismatch rather
than conflating it with learning. Persist rollout arrays, all metrics, hashes;
recompute results deterministically. No numerical promotion threshold, no claim
that this post-training local diagnostic explains the full original trajectory.

Do not infer profitable trading or choose new hyperparameters from gradient
norms alone. No new PPO training batch, collector restart, source edits to prior
versions, or learning-budget extension. All findings remain synthetic-local.

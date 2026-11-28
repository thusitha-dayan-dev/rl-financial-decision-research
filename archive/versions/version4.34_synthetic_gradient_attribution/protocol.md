# v4.34 synthetic PPO gradient attribution

Read-only continuation of the failed bounded v4.33 learning screen. Use the
six frozen synthetic-only model/normalizer pairs and frozen v4.33 source pins.
Do not adjust hyperparameters, fit weights, read market datasets or affect the
live collector.

For each model/seed, collect ONE fresh 128-step × four-env rollout on the same
registered cue task with fixed random seeds. This is 512 new transitions per
cell, not another training run. Allow VecNormalize's in-memory training stats
to update as they do during collection. Build one 128-item recurrent PPO
minibatch. Save its masked observations, actions, old values/log probabilities,
advantages, returns, episode starts, recurrent states and padding mask. Separately
preserve aligned rollout actions, info targets and original rewards captured
per vector step; verify their immediate +1/-1 reward alignment. Never infer
shuffled recurrent minibatch labels from callback order.

Measure gradients from exactly the installed RecurrentPPO policy, using PPO's
own normalized advantages, clipped policy surrogate, entropy term, value MSE,
and coefficients from the frozen run. Evaluate the same minibatch in:
1. eval mode, to isolate component gradients with dropout disabled;
2. training mode, matching PPO's policy update mode, with dropout seed fixed.

Report raw and coefficient-weighted policy, entropy and critic gradient norms;
shared feature-extractor, actor-exclusive and critic-exclusive slices; component
cosines; combined global norm and the exact scale applied by max_grad_norm=0.5.
Also report old/new probability-ratio error and PPO clip fraction in both modes.
Record parameters and optimizer state before/after; neither optimizer.step nor
any policy update is allowed. A global clip only scales a gradient when the
combined norm exceeds its threshold; norm arithmetic is not a performance test.

Run every registered arm and both seeds exactly once. Preserve all outputs.
Reload each saved model and recompute gradient rows from its stored minibatch.
Match the recorded values, buffers, source/model/normalizer hashes, and verify
parameters remained unchanged. This is attribution for tiny IID synthetic
rewards, not proof of a market-training cause. In particular it cannot replace
the previous full-market gradient audit or prove a future intervention helps.

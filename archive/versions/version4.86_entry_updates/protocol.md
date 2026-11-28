# Registered decision-specific update probe

Approved bounded follow-up to v4.85. Diagnose fresh local PPO learning at all
12final checkpoints: entropy0.03(v4.83) and0.0(v4.85), signal/null x42/43/44.
No new fitted model, production edit, market input or promotion gate.

Load original saved policy and Adam state. Collect one fresh128step x4env rollout
per checkpoint on synthetic roots86,100,000+seed*100, sampling torch/NumPy seed
86,200,000+seed. Episode starts are real, initial recurrent states zero. Exogenous
paths must match across recipes and arms. Policies select their own actions;
rollout outcomes are not held fixed across checkpoints. Each rollout contains
512transitions and exactly8entry opportunities. Small decision sample sizes
limit inference; no seed/rollout resampling if class counts are sparse.

Freeze saved observation AND return RMS (env.training=False), keep norm_reward
True with original clipping/scaling. This is a controlled fresh-rollout diagnostic,
not replay of historical training updates or identical adaptive normalization.
Record raw reward, normalized reward, values, bootstrap value, dones, GAE,
returns, decision/visible/truth labels, exogenous hashes and chosen actions.
Independently reconstruct GAE and reward scaling before measurement.

Use original recurrent buffer sampling: fixed NumPy seed86,300,000+seed, four
minibatches of128valid rows each. Preserve stored sequence states, padding masks,
true episode starts and row IDs; padded rows must not influence losses or counts.
Normalize advantages over all valid minibatch rows using torch sample std.
Split policy surrogate into entry and non-entry contributions with the SAME
all-valid-row denominator. Their gradients sum to the original policy gradient.
Keep weighted entropy/value losses unchanged. Record losses, component gradient
norms and dot products, actor/critic groups, global norm/clip scale, ratio/clip
fraction, approximate KL and original target-KL stopping decision. Compare the
full clipped gradient to the installed RecurrentPPO.train gradient intercepted
before optimizer.step on every minibatch; original Adam performs zero steps.

For each of48minibatches independently measure ONE discarded Adam step from the
same saved optimizer state for three variants: full loss; policy+entropy without
value; entry-policy contribution+entropy without non-entry policy/value. Entry
contribution keeps original denominator (not reweighted to entry count).
144independent cloned steps total, not a sequential epoch. Apply original global
clipping and honor original KL stop (no step if threshold exceeded). No fresh
Adam or learning rate change. Preserve unused-parameter None gradients.

Record before/after probabilities on the SAME recurrent minibatch context,
entry correct-class and sampled-action probability deltas, KL, gradient clipping
and parameter displacement by actor/critic group. These are local teacher-forced
contexts using saved sequence states, not whole-episode evaluation or causal
market returns. Persist normalized observations, row IDs, states and all needed
numeric arrays; cloned weights are discarded and never saved as candidate models.
Hash original policy/Adam and RMS before/after every measurement and collection.

Pin source/tests/protocol/runtime and both parent completion chains. Verify12cells,
48batches,144variant records and512rows/8opportunities per cell. No overwrites or
automatic retries.1800active-second cap includes collection, autograd/clones,
verification and independent numeric review; no extension. Existing5h/20minute
cooling does not trigger. Independent pre-run review and post-run saved-numeric
audit required. Report empty groups explicitly and all seeds/arms; do not infer
absent critic interference merely from disjoint gradients if global clipping or
optimizer memory still couples outcomes. Next intervention requires evidence;
no automatic full training batch after this probe.

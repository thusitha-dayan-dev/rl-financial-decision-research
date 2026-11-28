# Adam shared-extractor memory probe — fixed before results

All12 v4.38 saved buffers; original v4.33 models/Adam state, two seeds and
two rollout replicas per custom_signal/flat_signal/custom_null. No new data.
Two variants per buffer: retained optimizer state versus reset state for ONLY
shared-extractor parameters. Explicit reset removes exp_avg, exp_avg_sq and
step (bias-correction age), plus any other per-parameter state. Adam therefore
starts those parameters fresh. Actor/critic-exclusive state stays unchanged.
This is a combined fresh-state intervention, not isolation of first or second
moments and not identification of which past loss produced the moments.

Use the first minibatch of an ordinary SB3 train call, same saved update RNG
as v4.38. At optimizer pre-step, after backward/global clipping, record exact
gradient hash, initial weights, norm and optimizer state. Reset selected state
only at that point. Stop immediately after exactly ONE Adam step via a private
post-step sentinel exception, removing all hooks in finally. No further batch
or parameter step. Verify baseline first-step weight/Adam state against an
independent ordinary train call with an observer that stops after its first
step. Fixed gradient and clipping must be identical within each pair.

Evaluate each post-step copy on the parent's 6,144 synthetic evaluation stream
and post-collection frozen normalizer. Parent before metrics provide the
baseline. Save output probabilities, weight/optimizer hashes, shared and
exclusive displacement. Require non-shared final parameters and optimizer
state to be exactly equal between arms; flat controls (no shared parameters)
must be identical entirely. Include null controls and report every comparison.

Question: does the stored shared-Adam state change immediate cue learning on
the same clipped total PPO gradient? Consistent positive paired effects in
all four custom signal cells support a local memory effect; mixed outcomes
do not justify a reset. Do not interpret larger parameter movement alone as
better learning. No production reset/architecture changes or profitability
claim; two trained seeds, exploratory synthetic eval, one minibatch per buffer.
Full-loss gradients include critic; a fresh-state effect cannot be attributed
specifically to historical critic gradients. No new train/eval seed selection.

Pin script/test/protocol and complete parent chain. Replay24 variants exactly,
verify artifact hashes, parent preservation, hook cleanup, actual one-step
count, gradient equality, and controls. Single CPU thread and run lock; keep
standard five-hour/20-minute cooling if needed. Preserve collector and test set.

# v4.34 synthetic PPO gradient attribution — completed

Accepted run: `verified_run`. Six frozen v4.33 synthetic policies, both seeds,
one 512-transition rollout each, one saved 128-valid-transition recurrent
minibatch each. **Zero optimizer steps.** All model parameters and optimizer
states remained unchanged.

## Result

On the two synthetic signal/custom-policy minibatches, the weighted critic
gradient was much larger than the policy gradient. The combined L2 norm
exceeded `max_grad_norm=0.5`, so PyTorch-style global norm clipping applied a
common scale of 0.077 and 0.205. The critic-exclusive gradient itself dominated;
the critic gradient reaching the custom shared extractor was also larger than
the policy gradient there. This can make the actor component numerically small
in the clipped raw gradient. The actor and critic vectors were almost
orthogonal in these samples.

| Arm | Seed | Mode | Policy gradient norm | Weighted critic norm | Combined norm | Clip scale | Max ratio error | PPO clip fraction |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| Custom + signal | 42 | Update mode | 0.3148 | 6.4980 | 6.5059 | 0.0769 | 0.01024 | 0 |
| Custom + signal | 43 | Update mode | 0.1635 | 2.4325 | 2.4375 | 0.2051 | 0.01168 | 0 |
| Flat + signal | 42 | Update mode | 0.1658 | 1.4090 | 1.4188 | 0.3524 | ~0 | 0 |
| Flat + signal | 43 | Update mode | 0.1272 | 1.2233 | 1.2299 | 0.4065 | ~0 | 0 |
| Custom + independent target | 42 | Update mode | 0.1714 | 0.7173 | 0.7377 | 0.6778 | 0.00267 | 0 |
| Custom + independent target | 43 | Update mode | 0.1124 | 1.6229 | 1.6269 | 0.3073 | 0.00488 | 0 |

“Update mode” here enables the custom extractor's dropout, matching PPO
optimization. In the two signal/custom batches the maximum likelihood-ratio
change was about 1%, below PPO's 15% clipping boundary; there were no clipped
PPO samples. Entropy gradients were far smaller than policy gradients in these
minibatches. This one-rollout check does not support blaming entropy alone.

Global norm clipping multiplies the whole gradient vector by one scalar. Under
Adam, the optimizer's moment normalization also affects the resulting parameter
step. Therefore the clip scale alone does not establish that useful actor
learning was blocked. Most importantly, the full project audit's separate
market-data probe found global clipping inactive in seven of eight windows.
The synthetic task has a different reward/critic target scale; its clipping
finding does not explain the original negative trading results.

The custom extractor shows a clear gradient-scale imbalance on this specific
short synthetic signal probe. It is a lead for further diagnosis, not a proof
of a custom-network bug or evidence that critic weighting will improve
profitability. Only one minibatch per model was sampled, with two seeds. The
dropout ratio shift was small on these samples. No training intervention was
selected or tested.

## Verification and scope

- Twelve gradient decompositions recomputed exactly after reloading the six
  original synthetic model/normalizer pairs.
- 27 artifact hashes checked; both source/runtime and parent-run pins validated.
- Each captured action, target and original immediate reward was checked for
  correct alignment. Minibatches preserved recurrent padding and reset masks.
- This audit did not read BTC market data, evaluate validation/test splits, run
  training, or touch the collector.
- Independent review of the v4.33 harness found no blocking issues.

Two earlier scratch attempts were stopped before measuring/saving policy
gradients after their audit code made a minibatch-padding shape assumption and
then found callback labels could not be mapped to shuffled recurrent rows by a
simple permutation. Both incomplete directories are preserved. The accepted
run instead saves callback labels in their original per-step order and saves
the recurrent minibatch independently, then verifies each separately.

Next decision: keep this as a synthetic-only gradient observation. Do not
change critic weight, entropy, gradient cap or network architecture from these
six minibatches. The project already has a market-data gradient attribution;
compare its saved evidence before choosing a different diagnostic. No full PPO
retraining is warranted by this synthetic probe alone.

Reproduce saved gradient calculations without collecting another rollout:

```powershell
python experiments/synthetic_gradient_attribution.py verify --out versions/version4.34_synthetic_gradient_attribution/verified_run
```

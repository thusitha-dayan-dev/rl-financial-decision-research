# Native PPO and auxiliary feedback oppose each other on the no-edge WAIT margin

Completed 10 November 2026. Six saved local-only actor checkpoints, twelve new frozen minibatches and 3,072 synthetic transitions were analyzed with **zero policy optimizer steps**. All batches passed the native KL admission criterion. The native PPO gradient reduced the both-losing WAIT margin in 12/12 batches. The auxiliary gradient increased it in 11/12. The joint plain-gradient direction, including entropy and value terms, reduced it in 9/12.

| Local measurement | Update 32, six batches | Update 64, six batches |
|---|---:|---:|
| Native PPO reduces no-edge WAIT margin | 6/6 | 6/6 |
| Auxiliary feedback increases no-edge WAIT margin | 5/6 | 6/6 |
| Combined raw negative gradient reduces margin | 5/6 | 4/6 |
| Prospective saved-Adam step increases margin | 0/6 | 6/6 |

![Gradient and prospective Adam effects](update_routes.png)

Positive plotted values favor WAIT on the full fit bank's 108 both-losing charts. The left panel averages the two batches per anchor and reports derivatives per infinitesimal unpreconditioned gradient step. The right panel shows each batch's finite actor-only displacement on a disposable copy, multiplied by 1,000. These scales are different and are not percentages or economic returns.

## Where the native pressure comes from

The native contribution from first decisions in profitable states reduces the no-edge WAIT margin in all twelve batches, with raw effects from −2.233 to −4.544. Native first decisions in both-losing states have much smaller effects, from −0.045 to +0.061, with mixed signs. Later-state contributions vary. This supports local interference through the actor's shared parameters: learning to enter profitable examples also increases entry preference at no-edge examples in this current network.

The saved normalized advantages remain economically sensible on average. At update 32, both-losing first-state WAIT samples averaged −0.011 versus −0.098/−0.102 for LONG/SHORT. At update 64 those averages were +0.017 versus −0.055/−0.057. In profitable first states, WAIT averages were much more negative, −1.555 and −2.499 at the two checkpoints. These are descriptive pooled samples, not matched causal estimates. They show a much larger missed-profit learning signal without establishing an incorrect reward sign or miscomputed GAE. Reward correctness and learning interference remain separate questions.

## Why this is not an Adam defect conclusion

At update 32 the prospective Adam margin changes were −0.00222 to −0.00047. At update 64 they were +0.00018 to +0.00284. Carried first-moment contributions were negative at every update-32 anchor and positive at every update-64 anchor. The latest prospective step can therefore favor WAIT even though the saved midpoint-to-endpoint interval had a net decline. This experiment does not reconstruct that historical interval.

The critic has zero direct projection onto this local-only actor margin, but its gradient contributes to the global clipping norm. Recorded clipping multipliers ranged from 0.428 to 1.0. Adam numerator components use one common denominator computed from the complete joint gradient and saved second moments. They are additive accounting terms, not the results of independently removing losses or momentum. Removing a component would also change clipping and the denominator.

## Execution, verification and a corrected assertion

The first rollout was preserved after a validation assertion incorrectly required absent actor-LSTM gradients. In this graph, slicing away the recurrent input produces exactly zero gradient tensors through that path. The corrected check requires their elements to be zero, while the unused first-layer recurrent weight correctly has grad=None and is skipped by Adam.

No environment rollout was repeated. The missing recurrent buffer states for the saved first rollout were reconstructed by 512 additional frozen forward rows. All 512 sampled actions, values and old log probabilities matched exactly. The original source, design, failure receipt and rollout bytes remain intact, with a separate continuation source and receipt. The five remaining originally planned rollouts were collected once. Total environment transitions remained 3,072.

Checks completed on all six anchors and twelve batches:

- Native clipped PPO, advantage normalization, entropy/value terms and valid recurrent padding follow the installed source. The auxiliary first-row derivative matches `(p-target)/n_first` and preserves its actual denominator.
- Split gradients sum to the combined gradient. Optimizer parameter order is used directly, with grad=None parameters skipped. The saved per-parameter step, moments, coupled weight decay, epsilon and complete-gradient clipping are retained.
- Disposable three-coordinate Adam checks agree with the analytic displacement. No original policy optimizer is stepped. Global critic gradients affect clipping; only actor displacement is needed for the measured local-only actor margin.
- Saved-array verification reconstructs all loss values, gradient projections, clipping and actor Adam arithmetic. A finite displacement on a disposable head agrees in sign with the derivative in all twelve cases, with maximum magnitude difference 0.00000246.
- Original policy weights, optimizer states, normalization statistics and checkpoint/scaler bytes remain unchanged. Predecessor artifact hashes and preserved root bytes are verified. Review is internal execution and saved-array checking, with no separate independent reviewer claimed.

## Current decision and remaining scope

This is evidence of a local native-PPO versus auxiliary conflict in the current local-only synthetic actor. It gives a concrete mechanism by which learning profitable entries can also suppress WAIT elsewhere. It does not establish the unique original cause, explain all earlier actors, or establish a BTC fix. The earlier direct-close-plus-LSTM actors used recurrent context for fit-specific WAIT behavior but failed to transfer it. Neither result says LSTM universally forces WAIT.

Keep the existing costs and reward. Do not remove Adam, lengthen training or retune loss weights on the basis of these twelve prospective batches alone. The next design should isolate participation learning from directional learning while retaining the now-verified direct-candle input path. Map the prior `entry_side_ppo` failure first: it lacked this direct path and failed direction itself, so it answered a different input-access question. Any new comparison must demonstrate improved abstention without losing direction on fixed fresh banks under the unchanged economic gates. No additional fit has been launched here.

[Fixed diagnostic scope](plan.md) · [Preserved assertion continuation](continuation.md) · [Full results](results.json) · [Saved verification](readout.py) · [Counts](summary.json) · [Earlier factorized actor result](../entry_side_ppo/report.md)

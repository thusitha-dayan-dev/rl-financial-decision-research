# Which sampled experiences moved the first action head toward WAIT?

At each seed's first positive WAIT crossing, penalizing wrong-direction first requests pushed the action head toward a common WAIT preference. Correct-direction first requests pushed it away from WAIT. A head-only omission calculation reversed the sign of the head's WAIT change in all three seeds when the current wrong-entry actor contribution was left out. Later-row effects differed by seed.

All numbers below are changes in the common first-chart WAIT margin, in millionths of a logit. Positive favors WAIT over the average of LONG and SHORT. Counts refer to first requests in the selected native minibatch. Each minibatch contains 256 valid transitions.

| Seed / Adam step | Correct / wrong first requests | Actual head change | If wrong-entry term omitted | If correct-entry term omitted | If all later actor terms omitted |
|---|---:|---:|---:|---:|---:|
| 42 / 2 | 26 / 29 | +672.9 | −309.8 | +709.1 | +430.6 |
| 43 / 1 | 24 / 36 | +412.9 | −563.8 | +505.3 | +459.6 |
| 44 / 1 | 36 / 24 | +177.8 | −198.1 | +557.3 | −390.1 |

The crossing minibatches had mean normalized advantages of +0.85/+1.11/+1.16 for correct entries and −1.79/−1.53/−1.15 for wrong entries (42/43/44). The latter received an economically sensible penalty on the planted task. Its effect on a shared head included greater relative preference for abstaining across both cue signs. Even in seed 44, which sampled more correct entries than wrong entries, this effect mattered. The direct head contribution to the mirrored directional contrast at those crossings was only −0.0070/−0.0020/+0.00055 in the same units.

**Current feedback, carried moments and later rows.** Splitting the observed Adam numerator with a common actual denominator gave positive wrong-entry and negative correct-entry contributions at all six inspected steps. At the three crossings the carried first-moment WAIT contributions were −1.7, 0 and 0. The later WAIT-request term pushed toward WAIT in 42 and 43 and away in 44. Removing all later actor terms reversed the sign only in 44 at the crossing. Some individual additive terms were much larger than the net because they canceled. They are not shares of eventual losses.

**Verification and scope.** We reproduced the original first rollout and first full PPO update per seed (1,536 generated transitions total). The complete archived first-update behavioral and backward records matched. Native output gradients were split into categorical entropy and six mutually exclusive actor groups. Gradients were mapped through the actual head inputs, with the observed global clipping multiplier, Adam moments, denominator and coupled weight decay. The components reproduced the real head weight/bias displacements. Projecting onto the 176 mirrored reset starts, averaged over the same four parameter-group orderings scheme (all 24 permutations), reproduced the previous finite head contributions at all six steps. The separate omission estimates recomputed the head's second moment for the reduced gradient. They hold the original clipping scale, incoming optimizer history and non-head parameter path fixed, and retain entropy on every row. The head has no direct critic gradient.

**Decision.** The wrong-entry penalty is a consistent local source of the *head* movement toward WAIT at onset. An omitted head term describes one already observed step. This does not establish that removing penalties or changing rewards would improve learning, that the whole policy would reverse, or that this explains BTC losses. Close the early feedback attribution and retain the existing reward and market recipe.

[Measurement](run.py) · [All six saved decompositions and omissions](results.json) · [Previous full-network crossings](../first_adam_step/report.md)

# Exact reward pressure and GAE check — completed

**The tested reward/GAE path correctly rewards the known causal pattern. No new reward-sign or indexing bug was found. At a cue-blind uniform policy, both learning the correct conditional direction and increasing a common WAIT bias improve expected return locally.** This establishes a property of the generated objective before a collapse exists, not the initiating cause of the actual neural training collapse.

## What is new

The earlier rule controls established that a prescribed entry can profit, and the previous frozen-gradient study measured already-trained anchors. This diagnostic exhaustively evaluated every three-request sequence, including late entries and requests expiring at termination, on the current delayed-execution fixture. It then calculated exact uniform-policy objective derivatives. It also checked the actual saved GAE recurrence from the preceding frozen rollouts. No new model was created or loaded and no optimizer step or market-data access occurred.

All 27 request triples were evaluated for 128 generated fitting cases under signal/null and base/stress costs. That is 13,824 complete episodes and 41,472 environment transitions. These are repeated counterfactuals on 32 backgrounds with mirrored cues/coins, not 13,824 independent observations. The existing 10,000-unit starting equity and native environment/wrappers were retained.

## Reward economics on the complete tree

Values below are mean net account cash per generated episode, in the simulator's dollar units. They are not BTC returns or live execution estimates.

| Policy/reference | Base | Stress |
|---|---:|---:|
| Correct cue entry at the first request, then WAIT, signal | +42.0934 | +35.6138 |
| Uniform independent requests at all three steps | −7.8939 | −13.6543 |
| All WAIT | 0 | 0 |
| Same cue rule when the cue is unrelated to outcome, null | −8.8803 | −15.3603 |

Every signal case paid positively under the correctly timed cue rule, including the minimum +34.5293 base / +27.9951 stress. The cue rule failed economically on the null. The first request is executed at the following close before the planted move. If it was WAIT, the second request can enter after the move and incur costs without the same opportunity; the final request never executes. Exact last-request invariance and all due-action offsets passed.

First-action values with uniform suffix requests, in discounted reward units (100×log equity, gamma=.999):

| First request, signal | Base | Stress |
|---|---:|---:|
| Correct direction | +0.419617 | +0.355137 |
| Wrong direction | −0.599750 | −0.664901 |
| WAIT, followed by random suffix requests | −0.059121 | −0.102297 |

The negative WAIT row is not all-WAIT. Its suffix can still open a late costly trade. When the cue is removed, first LONG/SHORT cue-label choices have equal means of −0.090066 base / −0.154882 stress.

## Exact local directions before collapse

Let J be expected discounted return over this finite request tree at independent uniform action probabilities. We differentiated two explicitly defined ideal categorical parameters: a WAIT logit bias, and a cue-signed shift added to LONG and subtracted from SHORT. These parameters are not the neural weights. Enumeration averages all 27 paths per case, so there is no Monte Carlo action-sampling uncertainty in these derivatives for the fixed bank.

| Perturbation | Base signal derivative | Stress signal derivative |
|---|---:|---:|
| Raise WAIT logit at first request only | +0.006877 | +0.011685 |
| Raise WAIT logit at all requests | +0.013446 | +0.023052 |
| Rewarding cue-direction shift at first request only | +0.339789 | +0.340013 |
| Rewarding cue-direction shift at all requests | +0.339789 | +0.340011 |

Centered finite differences agreed within 10⁻⁸. Null cue-direction derivatives were zero to numerical precision, while WAIT derivatives remained positive. Thus the objective contains a valid conditional learning signal and a concurrent incentive to abstain while actions remain cue-blind. It would be wrong to say the reward supplies only a WAIT signal or that the WAIT derivative is larger. The cue parameter changes two logits; raw derivative magnitudes cannot be read as relative learning speeds through different network paths.

This is a concrete mechanism compatible with the earlier observations: an unconditioned policy pays costs, and abstention reduces that loss; a successfully conditioned policy would do better. It does **not** establish why this network follows the abstention route rather than learning the cue. Native PPO has learned value estimates, sampled/standardized advantages, shared representation, entropy, clipping and Adam. The ideal objective derivative alone does not reproduce that training trajectory. A general claim that Adam caused the failure still needs a controlled intervention and an end-to-end result.

## Code and numerical checks

- Across all episodes, normalized-wrapper reward agreed with independently recomputed 100×log equity changes; maximum absolute residual was 2.9633×10⁻⁸. Rewards were finite and no insolvency/reward-clipping case occurred.
- Terminal equity net agreed with executed gross minus fees and funding within the predefined 0.005 cash tolerance; maximum discrepancy was 0.00068665. Executed gross already includes spread/slippage; these were not subtracted again.
- The fixture has zero historical funding and exits at mandate end. This does not newly test funding-event timing, liquidation, trailing stops, TP maker fills, every market path or actual exchange fills. Earlier scoped checks retain their scope.
- On six saved frozen rollouts, all 3,024 internal rows matched the GAE recurrence with gamma=.999 and lambda=.95. Maximum observed residual was zero. Nonterminal masks used the next episode-start flag. The final row per environment, 48 rows total, was excluded because its bootstrap value was not saved. No missing boundary proof was invented.
- First-step rewards were zero under the one-step request delay. Delayed execution is explicit and visible through pending-action observations; a zero immediate reward is not itself a reward omission.

For the checked internal rows:

`A[t] = r[t] + gamma*(1-start[t+1])*V[t+1] - V[t] + gamma*lambda*(1-start[t+1])*A[t+1]`.

These checks establish implementation consistency within the tested scope. They do not certify every reward branch or the suitability of the economic assumptions for real trading. Verification was internal; no independent review is claimed.

## Decision and completed ledger

Completed the fixed request tree, saved arithmetic, finite-difference controls and internal-row GAE checks. All passed. No retry, extra fit, new market study, reward modification or production change was made. Preserve the live market recipe and prior negative gates.

Do not rewrite the reward solely to pay for trading or punish WAIT: the null control demonstrates why abstention can be economically correct. The unresolved question is how the native actor acquires the conditional mapping before abstention reduces its sampled support. The present evidence narrows that learning question and weakens a reward-sign/indexing explanation in this fixture. It does not supply a stable profitable fix. Complete the existing market comparison; any next causal intervention must isolate a specific learning mechanism and measure actual action/economic recovery rather than merely a higher training reward.

[Registered scope](plan.md) · [Runner](run.py) · [Saved result](result.json) · [Completion](output/completion.json) · [Readout](readout.py) · [Code identities](sources.json) · [Prior document bytes](baseline/mapping.json)

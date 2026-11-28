# Factorizing the local action head did not recover abstention

Completed 10 November 2026. All three new CUDA fits reached 32,768 transitions and 64 updates. All final evaluations completed. **Zero of three treatment seeds passed the combined gate.** The factorized actors and retained categorical controls made the same deterministic decisions on the fresh banks and obtained the same economics.

| Final policies | Correct profitable groups | Correct no-edge groups | Mean signal net, base / stress, USDT per episode | Banks passed |
|---|---:|---:|---:|---:|
| Categorical local actor, each seed | 31/31 | 0/41 | +13.87 / +7.39 | 0/3 |
| Factorized local actor, each seed | 31/31 | 0/41 | +13.87 / +7.39 | 0/3 |
| Fixed neighbour reference | 31/31 | 38/41 | +18.56 / +15.50 | 3/3 |

The six PPO actors' null cash was −8.88 / −15.36 at base/stress. Group counts pool banks for display; the original gate was applied per bank and cost. The new banks contain 31 profitable and 41 no-edge groups, so average cash must not be compared to earlier studies with different group proportions as a treatment effect. Positive synthetic signal net does not override the failed abstention requirement.

![Matched head comparison](comparison.png)

## The participation gate itself failed to separate the fit classes

Each new actor correctly selected the profitable side on all 148 profitable fit charts, but chose WAIT on none of the 108 no-edge fit charts. Its conditional-side ranking was correct on all 148 profitable charts.

| Seed | P(enter) on both-losing fit charts | P(enter) on profitable fit charts |
|---|---:|---:|
| 42 | 73.58% | 72.84% |
| 43 | 71.29% | 70.96% |
| 44 | 72.63% | 72.11% |

These class means show the gate has not learned the desired fit distinction. The failure is already present before transfer to fresh charts. It cannot be explained solely as a final categorical argmax hiding a correctly selective participation gate. This does not prove the hidden representation lacks the relevant information or that a longer/different optimization could never fit it.

## What was genuinely tested

The earlier entry_side_ppo test had neither the direct-close path nor the present auxiliary cash objective and failed direction itself. This test keeps the now-direction-capable local actor, its eight causal closes, losses, costs, critic, normalization, sampler and budget. It changes only the probability-head formulation with the specified initialization conversion.

The new joint distribution is WAIT=1−p, LONG=pq and SHORT=p(1−q). Joint sampling, joint entropy and joint argmax remain native. Gate and side share the same hidden network. The treatment removes a directional-confidence term from the entry log-odds parameterization, but does not eliminate all shared-gradient or outcome coupling. A fully separate-trunk architecture was not tested.

The existing auxiliary hook received the transformed joint logits. Mechanical tests verified the correct chain rule against binary participation plus weighted conditional-side cross entropy, including entropy and extreme finite inputs. Applying that hook directly to the raw gate/side scores would have been a different objective; this implementation did not do that.

## Completed ledger and verification

- Exactly three new fits, 98,304 transitions total, no retries/extensions, no production or market changes.
- Pre-conversion parameter digests matched the retained controls. Converted initial probabilities were uniformly 1/3 within float32 tolerance. All six final endpoints and twelve midpoint/final model-normalizer pairs were verified.
- Six policies completed 6,912 episodes on three fixed new banks, signal/null, base/stress. The fixed raw-close reference was reused. No checkpoint or seed selection.
- Saved readout reconstructed first-action class/group counts, fit participation probabilities, economic aggregates and all unchanged gates. Runtime checks covered frozen policy identities, scaler hashes, native first-action agreement and reward arithmetic. No independent raw-trajectory reconstruction is claimed.
- Original artifacts and root predecessor bytes remain preserved. Review is internal source/mechanical/saved-result verification. No separate independent review is claimed.

## Current decision

Close this parameterization-only intervention as insufficient. Preserve the directional improvement already obtained, the unresolved selective participation failure, and all negative market gates. Do not enlarge the action space, change rewards, remove Adam or start a BTC fit from this result.

The next discriminating question is whether this same participation network can fit the known no-edge/profitable distinction when trained as a bounded participation-only positive control, without the native PPO and directional objective competing with it. Such a control should retain the causal inputs and explicitly distinguish an optimization/representation limitation from interference in the joint learning task. Its labels would be training supervision, never inference inputs, and success would not be an RL or BTC profitability result. Design that control before another PPO comparison; no follow-up fit has been launched.

[Registered plan](plan.md) · [Saved summary](summary.json) · [Verification](readout.py) · [Probability/gradient tests](checks.py) · [Prior-study evidence mapping](../participation_design/report.md)

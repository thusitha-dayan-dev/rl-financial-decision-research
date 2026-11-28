# Local class interference exists, but the combined auxiliary direction favors WAIT

Completed 10 November 2026. All six frozen local-only actor anchors passed probability reproduction, gradient-additivity and finite-difference checks. No policy was trained or updated. The two example classes exert opposing auxiliary gradients, but **the combined auxiliary gradient increases the both-losing WAIT margin at every anchor**. Class interference alone therefore does not explain why the observed WAIT margin declined between updates 32 and 64.

| Seed / update | Both-losing class effect | Profitable class effect | Combined effect | Gradient cosine between classes |
|---|---:|---:|---:|---:|
| 42 / 32 | +5.068 | −3.114 | +1.954 | −0.9986 |
| 43 / 32 | +4.786 | −3.192 | +1.594 | −0.9988 |
| 44 / 32 | +4.834 | −3.186 | +1.648 | −0.9985 |
| 42 / 64 | +6.228 | −2.811 | +3.417 | −0.9905 |
| 43 / 64 | +5.840 | −2.938 | +2.902 | −0.9965 |
| 44 / 64 | +5.756 | −2.968 | +2.789 | −0.9993 |

The margin is the mean of log P(WAIT) minus log max(P(LONG), P(SHORT)) on 108 both-losing fit rows. Each loss component uses the original denominator of 256 rows, preserving the 108/148 class proportions. The numbers are directional derivatives under an infinitesimal plain gradient-descent step, not observed updates, probabilities, PnL or effects per Adam step. Positive means the local direction increases preference for WAIT. The profitable-class component reduces this margin while improving the correct-trade margin. The both-losing component has the opposite local effect. Cosines close to −1 describe local gradient opposition, not a proof that the architecture cannot represent both decisions.

![Local gradient effects](gradient_effect.png)

## What this says about LSTM and WAIT

The earlier direct-close-plus-LSTM actor depended on row-specific recurrent context for its successful fit-bank abstention. Replacing that context by either class-blind bank mean destroyed that abstention. The same recurrent path did not preserve abstention on fresh charts. That establishes a contribution to those fitted decisions, not a general rule forcing WAIT and not an LSTM reward penalty.

The current local-only actor has no recurrent contribution to its action head. Its both-losing auxiliary targets favor WAIT, and its combined auxiliary gradient also locally favors WAIT. Nevertheless its actual training trajectory became less inclined to WAIT. Thus a new causal attribution to LSTM, a reversed auxiliary label, or profitable-example gradients alone is unsupported. This narrows the next question to how the native sampled PPO terms, optimizer dynamics and parameter geometry interact with the auxiliary objective in this current actor.

## Completed checks and limits

- Three seeds at two saved checkpoints, six actors, with the existing 256 fit inputs and saved branch-cash targets. Zero environment steps, zero optimizer steps and zero new datasets.
- Actor-only float64 copies reproduced the saved float32 probabilities within fixed tolerances. Original loaded model identities and checkpoint bytes remained unchanged.
- Per-row cross-entropy logit derivatives equal `(p - target) / 256`. Class gradients sum to the full auxiliary gradient. Saved-array arithmetic independently reconstructs the reported dot products, targets and losses within numerical tolerances.
- Eighteen symmetric finite-difference checks at displacement norm 1e-4 agreed with analytic unit-direction derivatives. Disposable copies were restored exactly after the checks.
- Previous artifact inventory and preserved root baseline bytes were verified. Review scope is internal execution and saved-array verification. No separate independent review is claimed.

The study uses the complete fit bank in evaluation mode. It does not reproduce historical minibatches, dropout realization, sampled advantages, PPO clipping, entropy/value terms, global gradient clipping or Adam moments. Those cannot be inferred from this class-gradient table. No class-weight tuning, reward edit, additional fit or market transfer is justified by this table alone.

## Current decision

Preserve all prior full-gate failures and the verified directional improvement. Close this diagnostic with **local class interference confirmed, net auxiliary WAIT suppression not supported at these anchors**. The next evidence-supported step is a bounded synthetic frozen-rollout diagnostic of native PPO versus auxiliary contributions and the prospective saved-Adam direction, with no policy updates. It must be described as a new prospective batch, since the original historical minibatches were not saved. No new fit has been started by this diagnostic.

[Fixed scope](plan.md) · [Results](results.json) · [Gradient computation](run.py) · [Saved verification](readout.py) · [Preceding comparison](../actor_local_only/report.md)

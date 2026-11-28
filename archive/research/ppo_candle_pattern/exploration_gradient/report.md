# What a correctly rewarded trade teaches at the sampling-floor checkpoints

The synthetic policy still sampled correct entries after learning to favor WAIT. At update 64 their mixed-policy log-likelihood derivatives averaged only 7.2–9.9% of the native log-likelihood derivatives across the three seeds. At update 32 the range was 40.4–46.2%. These are per-correct-sample averages in the measured batches. They apply to the log-likelihood term at the same network output, not to the entire PPO loss, reward or entire optimizer displacement.

| Seed / update | Correct requests / with positive normalized advantage | Mean derivative retained | Local finite change in cue-direction contrast, ×10⁻⁶ | Local finite change in common WAIT margin, ×10⁻³ |
|---|---:|---:|---:|---:|
| 42 / 32 | 31 / 30 | 46.2% | −4.43 | +10.87 |
| 42 / 64 | 19 / 19 | 7.2% | −0.21 | +2.46 |
| 43 / 32 | 30 / 29 | 41.4% | +2.64 | +12.35 |
| 43 / 64 | 17 / 16 | 8.3% | +0.44 | +2.44 |
| 44 / 32 | 27 / 26 | 40.4% | −2.48 | +1.23 |
| 44 / 64 | 10 / 10 | 9.9% | −0.08 | −0.77 |

On the 24 balanced, previously used synthetic evaluation backgrounds (96 reset observations), direction is the mean of cue sign times LONG-minus-SHORT logit. WAIT margin is the mean WAIT logit minus the mean of the two trade logits. Table changes are the mean of two separate candidate single-minibatch Adam steps from the same checkpoint. Each displacement uses its own sampled gradients and the retained optimizer moments. We evaluated each candidate on the charts and restored the original tensors. Neither candidate in any of the six checkpoints changed a deterministic first action. At the three final checkpoints the starting common WAIT margins were 4.56, 4.26 and 4.09 logits.

**Why more trades did little here.** With q(a)=0.7π(a)+0.1 the coefficient on ∇log π(a) is 0.7π(a)/q(a). Autograd on the actual first-action logits agreed with the identity. Of 46 fresh correct samples at the final checkpoints, 45 had positive advantage after recurrent minibatch normalization. Zero hit the positive-advantage PPO upper ratio clip. Their attributed contribution lowered the common WAIT margin in every minibatch (12/12 across both checkpoints). The projected cue-specific effect of these samples was small and had mixed signs. With all losses and carried Adam moments included, the finite candidate at update 64 slightly strengthened cue-direction separation in seed 43 and slightly weakened it in 42 and 44. The changes are too small to support fine interpretation of individual signs. Even in seed 44, where the full step reduced the WAIT margin, the decisions stayed WAIT.

**Scope and verification.** The historical fit retained per-rollout summaries, weights, scaler and Adam state. We generated one fresh 512-transition synthetic rollout per anchor, 3,072 transitions total. Each of its two 256-valid-row minibatches used the fitting policy's mixture for collection and likelihood, original advantage normalization and losses, and checked the native KL guard. Projection components shared the full gradient clipping factor and combined Adam denominator. They reconcile to the analytic displacement. The actual finite functional changes are in the saved results. Model/scaler identities, previous eval actions, restored weight digest, optimizer digest and frozen RMS values were checked. These twelve counterfactual steps describe local behavior at two training stages. They are not a reconstruction of the historical gradients or a test of removing the attenuation throughout training.

**Decision.** This establishes late likelihood attenuation and weak cue-specific learning steps on the supported synthetic policy. It explains why a count of favorable sampled trades overstates the local learning signal. How much this mechanism caused the original native collapse (where the mixture was absent), and whether it affects market losses, remain open. The evidence does not support changing the BTC reward or optimizer.

[Diagnostic](run.py) · [Saved minibatch results](results.json) · [Training comparison](../entry_exploration/report.md)

# Seen WAIT scores: separation exists, native decision boundary is early

The three coverage actors distinguish the fit WAIT and ENTER classes in their final scalar scores: the largest WAIT score is below the smallest ENTER score in every seed, including separately in both candle orders. Yet the native 0.50 rule enters on all 16 relocated WAIT rows. This is evidence of a score-to-decision boundary problem at these endpoints, not absence of all pattern information.

| Seed | Max fit WAIT score | Min fit ENTER score | Fit-only diagnostic cutoff | Relocated WAIT: native / diagnostic | Consumed gap WAIT pairs: native / diagnostic |
|---|---:|---:|---:|---:|---:|
| 42 | 0.65715 | 0.67711 | 0.66720 | 0/16 → 16/16 | 0/36 → 35/36 |
| 43 | 0.66510 | 0.68477 | 0.67502 | 0/16 → 16/16 | 0/36 → 35/36 |
| 44 | 0.66105 | 0.68140 | 0.67131 | 0/16 → 16/16 | 0/36 → 35/36 |

The cutoff is the midpoint in logit space between the two fit-class extremes. It was calculated without evaluation outcomes, but this entire diagnosis follows failures on these already consumed evaluation banks. It is retrospective evidence, not a fresh confirmation or a replacement for the registered 0.50 gate. At this cutoff each seed gets all 108 fit WAIT and 148 fit ENTER rows correct; on the consumed banks, 107/108 WAIT pairs and 108/108 ENTER pairs are correct. Pair correctness requires both mirrored candle orders. This is binary participation only, not joint LONG/SHORT correctness, realized returns or a new policy rollout.

## What the loss and gradients explain

The relocated rows have target 0.291767, so they are not incorrectly labelled ENTER. These actors were trained with weighted soft binary cross-entropy, not binary classification error. Holding all score shapes fixed, the best common logit offset for that loss is close to zero and slightly positive. It does not repair any relocated WAIT decision.

| Seed | Native weighted BCE | BCE at diagnostic cutoff | Best scalar-offset BCE | Best scalar offset |
|---|---:|---:|---:|---:|
| 42 | 0.432348 | 0.471371 | 0.432336 | +0.012198 |
| 43 | 0.436752 | 0.480880 | 0.436694 | +0.027896 |
| 44 | 0.431794 | 0.472222 | 0.431768 | +0.018901 |

Thus a uniform bias change that fixes the binary fit decisions worsens the actual soft training objective on these fixed scores. This does not establish an error in BCE: fitting every soft target would also give the correct class. Nor is it a global optimum over network parameters. The remaining difficulty is how training shapes scores across the sharp target transition.

For mean relocated-row entry logit M, the following quantities are raw first-order descent effects, -grad(M) dot grad(L_group), using the original weighted-loss denominator 292. They are not probability changes or Adam updates.

| Seed | Relocated WAIT | Other WAIT | Profitable ENTER | Full |
|---|---:|---:|---:|---:|
| 42 | -9.9194 | -4.3004 | +14.1171 | -0.1026 |
| 43 | -10.1384 | -3.2340 | +13.4748 | +0.1024 |
| 44 | -11.1127 | -3.5026 | +14.6554 | +0.0401 |

The erroneous rows push their scores downward. Profitable rows push those same scores upward through shared parameters, largely cancelling the correction. This extends earlier gradient observations to the actual redistributed fit set and its final actors. It establishes a local mechanism at these endpoints; it does not reconstruct the training trajectory or prove that Adam, LSTM, or BTC reward accounting caused the failure.

![Native score curves and relocated fit rows](scores.png)

Native 0.50 crossings occur at excursion amplitudes around 2.315–2.335%, before the fixture's 2.50% threshold. Curves are measured on a fixed one-basis-point grid; purple dots are the relocated WAIT fit rows. The horizontal purple line is a diagnostic, not a deployed threshold. These scores are model outputs, not calibrated probabilities of profit.

## Completed work, limits and next decision

- Completed: all three frozen update-3,840 actor checks, exact reproduction of nine saved evaluation outputs, fit-class separation, one-dimensional convex loss profiles, raw gradient contributions and chart.
- Validation: internal saved-array recomputation of profiles/counts, root-predecessor and coverage-artifact hashes, and gradient additivity. No independent review claimed. No new model fit, optimizer step, environment transition, BTC access or production change.
- Preserved: original coverage failure, all earlier market gates, and original actors/targets/evaluations. Exact preceding root files are under baseline/.
- New evidence: the difficult fit rows are separable in final scores; the native binary boundary is displaced, and simply shifting it conflicts with the fixed-score soft loss. Prior coverage work alone did not resolve this distinction.
- Remaining uncertainty: can a fit-derived decision rule reproduce this improvement on fresh, untouched synthetic charts without losing profitable participation and direction? A single frozen calibration confirmation is a more direct next question than more row weighting or training duration. Select any rule using fit information only, keep 0.50 as the control, and fix fresh generators and success criteria before evaluation. No such new confirmation is launched by this diagnostic. Its result would still not establish BTC applicability.

[Plan](plan.md) · [Numerical results](results.json) · [Frozen analysis](run.py) · [Saved-only verifier](verify.py) · [Verification](verification.json) · [Previous coverage comparison](../boundary_coverage/report.md)

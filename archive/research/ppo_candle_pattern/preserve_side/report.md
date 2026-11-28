# Preserving direction during participation training

The protected actors passed the registered criteria on all three previously studied synthetic banks for seeds 42, 43 and 44. Protecting the initial conditional LONG/SHORT output weights and bias during WAIT/ENTER training restored seed 42's deterministic direction choices. The original unprotected seed 42 had requested SHORT on every entry. This identifies a failure in forming the request during this adaptation. The simulator had executed the requested side.

| Seed | Correct profitable groups, control → protected | Correct WAIT groups, both | Mean probability assigned to the correct side given entry, control → protected | Base mean net USDT, control → protected | Stress mean net USDT, control → protected |
|---|---:|---:|---:|---:|---:|
| 42 | 0/31 → 31/31 | 40/41 | 50.00% → 78.41% | −3.95 → +18.10 | −6.85 → +15.22 |
| 43 | 31/31 → 31/31 | 40/41 | 50.00% → 92.80% | +18.10 → +18.10 | +15.22 → +15.22 |
| 44 | 31/31 → 31/31 | 40/41 | 50.00% → 88.64% | +18.10 → +18.10 | +15.22 → +15.22 |

Each group requires correct first requests across both mirrored directions and the duplicate inputs for balanced null futures. The probability column averages the actor's conditional output on profitable rows. The economic columns average over all 288 independent 10,000-USDT episodes per seed, including WAIT. On null futures all three protected actors averaged −3.95 USDT base and −6.83 stress. These comparisons use the same verified cash outcomes for each possible request.

![Matched comparison](comparison.png)

## What changed

Three GPU continuations of 3,840 supervised updates each used the same initial actor, empty Adam state, fit inputs, soft targets, row weights and clipping as their saved controls. The protected side row and bias were removed from the trainable parameters and kept as buffers. The shared layers and the two gate output rows continued to learn. The direction weights remained bitwise equal to their starting values at every saved checkpoint. Fit entry scores exactly matched controls at updates 1,280, 2,560 and 3,840 in all seeds. Final fit-derived cutoffs were 0.66720448, 0.67501507 and 0.67130633. Zero PPO steps and zero new environment transitions were needed. [Plan](plan.md) · [Implementation](finish.py) · [Completion](completed/completion.json).

## Scope and decision

The primary rule first tests entry against its fixed fit cutoff and then selects the side with larger conditional probability. With this rule seeds 43 and 44 made the same profitable decisions with a larger margin. The separate categorical argmax showed a smaller base net for protected seeds 43 and 44 (17.67 and 17.73 versus 17.98), and an improvement for seed 42 (17.80 versus −3.95). Reported gains depend on the decision rule. Testing used previously consumed chart banks and saved first-request economics, so transfer to fresh episodes and BTC remains open. Prior binary PASS and unprotected full-action MIXED refer to their respective controls.

This closes the matched mechanism question on the known pattern. If pursuing transfer, the next decision is whether these frozen actors and fixed action rule reproduce the full action and cost result on fresh synthetic episodes. [Previous checkpoint audit](../side_history/report.md).

Internal checks covered model identities, saved checkpoint counters, gate parity, preservation of the side row, and saved cash arithmetic. The initial mechanical gradient check stopped before the optimizer was created because it treated an unused tensor as an error. The correction checks for the same unused tensor on both sides. All 11,520 scheduled optimizer steps occurred in the three completed fits. Review status is internal verification only. [Preflight record](preflight_note.md) · [Per-bank results](results.json) · [Verification](verification.json).

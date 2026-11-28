# Sparse delayed economic control

Completed2026-10-08. Six fresh flat recurrent PPO policies,65,536steps each
(393,216total), signal/null x3seeds. Isolated syntheticfixture; no actual
market outcomes, production settings, collector or liveorders changed.

## Final fixed endpoints

Net values are simulated USDT per128step episode at1000USDT fixed entry
notional and10000USDT startingcash, averaged over32episodes perstream.
They are not realmarket profit estimates.
Deterministic and sampled streams use different registered episode sets;
their difference is not a paired estimate of the effect of action sampling.
| Arm | Seed | Stream | Mean net | Rule net | Rule capture | Trades | Max drawdown | Ignored actions |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| signal | 42 | deterministic | -4.7192 | 10.4157 | -45.31% | 451 | 0.148% | 560 |
| signal | 42 | sampled | -32.2873 | 12.5093 | -258.11% | 914 | 0.534% | 1750 |
| null | 42 | deterministic | -2.9061 | 10.4157 | -27.90% | 68 | 0.144% | 40 |
| null | 42 | sampled | -33.9686 | 12.5093 | -271.55% | 914 | 0.532% | 1758 |
| signal | 43 | deterministic | 0.0843 | 10.5448 | 0.80% | 1 | 0.007% | 0 |
| signal | 43 | sampled | -31.9250 | 11.4785 | -278.13% | 860 | 0.445% | 1440 |
| null | 43 | deterministic | 0.0000 | 10.5448 | 0.00% | 0 | 0.000% | 0 |
| null | 43 | sampled | -32.3685 | 11.4785 | -281.99% | 842 | 0.489% | 1346 |
| signal | 44 | deterministic | 0.1814 | 11.9843 | 1.51% | 2 | 0.006% | 1 |
| signal | 44 | sampled | -13.4600 | 10.9674 | -122.73% | 352 | 0.241% | 138 |
| null | 44 | deterministic | 0.0000 | 11.9843 | 0.00% | 0 | 0.000% | 0 |
| null | 44 | sampled | -8.9379 | 10.9674 | -81.49% | 222 | 0.214% | 47 |

## Cost decomposition, all32episodes

Gross includes adverse executionprice slippage, before explicit fees/funding.
| Arm | Seed | Stream | Gross | Fees | Funding paid (signed) | Net | Long entries | Short entries |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| signal | 42 | deterministic | 309.7976 | 451.0120 | 9.8000 | -151.0144 | 291 | 160 |
| signal | 42 | sampled | -118.7992 | 913.9960 | 0.4000 | -1033.1952 | 447 | 467 |
| null | 42 | deterministic | -21.5992 | 67.9960 | 3.4000 | -92.9952 | 65 | 3 |
| null | 42 | sampled | -174.7992 | 913.9960 | -1.8000 | -1086.9952 | 425 | 489 |
| signal | 43 | deterministic | 3.7996 | 1.0020 | 0.1000 | 2.6976 | 1 | 0 |
| signal | 43 | sampled | -164.0000 | 860.0000 | -2.4000 | -1021.6000 | 367 | 493 |
| null | 43 | deterministic | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 |
| null | 43 | sampled | -196.3988 | 841.9940 | -2.6000 | -1035.7928 | 346 | 496 |
| signal | 44 | deterministic | 7.6008 | 1.9960 | -0.2000 | 5.8048 | 0 | 2 |
| signal | 44 | sampled | -78.4032 | 352.0160 | 0.3000 | -430.7192 | 183 | 169 |
| null | 44 | deterministic | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 |
| null | 44 | sampled | -64.4020 | 222.0100 | -0.4000 | -286.0120 | 115 | 107 |

## Reference checks

| Seed | Stream | Signal rule mean net | Null cue rule mean net | HOLD mean net | Signal rule win rate |
|---|---|---:|---:|---:|---:|
| 42 | deterministic | 10.4157 | -5.8720 | 0.0000 | 100.00% |
| 42 | sampled | 12.5093 | -4.0995 | 0.0000 | 100.00% |
| 43 | deterministic | 10.5448 | -5.8311 | 0.0000 | 100.00% |
| 43 | sampled | 11.4785 | -3.6781 | 0.0000 | 100.00% |
| 44 | deterministic | 11.9843 | -5.3690 | 0.0000 | 100.00% |
| 44 | sampled | 10.9674 | -4.7385 | 0.0000 | 100.00% |

## Zero versus final mean net

| Arm | Seed | Zero deterministic | Final deterministic | Zero sampled | Final sampled | Adam updates |
|---|---:|---:|---:|---:|---:|---:|
| signal | 42 | -37.8812 | -4.7192 | -34.7810 | -32.2873 | 2048 |
| null | 42 | -34.8749 | -2.9061 | -34.7810 | -33.9686 | 2048 |
| signal | 43 | -21.3552 | 0.0843 | -34.4531 | -31.9250 | 2048 |
| null | 43 | -24.3927 | 0.0000 | -34.4531 | -32.3685 | 2048 |
| signal | 44 | 0.0000 | 0.1814 | -34.7979 | -13.4600 | 2048 |
| null | 44 | 0.0000 | 0.0000 | -34.7979 | -8.9379 | 2048 |

## Signal-policy trade frequency relative to reference

Descriptive ratios only, not additional fitted or selected gates.
| Seed | Stream | Model trades | Rule trades | Trade-count ratio | Model gross before fees | Model fees |
|---|---|---:|---:|---:|---:|---:|
| 42 | deterministic | 451 | 119 | 3.79 | 309.7976 | 451.0120 |
| 42 | sampled | 914 | 143 | 6.39 | -118.7992 | 913.9960 |
| 43 | deterministic | 1 | 120 | 0.01 | 3.7996 | 1.0020 |
| 43 | sampled | 860 | 131 | 6.56 | -164.0000 | 860.0000 |
| 44 | deterministic | 2 | 137 | 0.01 | 7.6008 | 1.9960 |
| 44 | sampled | 352 | 126 | 2.79 | -78.4032 | 352.0160 |

## Registered decision

Full engineering gate: **FAIL**.
Signal seedwise passes: {'42': False, '43': False, '44': False}; null controls valid: True.
Completion/integrity is distinct from a successful learning gate.
No threshold, cost, trainingbudget, seed or modelselection changed afteroutcomes.

## Verification and scope

All6final model/normalizer pairs reloaded and12finalstreams reproduced exactly.
Independent vector ledger construction checks actions, entries/ignoredactions,
positionduration, terminalsettlement, fees/funding/gross/cash and counters.
All42savedledgerstreams checked beforecompletion; source/runtimepins and
paired exogenous training/evaluation paths matched. Recurrent policy has
three unmasked actions throughout. Maker2bps is only a unitfixture; baseline
uses taker5bps eachside plus1bp adverse execution slippage eachside.
Recorded active duration: 1778.827seconds of7200maximum.
See [review](review.md), [protocol](protocol.md), and [conclusion](conclusion.md).
Independent saved-ledger review passed18reference+12finalstreams and6pairs in 0.473seconds; combined active time 1779.483seconds.
That independent arithmetic scope excludes zero-ledger summaries and relies
on the main-run independent transition reconstructor for action/state causality.

This is not a validation of the production candleenvironment, exchangefills,
leverage/liquidation, historicalfunding, stop/TPambiguity or marketfeatureedge.

Hash/metadata verification only:
```powershell
python experiments/economic_learning_gate.py verify
```

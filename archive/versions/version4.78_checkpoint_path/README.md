# Frozen custom/flat checkpoint path diagnostic

Completed2026-10-08. Six final v4.77 signal checkpoints,60 fixed traces,
184,320 synthetic inference observations. No neural fitting, optimizer
update, market read or production change. The v4.77 full gate remains failed.

## Evaluation mode, held-out half

Stage scores below use fixed nearest-centroid readouts, not the policy action.
First two episodes provide reference centroids; final two provide scores.
Coordinate-dependent readout accuracy is not an information-theoretic measure.

| Arm | Seed | Context | Extractor readout | LSTM readout | Actor MLP readout | Policy accuracy | Target probability |
|---|---:|---|---:|---:|---:|---:|---:|
| custom_signal | 42 | carry | 99.28% | 99.15% | 98.63% | 98.44% | 86.21% |
| custom_signal | 42 | reset | 99.28% | 99.48% | 99.22% | 99.22% | 85.15% |
| flat_signal | 42 | carry | 100.00% | 100.00% | 100.00% | 100.00% | 87.22% |
| flat_signal | 42 | reset | 100.00% | 100.00% | 100.00% | 100.00% | 87.91% |
| custom_signal | 43 | carry | 93.95% | 93.16% | 90.04% | 77.93% | 69.76% |
| custom_signal | 43 | reset | 93.95% | 94.47% | 90.30% | 73.50% | 69.06% |
| flat_signal | 43 | carry | 100.00% | 100.00% | 100.00% | 100.00% | 87.09% |
| flat_signal | 43 | reset | 100.00% | 100.00% | 100.00% | 100.00% | 87.48% |
| custom_signal | 44 | carry | 96.94% | 97.07% | 95.05% | 81.45% | 71.83% |
| custom_signal | 44 | reset | 96.94% | 97.07% | 93.75% | 75.46% | 70.91% |
| flat_signal | 44 | carry | 100.00% | 99.87% | 99.80% | 99.74% | 87.92% |
| flat_signal | 44 | reset | 100.00% | 100.00% | 100.00% | 100.00% | 88.98% |

## Training-mode sensitivity at fixed weights

Mean across four predeclared dropout masks; technical repetitions only.
Training-mode one-step inference does not reproduce PPO training minibatches.
| Arm | Seed | Context | Eval policy accuracy | Train mean accuracy [min,max] | Eval target probability | Train mean target probability |
|---|---:|---|---:|---:|---:|---:|
| custom_signal | 42 | carry | 98.44% | 97.20% [96.94,97.40] | 86.21% | 83.92% |
| custom_signal | 42 | reset | 99.22% | 97.36% [96.88,97.72] | 85.15% | 82.77% |
| flat_signal | 42 | carry | 100.00% | 100.00% [100.00,100.00] | 87.22% | 87.22% |
| flat_signal | 42 | reset | 100.00% | 100.00% [100.00,100.00] | 87.91% | 87.91% |
| custom_signal | 43 | carry | 77.93% | 78.12% [77.73,78.71] | 69.76% | 68.96% |
| custom_signal | 43 | reset | 73.50% | 74.77% [74.48,75.07] | 69.06% | 68.27% |
| flat_signal | 43 | carry | 100.00% | 100.00% [100.00,100.00] | 87.09% | 87.09% |
| flat_signal | 43 | reset | 100.00% | 100.00% [100.00,100.00] | 87.48% | 87.48% |
| custom_signal | 44 | carry | 81.45% | 79.09% [78.52,80.27] | 71.83% | 70.07% |
| custom_signal | 44 | reset | 75.46% | 74.09% [73.44,74.48] | 70.91% | 69.33% |
| flat_signal | 44 | carry | 99.74% | 99.74% [99.74,99.74] | 87.92% | 87.92% |
| flat_signal | 44 | reset | 100.00% | 100.00% [100.00,100.00] | 88.98% | 88.98% |

## Per-class evaluation policy recall

| Arm | Seed | Context | Cue0 | Cue1 | Cue2 |
|---|---:|---|---:|---:|---:|
| custom_signal | 42 | carry | 98.24% | 97.07% | 100.00% |
| custom_signal | 42 | reset | 99.22% | 98.44% | 100.00% |
| flat_signal | 42 | carry | 100.00% | 100.00% | 100.00% |
| flat_signal | 42 | reset | 100.00% | 100.00% | 100.00% |
| custom_signal | 43 | carry | 100.00% | 33.79% | 100.00% |
| custom_signal | 43 | reset | 100.00% | 20.51% | 100.00% |
| flat_signal | 43 | carry | 100.00% | 100.00% | 100.00% |
| flat_signal | 43 | reset | 100.00% | 100.00% | 100.00% |
| custom_signal | 44 | carry | 100.00% | 99.61% | 44.73% |
| custom_signal | 44 | reset | 100.00% | 100.00% | 26.37% |
| flat_signal | 44 | carry | 100.00% | 100.00% | 99.22% |
| flat_signal | 44 | reset | 100.00% | 100.00% | 100.00% |

## Integrity and limits

Maximum shuffled-label readout accuracy across all stages/traces: 34.64% (bound45%).
Runner active time 28.76seconds, under the1800-second cap.
Independent review recomputed all12 evaluation-mode traces /36 stage readouts in 0.844seconds; combined active time 29.623seconds.
The main-run verifier covered all60 traces; the independent numeric review
covered the12 evaluation-mode traces, not the48 stochastic traces.
Full stage arrays and probability/reset traces are preserved; main-run arithmetic
was verified under the active clock. All six parameter/optimizer/normalizer
state digests match before/after. Original final model pairs remain unchanged.
Counterfactual cue streams differ from the original evaluation. Carry-mode
triplets share current nuisances, but their histories differ; reset mode
separately removes that history. These are synthetic class labels, not
estimates of profitability for LONG/SHORT/HOLD.

Interpretation and next decision: [conclusion](conclusion.md).
Review scope: [review](review.md).

Recheck hashes/metadata without fitting or extra numeric replay:
```powershell
python experiments/checkpoint_path_probe.py verify
```

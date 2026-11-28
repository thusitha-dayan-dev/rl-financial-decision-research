# Bounded synthetic PPO learning gate

Completed2026-10-08. This tests immediate-cue learning, not trading profitability.
No market dataset, protected test or September outcomes were read. Nine fresh
policies reached65,536 transitions each (589,824total), with matched normalized
training inputs within each seed. All final model/normalizer pairs reloaded
and reproduced numerical evaluations before completion.

| Arm | Seed | Deterministic accuracy | Correct-target probability | Sampled accuracy | Adam steps | Signal gate |
|---|---:|---:|---:|---:|---:|---|
| custom_signal | 42 | 98.907% | 86.431% | 86.438% | 2036 | pass |
| flat_signal | 42 | 99.945% | 87.276% | 87.384% | 2048 | pass |
| custom_null | 42 | 33.228% | 33.330% | 32.825% | 2048 | null control |
| custom_signal | 43 | 78.204% | 69.798% | 69.293% | 2007 | fail |
| flat_signal | 43 | 99.963% | 87.251% | 87.622% | 2048 | pass |
| custom_null | 43 | 33.264% | 33.334% | 33.539% | 2048 | null control |
| custom_signal | 44 | 80.914% | 71.654% | 71.832% | 2009 | fail |
| flat_signal | 44 | 99.872% | 88.067% | 88.013% | 2048 | pass |
| custom_null | 44 | 33.978% | 33.345% | 33.282% | 2048 | null control |

## Learning curve

| Arm | Seed | Step | Accuracy | Target probability |
|---|---:|---:|---:|---:|
| custom_signal | 42 | 0 | 34.955% | 33.334% |
| custom_signal | 42 | 16384 | 38.147% | 33.494% |
| custom_signal | 42 | 32768 | 35.455% | 33.997% |
| custom_signal | 42 | 65536 | 98.907% | 86.431% |
| flat_signal | 42 | 0 | 30.768% | 33.327% |
| flat_signal | 42 | 16384 | 61.108% | 34.324% |
| flat_signal | 42 | 32768 | 86.700% | 45.493% |
| flat_signal | 42 | 65536 | 99.945% | 87.276% |
| custom_null | 42 | 0 | 33.356% | 33.334% |
| custom_null | 42 | 16384 | 33.148% | 33.332% |
| custom_null | 42 | 32768 | 33.221% | 33.333% |
| custom_null | 42 | 65536 | 33.228% | 33.330% |
| custom_signal | 43 | 0 | 34.790% | 33.334% |
| custom_signal | 43 | 16384 | 34.857% | 33.523% |
| custom_signal | 43 | 32768 | 44.391% | 34.168% |
| custom_signal | 43 | 65536 | 78.204% | 69.798% |
| flat_signal | 43 | 0 | 33.917% | 33.335% |
| flat_signal | 43 | 16384 | 74.933% | 34.452% |
| flat_signal | 43 | 32768 | 93.048% | 47.544% |
| flat_signal | 43 | 65536 | 99.963% | 87.251% |
| custom_null | 43 | 0 | 33.417% | 33.333% |
| custom_null | 43 | 16384 | 33.264% | 33.332% |
| custom_null | 43 | 32768 | 33.264% | 33.332% |
| custom_null | 43 | 65536 | 33.264% | 33.334% |
| custom_signal | 44 | 0 | 33.044% | 33.333% |
| custom_signal | 44 | 16384 | 33.691% | 33.516% |
| custom_signal | 44 | 32768 | 38.196% | 34.088% |
| custom_signal | 44 | 65536 | 80.914% | 71.654% |
| flat_signal | 44 | 0 | 31.268% | 33.324% |
| flat_signal | 44 | 16384 | 74.585% | 34.494% |
| flat_signal | 44 | 32768 | 79.224% | 47.542% |
| flat_signal | 44 | 65536 | 99.872% | 88.067% |
| custom_null | 44 | 0 | 33.173% | 33.333% |
| custom_null | 44 | 16384 | 33.997% | 33.336% |
| custom_null | 44 | 32768 | 33.978% | 33.342% |
| custom_null | 44 | 65536 | 33.978% | 33.345% |

## Final class recall

Descriptive only; these class-wise outcomes did not select a seed or change the gate.
| Arm | Seed | Cue 0 recall | Cue 1 recall | Cue 2 recall |
|---|---:|---:|---:|---:|
| custom_signal | 42 | 99.390% | 97.334% | 99.963% |
| flat_signal | 42 | 99.946% | 99.888% | 100.000% |
| custom_signal | 43 | 99.672% | 34.700% | 99.963% |
| flat_signal | 43 | 99.982% | 99.982% | 99.927% |
| custom_signal | 44 | 100.000% | 99.692% | 42.946% |
| flat_signal | 44 | 99.963% | 99.982% | 99.670% |

## Decision

Registered full gate: **FAIL**.
Custom all-seed signal gate: False; flat all-seed gate: True; null valid: True.

The flat recurrent comparator passes all three seeds; the custom
extractor recipe does not. This narrows the next question to custom
representation/optimization reliability under this fixed easy task.
The arms differ in extractor, parameter count and random initialization
draws; this experiment does not identify which internal component caused
the gap. It does not establish the cause of negative market PnL.
Preserve failed seeds. Do not add layers, extend this endpoint, or
promote the flat policy directly to market training.
See [next study boundary](next_study_boundary.md).

## Verification and limits

Final unit-suite and focused-test results are preserved in recovery_full_tests.log and recovery_focused_tests.log.
The shared active clock recorded1447.3seconds including numerical replay and saved-array arithmetic.
Independent saved-array verification took 1.169 seconds; combined active work 1448.5 seconds remains below the six-hour cap.
Hash/metadata verifier checked193artifacts,9cells and36checkpoint pairs with no extra model inference.
The independent prelaunch review findings were fixed before the first run;
postrun review scope is recorded separately in review.md. Never infer its
completion merely from this report being generated.
The parent v4.33 rollout/batch/epochs recipe is smaller than production.
An immediate synthetic cue does not exercise market feature quality,
execution costs, delayed credit, sparse entries or chronological market transfer.
Argmax accuracy can rise without a sufficiently decisive sampled policy;
therefore both accuracy and correct-target probability were preregistered.
No threshold, seed, learning-rate or endpoint was selected after outcomes.
A Windows telemetry-file sharing violation stopped the first process after
two completed signal cells. The recovered run verified/copied those exact
pairs and trained only the remaining seven cells; no completed model was
retrained. Prior314.512active seconds remain included in the6hbudget.
Original output/source snapshots and the51-file recovery manifest remain
preserved. Only monitoring retry/recovery behavior changed after interruption.

Saved-artifact verification only:
```powershell
python experiments/ppo_learning_gate.py verify
```

# Entropy comparison results

Fixed final-model validation with real costs and funding. No test-set selection.

| Entropy | Seed | Return | Drawdown | Trades | Resumed |
|---:|---:|---:|---:|---:|---|
| 0.03 | 42 | -14.849% | 16.196% | 475 | False |
| 0.003 | 42 | -11.730% | 13.593% | 345 | False |
| 0.03 | 43 | -23.887% | 24.156% | 422 | False |
| 0.003 | 43 | -26.562% | 27.605% | 600 | False |
| 0.03 | 44 | -31.246% | 31.929% | 580 | False |
| 0.003 | 44 | -32.199% | 32.582% | 601 | False |

Paired return deltas (.003 minus .03): [3.1189635702388117, -2.675050568646256, -0.9530800126640493] percentage points.
Mean delta: -0.170 pp. Flat/no-trade reference: 0%.

Read resumed flags: a recovery restarts simulator/RNG state and is not bitwise identical.
The original baseline did not record full package/hardware metadata; exact historical runtime equivalence cannot be proven.

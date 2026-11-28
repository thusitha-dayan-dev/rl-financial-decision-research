# Preflight verification

Passed before the full training launch.

- Source/data hashes and all training/environment recipe fields match the baseline except the intended network dropout change.
- All initial network parameters and eval-mode action likelihoods are identical with seed 42.
- Five dropout layers change from 0.2 to 0.0. In a 64-step synthetic recurrent sequence, unchanged-weight likelihood ratio maximum error is 0.002081 with dropout and 0 without it. This is a numerical check, not a profitability result.
- Actual trainer learned for 64 steps and resumed to 96 on a separate 96-row fixture. Actor parameters changed in both phases; overwrite protection, exact saved pairs and scheduled evaluation checks passed.
- Report arithmetic was checked on eight synthetic matched deltas plus an exact-final delta, and mismatched evaluation grids were rejected.
- The actual full run's first 16,384-step logged rollout matches the baseline in episode reward, episode length and logged risk summaries. These rounded log values support comparability but do not prove bitwise equality of all trajectories.

Full 2M-step profitability comparison is still running. Original v4.7 source, data and model artifacts were preserved.

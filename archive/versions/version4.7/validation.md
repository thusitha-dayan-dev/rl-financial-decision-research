# Version 4.7 validation

## Follow-up review — 2026-09-28

The earlier 64-step smoke below validated construction, saving/loading and
prediction, but did not resume optimizer training through train_trading_agent.
The follow-up found and corrected recovery and compatibility defects:

- Hashing the full config file rejected the ordinary change from
  RESUME_FROM_CHECKPOINT=False to True. Compatibility now uses learning,
  execution and preprocessing values plus core implementation hashes.
  Operational flags, locations, CLI model selection and an extended training
  budget do not invalidate a compatible policy.
- Recovery now considers interrupted and final saves as well as periodic
  checkpoints. At equal timesteps it prefers the final post-update snapshot.
  An explicit resume with no usable artifact fails rather than starting over.
- A fresh run cannot overwrite previous run artifacts. A new RUN_VERSION or
  explicit resume is required when model files already exist.
- Automatic evaluation uses crossed timestep thresholds, so vector-worker
  increments cannot skip a requested evaluation interval.
- The validation dataset's continuity and ordered schema are checked before
  worker creation.

Current evidence:

- python -m unittest discover -s tests -v: **35 tests passed**.
- python tests/review_v47_integration.py: invoked the actual production trainer,
  trained 64 timesteps, blocked a fresh overwrite, then resumed to 96 timesteps.
  The run identity persisted and policy weights changed after resumed training.
  Both friction evaluations ran at steps 32, 62 and 94 with an intentionally
  non-divisible interval of 31. The standalone loader/backtest completed 95
  transitions after loading the final model on CUDA.
- Integration used 96-row validation-derived fixtures with shortened rollouts,
  two workers and one PPO epoch. The fixture named test was also a validation
  slice; held-out test data was not used for policy evaluation.
- Results: validation/review_integration.json. The detailed log and artifact
  directory are identified there. These fixtures are isolated under a unique
  models/version4.7/review_* directory.
- All three dataset SHA256 values match the saved dataset manifest. Validation
  and test DataFrames match their original values exactly; the train split has
  63 fewer rows. All frozen split start/end timestamps match the manifest.

No full 2-million-step training or profitability claim follows from these checks.

## Earlier checks (before the follow-up corrections)

- python -m unittest discover -s tests -v: 33 tests passed. Coverage includes
  long/short gap and intrabar fill causality, missing-candle session boundaries,
  bounded timeframe joins and frozen split dates, feature-schema and normalizer
  pairing, checkpoint recovery, and best-score resume.
- python merge_timeframes.py: repeat run preserved the frozen split bounds.
  Training contains 215,477 rows and 31 session breaks; validation has 43,187
  contiguous rows; test has 43,188 contiguous rows. The original v4.6 split
  files were left in place.
- python tests/validate_v47.py: a 64-timestep CPU PPO smoke used two workers
  and the training environment factory. It saved paired periodic/final
  artifacts, selected and verified the step-64 checkpoint, reloaded the final
  model and normalizer, and initialized the strict evaluator on the registered
  validation split.

The smoke run checks training and artifact plumbing only. It is not a
profitability run; the configured 2-million-step training and any held-out
test-set performance evaluation remain unrun.

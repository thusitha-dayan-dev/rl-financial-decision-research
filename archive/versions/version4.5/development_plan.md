# Version 4.5 Development Plan

## Baseline

Train a fresh PPO model from the v4.5 code and regenerated v4.4-compatible processed parquet files. Do not resume a v4.4 checkpoint because the feature extractor contract changed.

## Required pre-training checks

1. Confirm the environment reports `n_market_features=60`, `n_account_features=16`, and `obs_shape=76` before frame stacking.
2. Confirm the final four market columns are `hour_sin`, `hour_cos`, `dow_sin`, and `dow_cos`.
3. Confirm the extractor reports `n_time_features=4` and `n_quant_features=56`.
4. Confirm processed data remains outside Git and raw data rules are unchanged.

## Focused behavior checks

1. Open one position, emit an invalid OPEN action while `max_positions=1`, and verify trailing risk management still executes after the minimum hold age.
2. Verify a valid HOLD action and an invalid OPEN action have the same risk-management path when the position state is otherwise identical.
3. Verify the PPO model's live `batch_size` equals `config.BATCH_SIZE` after construction.
4. Verify the evaluation callback loads the VecNormalize snapshot produced for the same evaluation step.

## Controlled follow-up experiments

Run only after the baseline is green:

- Holding gate: 8, 16, and 48 steps.
- Action space: current fixed SL/TP actions versus an experimental CLOSE action.
- Features: current v4.5 features versus a 5-minute-feature ablation.
- Credit assignment: compare GAE lambda values only after holding behavior is understood.
- Supervised diagnostic: label entry states with environment-consistent long and short payoff, then compare a simple classifier with PPO.

Every experiment must have a separate run version and must keep the train/validation/test split and friction settings fixed.

# Version 2.7 Changelog & Implementation Notes

## Goal
Address the "churning" and "zero-trade paralysis" issues observed in v2.6 without removing the flat/directional penalties, by giving the agent a better environment to learn a profitable edge.

## Changes Implemented

1. **Extended Fee Curriculum (`train_agent.py`)**
   - `warmup_fraction` increased from 0.02 to 0.20. The agent now experiences zero fees for the first 20% of training, allowing it to explore and find winning patterns before being taxed.
   - `ramp_fraction` increased from 0.10 to 0.50. Full fees are only applied after 50% of the training is complete, creating a smoother transition.

2. **Improved Risk/Reward Constraints (`trading_env.py`)**
   - `SL_MULT_RANGE` changed from `(1.5, 4.0)` to `(1.0, 2.5)`. This tightens the maximum allowed stop-loss, limiting downside risk.
   - `TP_MULT_RANGE` changed from `(1.5, 3.0)` to `(1.5, 4.0)`. This increases the maximum take-profit, allowing the agent to capture larger trends.
   - Combined, these changes force a positive risk-to-reward ratio, reducing the win rate required to be profitable.

3. **Versioning and Logging (`train_agent.py`)**
   - Updated `RUN_VERSION` to `version2.7`.
   - Directed stdout logs to `versions/version2.7/v2.7.log`.
   - Updated checkpoint and evaluation directories to `models/checkpoints_v2_7` and `models/eval_results_{mode}_v2_7` respectively to prevent overwriting v2.6 data.

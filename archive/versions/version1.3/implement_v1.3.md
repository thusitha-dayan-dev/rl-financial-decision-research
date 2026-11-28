# 🛠️ Implementation Plan v1.3: Full Codebase Refactor & Bug Fixes

Based on your comprehensive analysis and the required fixes you provided, here is the structured implementation plan. *(Note: Phase 1's Funding Rate and Action Squeeze fixes were successfully completed in our previous session, so I will focus on the remaining logic).*

## Phase 1: Environment Logic (Remaining Fixes)
### Rebalance Drawdown Penalties (`trading_env.py`)
- **Current State:** Hardcoded `-5.0` and `-10.0` penalties for 10% and 20% drawdowns. This makes the agent terrified of risk.
- **Proposed Fix:** Scale the penalties down significantly. 
  - `> 10% drawdown`: `-1.0` penalty
  - `> 20% drawdown`: `-2.0` penalty
  This keeps the agent focused on the Symlog Return reward rather than freezing up due to fear.

## Phase 2: Critical Data Pipeline Fixes
### Fix the Multi-Timeframe "Blindness" Bug (`trading_env.py`)
- **Current State:** `.pct_change()` is applied blindly to forward-filled HTF data (4-h, 1-d), resulting in mostly `0.0` values. The neural network cannot see the HTF trend structure.
- **Proposed Fix:** 
  - Stop applying `.pct_change()` to HTF columns (columns starting with `4-h_` or `1-d_`).
  - Calculate the relative distance from the current 15-m close:
    `df[htf_col] = (raw_close - df[htf_col]) / (df[htf_col] + 1e-8)`
  - Keep `.pct_change()` exclusively for base timeframe (15-m) price columns.

### Fix the Infinite VWAP Bug (`feature_engineering.py`)
- **Current State:** VWAP uses `.cumsum()`, causing the volume denominator to grow infinitely over years of data, flattening the VWAP line and destroying its predictive value.
- **Proposed Fix:** Replace `.cumsum()` with a 96-period rolling window:
  ```python
  rolling_vp = (typical_price * df['volume']).rolling(window=96).sum()
  rolling_vol = df['volume'].rolling(window=96).sum()
  df['VWAP'] = rolling_vp / (rolling_vol + 1e-10)
  ```

## Phase 3: Hyperparameter Tuning (`train_agent.py`)
- **Current State:** The agent converges to local minima (often just spamming one direction) because exploration is too weak, learning rate decays too fast, and market spikes distort the normalized observations.
- **Proposed Fix:**
  - Increase `ent_coef` from `0.001` to `0.01` (forces aggressive exploration).
  - Reduce `learning_rate` from `0.0003` to `0.0001` (increases stability).
  - Increase `n_steps` to `2048` and `n_epochs` to `10` (longer horizons, more updates per batch).
  - Reduce `clip_obs` from `15.0` to `5.0` in `VecNormalize` (caps massive volatility spikes to prevent NN destabilization).

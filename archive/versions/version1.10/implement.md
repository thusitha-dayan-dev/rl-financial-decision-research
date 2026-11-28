# Version 1.10 Implementation Notes
**Date:** August 08, 2026
**Focus:** Neutralizing the "Wall of Fear" and "Continuous Signal Landmine" Gradient Traps

## Architectural Changes & Mathematical Fixes

### 1. Hysteresis Deadzone Implemented (`trading_env.py`)
- **Issue:** The previous action space mapped the center zone to `direction = 0` ("Close All"). Random noise from the policy's standard deviation $\sigma$ created a high probability of accidentally dropping into this zone, forcing an explicit "Close All". The agent accidentally liquidated perfectly good positions, realized spread and fees, and learned that holding trades resulted in guaranteed negative returns (The Hyper-Churning Trap), pushing the policy mean to 0.00.
- **Fix:** Replaced the explicit "Close All" center zone with a true target-position hysteresis threshold.
  - `> 0.15`: Target LONG (Open Long or Hold Long)
  - `< -0.15`: Target SHORT (Open Short or Hold Short)
  - `[-0.15, 0.15]`: DO NOTHING (Hold current position).
  The agent can now comfortably hold trades to maturity without noise-induced micro-churning.

### 2. Curriculum Volatility Spread Leak Patched (`trading_env.py`)
- **Issue:** The `FeeCurriculumCallback` zeroed out transaction fees and spread during the warmup phase, but in `_get_spread()`, the volatility adjustment (`raw_atr * 0.05`) completely bypassed the curriculum multiplier. Even at step 1 of training, opening a trade instantly incurred a massive spread penalty, paralyzing the agent with execution friction before it could learn.
- **Fix:** Ensured `friction_mult` applies to the entire spread calculation: `return (base + vol_adj) * mult`. The agent now experiences true 0.0 execution friction during early curriculum warmup.

### 3. PPO Gamma Bound Alignment (`train_agent.py`)
- **Issue:** PPO was using `gamma=0.999`, but the specific Backpropagation Through Time (BPTT) optimization bounds for this timeframe called for a tighter horizon.
- **Fix:** Reverted `gamma` from `0.999` to `0.995` to perfectly match the requested optimization bounds (evaluating a time horizon of ~200 steps / 50 hours).

### 4. Symlog Concavity Trap Removed (`trading_env.py`)
- **Issue:** The concave `symlog_return` function mathematically punished the agent for holding through market chop due to Jensen's inequality.
- **Fix:** Replaced the symlog transformation with a pure linear percentage return (`reward += equity_change * 1000.0`), restoring symmetric incentives for large vs. small moves.

### 5. State-Action Visibility Restored (The Amnesia Trap) (`trading_env.py`)
- **Issue:** The agent had no feature in the observation space to tell it whether it was currently Long or Short.
- **Fix:** Injected `current_direction` (+1.0 for Long, -1.0 for Short, 0.0 for Flat) into the 13th slot of the `account` observation array, giving the agent full portfolio visibility.

### 6. True-Cost DCA Guardrails (`trading_env.py`)
- **Issue:** The pyramiding logic checked if the last position was in profit using raw price, ignoring immediate execution costs (slippage/spread), creating an illusion of profit.
- **Fix:** The `pnl_pct` guardrail now calculates true net profit using `adj_exit`, forcing the agent to only pyramid on genuinely winning trades.

---

## 100x Deep Systemic Audit: Data Topology Fixes

### 7. Feature Culling & Multicollinearity Purge (`feature_engineering.py`)
- **Issue:** The GRN was mathematically suffocated by redundant, collinear variables (`Williams_R`, `Stoch_RSI_K/D`, `Aroon_up/down`, `Parkinson_vol`, `volatility_20`), wasting attention and gating capacity.
- **Fix:** Purged all structurally collinear variants. Kept primary orthogonal representations (`RSI_14` for momentum, `Garman_Klass_vol` for volatility). 

### 8. The Absolute Raw Price Leak Plugged (`feature_engineering.py` & `trading_env.py`)
- **Issue:** `BB_upper`, `BB_lower`, and `VWAP` were passing into the environment as raw absolute BTC prices ($60,000+), bypassing scaling loops and completely destroying LayerNorm variance bounds.
- **Fix:** Extracted correctly scaled derivatives (`BB_pct`, `BB_width`, `VWAP_dist`) natively and surgically deleted all raw absolute price remnants from the state array.

### 9. MACD Micro-Gradient Collapse Solved (`feature_engineering.py`)
- **Issue:** MACD was divided by `close` resulting in a microscopic gradient signal (`0.0016`) that vanished into the floating-point noise floor inside the LayerNorm blocks.
- **Fix:** Rewrote MACD normalization natively (`MACD / EMA_26`) to create robust `MACD_pct` and `MACD_hist_pct` features, then routed them into the 672-period Rolling Z-Score Standardization pipeline for unit variance.

### 10. The Time2Vec Sawtooth Crash Resolved (`feature_engineering.py` & `trading_env.py`)
- **Issue:** Supplying `Time2Vec` with cyclical `hour` and `day_of_week` logic created a modulo Sawtooth wave. When 23:00 wrapped to 00:00, it fed a violent discontinuous shockwave into the Sine embedding weights.
- **Fix:** Scrapped all cyclical time extraction. Engineered strictly continuous, monotonic time sequences (`fractional_days` and `fractional_weeks` via absolute Unix timestamps). Time2Vec now correctly extracts periodic frequencies natively using its differentiable Sine projections without daily discontinuity spikes.

### 11. The Outlier Asymmetric Clipping Trap Patched (`trading_env.py`)
- **Issue:** The environment used `.pct_change()` with a hard clip of `[-0.15, 0.15]`. Percentage changes are asymmetric, and the hard clip structurally lobotomized the network's exposure to massive tail-risk crashes (the exact situations we want the agent to learn gap-risk avoidance).
- **Fix:** Replaced `.pct_change()` with structurally symmetric Logarithmic Returns (`np.log(df / df.shift(1))`). Removed all hard capping, restoring the mathematical integrity of the asset's tail volatility.

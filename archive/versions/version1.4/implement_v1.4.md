# 🛠️ Implementation Plan v1.4: Full Reward Overhaul, Network Fixes & Stability Improvements

Based on comprehensive analysis of the v1.3 training log (3.2M steps observed), the following issues were identified and fixed across 4 files. A subsequent **pre-training deep code review** (Phase 5) uncovered 4 additional logic bugs that were also fixed before training.

---

## Phase 1: Reward Function Overhaul (`trading_env.py`)

### 1a. Amplify PnL Signal (Fix: explained_variance ~0.99 Bug)
- **Root Cause:** Constant per-step costs (fees, penalties) dominated the reward signal. Value function memorized fixed costs instead of learning market dynamics, causing artificially high `explained_variance` (0.98–0.99) throughout v1.3.
- **Fix:**
  - Symlog multiplier raised `100 → 200`, scale factor `2.0 → 3.0`
  - PnL signal now dominates over constant cost terms

### 1b. Rebalanced Downside Penalty
- **Current State:** `(draw * 100) * 0.5` — too large, contributes to signal domination problem.
- **Fix:** `(draw * 50) * 0.3` — halved to prevent constant-cost dominance.

### 1c. Rebalanced Drawdown Thresholds
- **Current State:** Penalties fired too early (>3%) with aggressive multiplier (20x), making agent overly risk-averse.
- **Fix:**
  - `> 3% -> (DD^2)*20` removed
  - `> 5% -> (DD^2)*10` (gentler at small drawdowns)
  - `> 15% -> -1.5` (was >10% -> -1.0)
  - `> 30% -> -3.0` (was >20% -> -2.0, now only fires at extreme levels)

### 1d. TP Hit Bonus (New)
- **Rationale:** Agent had no positive reinforcement for good exit discipline. v1.3 showed agent often holding past TP or manually closing.
- **Fix:** When a position closes via `tp` or `gap_tp` with positive PnL, add `+10%` of realized PnL as bonus — stored in `closed_trade_rewards` only, NOT in `realized_pnl_history` (see Phase 5a).

### 1e. Win Rate Bonus (New)
- **Rationale:** No reward signal for consistent profitability across multiple trades.
- **Fix:** If last 10 trades (raw PnL) have >50% win rate, add up to `+0.25` bonus: `(win_rate - 0.5) * 0.5`

### 1f. Proportional Time-Flat Penalty (New)
- **Current State:** No penalty for doing nothing, risking "do nothing" local optimum.
- **Fix:** After 20 consecutive idle steps with no positions, growing penalty: `min(0.005 * (time_flat - 20), 0.5)`
  - NOT a constant per-step cost (avoids polluting reward signal)
  - Only activates after a grace period of 20 steps

---

## Phase 2: Training Hyperparameter Fixes (`train_agent.py`)

### 2a. Learning Rate Schedule with Floor
- **Current State:** `cosine_schedule(2e-05)` decays to effectively zero by 5M steps. At the v1.3 log end (3.2M steps, 63% complete), LR had already dropped to `5.96e-06` — too low for meaningful updates.
- **Fix:** New `cosine_schedule_with_floor(initial=3e-05, floor=5e-7)` function:
  - Higher initial LR (`2e-05 -> 3e-05`)
  - Guaranteed minimum floor (`5e-7`) — never reaches zero
  - At 8M steps: LR = `5e-7` (gentle fine-tuning), not zero

### 2b. Hyperparameter Adjustments
- `ent_coef`: `0.005 -> 0.008` (more exploration encouraged)
- `vf_coef`: `0.5 -> 0.35` (reduces value function dominance, helps fix explained_variance issue)
- `target_kl`: `0.07 -> 0.1` (allows more policy shift per update, reduces unnecessary early stops)
- `max_grad_norm`: `0.5 -> 0.4` (stricter gradient clipping for stability)

### 2c. Training Duration
- `TOTAL_STEPS`: `5,000,000 -> 8,000,000`
- **Reason:** v1.3 log showed model still actively improving at 3.2M steps (ep_rew_mean trending from -364 downward). Training was cut short — more steps needed.

### 2d. EarlyStopOnPlateauCallback (New) *(updated — see also Phase 5d)*
- **Rationale:** With 8M steps, wasted compute is a concern if model plateaus.
- **Fix:** New callback monitors `eval/mean_reward`. If no improvement > 50 units in 15 consecutive evaluations, training stops automatically.
- Uses `_on_rollout_end()` (not `_on_step`) for correct SB3 logger timing (see Phase 5d).

### 2e. Log Path Update
- Output now goes to `versions/version1.4/v1.4.log`

---

## Phase 3: OBV Rolling Fix (`feature_engineering.py`)

### 3a. Fix Infinite OBV Cumsum
- **Current State:** `OBV = cumsum(sign(close_diff) * volume)` — grows to extremely large values over years of data, destroying its predictive signal (same class of bug as the VWAP cumsum fixed in v1.3).
- **Fix:** 200-period rolling window normalized by rolling volume:
  ```python
  obv_raw = (np.sign(df['close'].diff()) * df['volume']).fillna(0)
  df['OBV'] = obv_raw.rolling(200).sum() / (df['volume'].rolling(200).sum() + 1e-10)
  ```
  > **Note:** Requires data reprocess — run `feature_engineering.py` then `merge_timeframes.py` before training.

---

## Phase 4: Neural Network Bug Fixes (`custom_networks.py`)

### 4a. Time2Vec Parameter Shape Mismatch (Critical Bug)
- **Current State:** `w0 = randn(in_features, 1)` and `w = randn(in_features, out_features-1)` — when `tau` is unsqueezed to 4D `[batch, seq, in_features, 1]`, PyTorch silently broadcast these incorrectly, producing wrong per-timestep learned frequencies.
- **Fix:** Explicit 4D parameter shapes:
  - `w0 = randn(1, 1, in_features, 1)` — unambiguous broadcast
  - `w = randn(1, 1, in_features, out_features-1)` — correct frequency learning

### 4b. Time2Vec Flatten Logic
- **Current State:** Used `tau.shape[0]` for reshape after `unsqueeze(1)` had already been applied — shape tracking inconsistency.
- **Fix:** Save `original_batch = tau.shape[0]` BEFORE `unsqueeze`, use saved value for reshape.

### 4c. GatedResidualBlock 3D Input Handling
- **Current State:** 3D input `[batch, seq, features]` passed directly to `nn.Linear` + `nn.LayerNorm` — technically runs but `LayerNorm` behavior differs in 3D vs 2D. Potential issues in TQC frame-stack mode.
- **Fix:** Explicit reshape: `x.reshape(batch*seq, feat)` -> process -> `result.reshape(batch, seq, -1)`. Guarantees correct LayerNorm behavior across all modes.

### 4d. Conditional Attention Instantiation
- **Current State:** `nn.MultiheadAttention` and `nn.LayerNorm` always created in `__init__` even when `use_attention=False` — wastes GPU memory during RecurrentPPO training.
- **Fix:** Both layers wrapped in `if use_attention:` guard — only created when needed.

---

## Phase 5: Pre-Training Logic Bug Fixes (`trading_env.py`, `train_agent.py`)

*Discovered during deep code review before training start. All 4 bugs verified with automated tests and live environment run (50 steps, env functional: OK).*

### 5a. TP Bonus Win-Rate Double Counting (`trading_env.py`) 🔴
- **Root Cause:** TP bonus was appended to `realized_pnl_history[-1]` (inflating the value). The win-rate check then read from the same list — barely-losing trades appeared profitable, creating a false positive incentive loop.
- **Consequence:** Agent would learn to chase TP exits not for genuine profit but for the double reward signal.
- **Fix:**
  - TP bonus stored in a **separate** `tp_bonus_history` list
  - `realized_pnl_history` stores **raw PnL only** — used for win-rate calculation
  - `closed_trade_rewards` still includes bonus — used for step reward signal

### 5b. `time_flat` Reset on Blocked Actions (`trading_env.py`) 🔴
- **Root Cause:** `time_flat = 0 if len(self.positions) > 0` reset the idle counter whenever positions existed — even if the attempted `_open_position()` was **silently blocked** (max_positions hit, DCA guard, insufficient margin).
- **Consequence:** Agent could hold existing positions and repeatedly attempt blocked opens to avoid the time-flat penalty without actually trading.
- **Fix:** `if success: self.time_flat = 0` — only resets on a **genuinely successful** position open.

### 5c. Sortino 187x Over-Annualization (`trading_env.py`) 🔴
- **Root Cause:** `sqrt(96 * 365) = 187` annualization factor applied to only 30 equity-history steps (= 7.5 hours of real data). This inflated the Sortino to +/-10 (clipped), meaning it could contribute up to `+/-0.1` per step — larger than most PnL signals.
- **Consequence:** Reward signal polluted by a mathematically incorrect annualization; agent behavior distorted.
- **Fix:** Replaced Sortino with a **rolling z-score** (`mean_ret / std_ret`) of 20 equity-history steps:
  - No annualization (scale-agnostic)
  - Clipped to +/-3.0, contribution capped at +/-0.15 per step
  - Correctly measures risk-adjusted consistency without time-horizon assumptions

### 5d. `EarlyStopOnPlateauCallback` Timing Bug (`train_agent.py`) 🔴
- **Root Cause:** Callback used `_on_step()` to check `logger.name_to_value['eval/mean_reward']`. In SB3, `EvalCallback` writes metrics and calls `logger.dump()` at the **end of its evaluation run** — the key is only populated AFTER `dump()` completes, which happens between rollouts, not between individual environment steps.
- **Consequence 1:** Key never found during `_on_step()` -> early stopping never triggers.
- **Consequence 2:** `_on_step()` called every single environment step (millions of times) with a dict lookup — unnecessary overhead.
- **Fix:**
  - Logic moved to `_on_rollout_end()` — called once per rollout boundary, correctly timed after `dump()`
  - `_on_step()` now simply checks a `_should_stop` flag (O(1), minimal overhead)

### 5e. `batch_size=1024` Too Large for RecurrentPPO LSTM (`train_agent.py`) 🔴
- **Root Cause:** In RecurrentPPO, `batch_size` controls how many **sequential** timesteps are processed per minibatch (BPTT window), unlike standard PPO where batches are random and order-independent.
- **Consequence of `batch_size=1024`:**
  - BPTT over 1024 steps -> severe vanishing gradients -> LSTM cannot learn long-range dependencies
  - Only 16 minibatches/epoch -> 160 gradient steps per rollout -> slow learning
  - Larger per-step policy updates -> more KL spikes (consistent with v1.3 early stopping warnings)
- **Fix:** `batch_size=1024 -> 512`
  - 32 minibatches/epoch -> 320 gradient steps per rollout (2x more learning)
  - Shorter BPTT window -> better LSTM gradient flow
  - Still satisfies divisibility: `16384 % 512 = 0` ✅

# Version 4.0 Changelog

## Why v4.0 (Not v3.1)

Audit of v1.0-v3.0 eval results against buy-and-hold (+93.7%) confirmed:
- No checkpoint has positive real-friction alpha
- Every version learned to maximise shaped RL reward, not account equity
- Continuing to patch reward terms creates new exploits (arms race)

**v4.0 is a thin-MDP reset, not an incremental fix.**

---

## Changes from v3.0

### Reward (trading_env.py)
| Removed | Reason |
|---------|--------|
| Time-in-Profit bonus (+0.005/step) | Farmable via long bias on bull tape |
| T9 Directional Balance Penalty | Taxed the only surviving strategy in +94% BH market |
| Rolling z-score bonus | Non-equity shaping |
| TP hit bonus (10% of realized PnL) | Creates incentive to chase TPs regardless of alpha |
| Action jitter penalty | Irrelevant with Discrete actions |

**New reward:** reward = log(equity_t / equity_{t-1}) x 100 + entry_cost_penalty
Every fee, slippage, and funding charge already reduces equity -- already in the signal.

### Action Space (trading_env.py)
- **Before:** Box([-1,1], shape=(4,)) -- direction, SL mult, TP mult, size (4D continuous)
- **After:** Discrete(3) -- 0=HOLD, 1=OPEN_LONG, 2=OPEN_SHORT
- Fixed: SL=1.5xATR, TP=3.0xATR (R:R=1:2), size=8% equity

### Hold Enforcement Fix (trading_env.py)
- **Bug:** all([]) == True -- flat book could re-enter after only 8 steps
- **Fix:** Two gates: (1) since_last_exit >= 48, (2) all open positions aged >= 48
- Trailing SL/TP now frozen until position age >= min_holding_steps

### Training Config (train_agent.py)
| Setting | v3.0 | v4.0 | Reason |
|---------|-------|-------|--------|
| RESUME_FROM_CHECKPOINT | True | False | Reward changed |
| TOTAL_STEPS | 6.4M | 2M | Smoke test first |
| LoggerWriter | "w" overwrite | "a" append | Preserve crash history |
| eval_results_dir | _v2_7/ | _{RUN_VERSION}/ | Correct version tag |
| FeeCurriculumCallback | Present (BUG-E) | Removed | Full friction from step 0 |
| max_positions | 3 | 1 | Thin MDP |
| reentry_cooldown_steps | 8 | 48 | Aligned with hold period |
| entry_cost_penalty | 1.0 | 0.0 | Cost already in equity |
| target_kl | 0.03 | 0.05 | Reduce 282 early stops |
| ent_coef | 0.005 | 0.01 | More exploration for discrete |
| TensorBoard dir | ppo_crypto_tensorboard/ | .../version4.0/ | Version-tagged |

---

## Smoke Test Pass Conditions (@ 2M steps)

| Metric | Pass Condition |
|--------|---------------|
| ep_rew_mean | Upward trend after 500k steps |
| avg_holding_duration | >= 48 steps (hold gate working) |
| total_trades | <= theoretical max ~10k (no bypass) |
| Zero-friction eval return | >= 0% (features have edge) |
| Real-friction eval return | > -30% (better than v2.8 -63%) |

---

*Created: 2026-09-18 | v4.0 thin-MDP rebuild*

### Version Folder Architecture (Update)
- All training artifacts are now explicitly saved inside `versions/version4.0/` to ensure perfect isolation:
  - **Logs:** `versions/version4.0/v4.0.log`
  - **Checkpoints:** `versions/version4.0/checkpoints/`
  - **Eval Results:** `versions/version4.0/eval_results/`
  - **Best Model:** `versions/version4.0/best_model/`
  - **TensorBoard:** `versions/version4.0/tensorboard/`
  - **Final/Interrupted Models:** `versions/version4.0/`

This ensures that restarting or changing versions does not accidentally overwrite or mix models from previous rewards.

### Architecture Update (Revision)
- Text logs and documentation are kept in `versions/version4.0/`
- All models, checkpoints, tensorboard, and results are stored in **`models/version4.0/`**:
  - `models/version4.0/checkpoints/`
  - `models/version4.0/eval_results/`
  - `models/version4.0/best_model/`
  - `models/version4.0/tensorboard/`
  - `models/version4.0/ppo_btc_trader_final.zip`

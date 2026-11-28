# Version 4.1 Changelog — Data Pipeline Fix
**Date:** 2026-09-18

## Critical Bug Fixes

### BUG #1: RSI Completely Missing (feature_engineering.py:44)
- **Problem:** RSI_14 was calculated but stored as local variable, never saved to DataFrame
- **Fix:** Changed `rsi_14 = ...` to `df['RSI_14'] = ...`
- **Impact:** RSI was MISSING from ALL 24 previous versions!

### BUG #2: 7 Dead Features — 5-m Raw Prices Clipped to Constant 5.0 (trading_env.py)
- **Problem:** 5-m raw prices ($65,000) and volumes were never normalized, clipped to flat 5.0
- **Fix:** Added to cols_to_drop via config.py DEAD_5M_FEATURES list
- **Removed:** 5-m_open, 5-m_high, 5-m_low, 5-m_close, 5-m_ATR_14, 5-m_volume, 5-m_taker_buy_base

### BUG #3: CCI/ADX Double-Normalized to Near-Zero (trading_env.py:114-117)
- **Problem:** feature_engineering.py divided CCI by 200, trading_env.py divided by 200 AGAIN (total /40,000)
- **Fix:** Removed second division. CCI and ADX now maintain proper [-1,1] range
- **Affected:** CCI_20 x5 timeframes, ADX_14 x5 timeframes, regime account feature

### BUG #4: Time2Vec Getting Dead Constants (custom_networks.py + trading_env.py)
- **Problem:** Time2Vec expected last 6 cols = 15-m time features, but 1-d cols were last (merged last)
- **Fix:** Reorder columns in trading_env.py so 15-m time features are explicitly placed LAST
- **Result:** Time2Vec now receives real intraday signals (std=0.70) instead of constants (std=0.0)

## Noise Removal
- Removed 24 redundant time feature duplicates (same dow/month across 5 timeframes)
- Total market features reduced: 134 → 108

## Config Centralization
- All hardcoded values in trading_env.py and trading_evaluator.py now import from config.py
- trading_evaluator.py max_positions fixed: 3 → 1 (matches training)
- trading_evaluator.py now passes min_holding_steps, reentry_cooldown_steps, entry_cost_penalty

## Data Pipeline Re-run
- feature_engineering.py re-run: now outputs 30 features per timeframe (was 29, +RSI_14)
- merge_timeframes.py re-run: train/val/test parquet files regenerated

## Verification Results
- Market features: 108 (was 134)
- Account features: 16 (unchanged)
- Total obs shape: 124 (was 150)
- RSI columns: 5 (was 0)
- Constant/dead columns: 0 (was 7+)
- Time2Vec input std: 0.70+ (was ~0.0)
- Sanity check: PASSED

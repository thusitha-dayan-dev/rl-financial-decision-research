# v4.1 Data Pipeline Audit Report
**Date:** 2026-09-18
**Status:** CRITICAL BUGS FOUND

---

## Executive Summary

AI model eka train wenna bari unata hethuwat, Entropy Collapse unata hethuwat 
features hodi nathi nisa nemei — **apima dena features tika kadila/marila thibbe!**

Out of 134 market features:
- 16 are DEAD (constant 5.0 or 0.0 — zero information)
- 5 are CRUSHED (divided by 40,000 — near zero signal)
- 24 are REDUNDANT DUPLICATES (same time info 5 times)
- 1 CRITICAL feature (RSI) completely MISSING due to code bug

Functional features: ~88 out of 134 (only 66%!)

---

## CRITICAL BUG #1: RSI Completely Missing

**File:** feature_engineering.py, Line 44
**Bug:** RSI_14 is calculated but stored in a LOCAL VARIABLE, never saved to the dataframe!

```python
# BUG: This creates a local variable, NOT a column!
rsi_14 = 100 - (100 / (1 + rs))

# FIX: Should be:
df['RSI_14'] = 100 - (100 / (1 + rs))
```

**Impact:** RSI is one of the most important momentum indicators in trading.
The model has been training WITHOUT RSI across ALL 24 versions!

---

## CRITICAL BUG #2: 7 Features Clipped to Constant 5.0

**File:** trading_env.py, Line ~184
**Bug:** 5-minute raw prices (e.g. $65,000) and volumes are NOT normalized.
When `np.clip(features, -5.0, 5.0)` runs, they ALL become flat 5.0.

**Dead Features (always = 5.0):**
1. 5-m_open
2. 5-m_high
3. 5-m_low
4. 5-m_close
5. 5-m_ATR_14
6. 5-m_volume
7. 5-m_taker_buy_base

**Impact:** 7 features that AI thinks are "data" are actually constant noise.

---

## CRITICAL BUG #3: CCI and ADX Double-Normalized to Near-Zero

**Bug:** feature_engineering.py divides CCI by 200, then trading_env.py divides by 200 AGAIN.
Total division = 40,000! A normal CCI swing of +100 becomes 0.0025.

**Affected Features (10 total):**
- CCI_20 (all 5 timeframes) — divided by 40,000
- ADX_14 (all 5 timeframes) — divided by ~2,500

**Impact:** These 10 features have near-zero variance = invisible to the model.

---

## CRITICAL BUG #4: Time2Vec Getting Dead Constants

**File:** custom_networks.py, Line ~190
**Bug:** Time2Vec network expects 15-minute time features (hour_sin, hour_cos).
But because 1-day timeframe was merged LAST, it gets 1-d_hour_sin (always 0.0)
and 1-d_hour_cos (always 1.0).

**Impact:** Time2Vec component of the architecture is completely wasted.
The actual 15-minute time features are sent to GRN instead (wrong place).

---

## NOISE: 24 Redundant Time Features

Each timeframe has 6 time features (hour_sin/cos, dow_sin/cos, month_sin/cos).
At any given moment, ALL timeframes have the SAME day-of-week and month.
Only hour differs between 15m and higher timeframes.

**Keep:** 15-m hour_sin, hour_cos, dow_sin, dow_cos, month_sin, month_cos (6)
**Remove:** All 24 copies from 5-m, 1-h, 4-h, 1-d timeframes

---

## NOISE: Collinear Features (Same Thing Measured 5 Ways)

**Price Slope Group (pick 2, drop 3):**
- momentum_10, momentum_20, MACD_pct, dist_EMA_50, dist_EMA_200

**Volatility Group (pick 2, drop 2):**
- Garman_Klass_vol, volatility_regime, BB_width, ATR distance

These exist across ALL 5 timeframes = massive collinearity.

---

## Feature Count Summary

| Category | Count | Status |
|----------|-------|--------|
| Total columns in parquet | 145 | |
| Dropped by trading_env.py | 11 | OK |
| Market features fed to model | 134 | |
| — Dead/constant features | 16 | REMOVE |
| — Crushed near-zero features | 10 | FIX |
| — Redundant time duplicates | 24 | REMOVE |
| — Collinear duplicates | ~15 | REDUCE |
| — Functional features | ~88 | KEEP |
| Account features | 16 | OK |
| Total observation dims | 150 | |

---

## Missing Features (Should Add)

| Feature | Priority | Why |
|---------|----------|-----|
| RSI_14 (fix bug!) | CRITICAL | Most important oscillator — missing! |
| Funding Rate (real, not fake) | HIGH | Shows crowded longs vs shorts |
| Cumulative Volume Delta (CVD) | HIGH | Buy vs Sell pressure |
| Average Trade Size (vol/trades) | MEDIUM | Institutional vs retail |
| Open Interest changes | MEDIUM | Trend conviction |
| Previous Day High/Low/Open | MEDIUM | Key price reaction levels |

---

## Fix Priority Order

1. [CRITICAL] Fix RSI bug (1 line change)
2. [CRITICAL] Remove or normalize 5-m raw price/volume features
3. [CRITICAL] Remove double-scaling on CCI and ADX
4. [CRITICAL] Fix Time2Vec column ordering
5. [HIGH] Remove 24 redundant time features
6. [HIGH] Reduce collinear feature groups
7. [MEDIUM] Add real Funding Rate if data available
8. [MEDIUM] Add CVD from existing taker_buy_base data

---

*This audit explains WHY the model collapsed to flat:
it was trying to learn from 134 features, but 40+ were dead, crushed, or duplicates.
The actual signal was buried under massive noise.*

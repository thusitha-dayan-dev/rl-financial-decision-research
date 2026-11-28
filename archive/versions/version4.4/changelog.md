# Version 4.4 Changelog — Critical Bug Fixes
**Date:** 2026-09-19

## Summary
9 critical bugs found via deep feature matrix audit. All fixes applied.

---

## Fix 8 (addendum): 🔴 `volume_ratio` — Raw Unscaled Ratio
**Bug:** `volume_ratio = volume / sma_20(volume)` was NOT in `cols_to_scale`.
Raw ratio (mean~1.0) with right-skewed spikes to 10-20×. After clip at 5.0,
information lost at exactly the moment volume spikes are most informative.
**Fix:** Apply `log(volume_ratio)` first (makes it symmetric), THEN z-score.
**Result:** mean=0.38, std=0.65 (was raw mean=1.02, clipped max=5.0)

## Fix 9 (addendum): 🔴 Rolling Window Same For All Timeframes
**Bug:** `rolling_window = 672` for ALL timeframes. 672 on 15-m = 1 week (correct),
but on 1-h = 28 days, 4-h = 112 days, 1-d = **1.84 years!**
**Fix:** Per-TF windows imported from `config.py`: `{5-m: 2016, 15-m: 672, 1-h: 168, 4-h: 84, 1-d: 30}`
(4-h = 2 weeks, 1-d = 1 month — enough samples for stable std estimates)

## Fix 10 (addendum): 🟡 HTF Window Too Short (n too small)
**Bug:** Initial fix used 1-d=7, 4-h=42 bars. n=7 gives ~29% noise in std estimate.
**Fix:** 4-h → 84 (2 weeks), 1-d → 30 (1 month). EMBARGO_GAP → 3000 rows (30d × 96 bars/d)

## Fix 11 (addendum): 🟡 Config Single Source of Truth
**Bug:** `ZSCORE_WINDOWS` was hardcoded in `feature_engineering.py`, while config.py had
orphaned `ROLLING_ZSCORE_WINDOW=672`. Risk of training-serving skew if inference scripts
import from config.
**Fix:** `ZSCORE_WINDOWS` dict moved to `config.py`, imported by `feature_engineering.py`.

## Fix 12 (addendum): 🟡 volume_ratio Log Floor
**Bug:** `np.log(volume_ratio + 1e-10)` — zero-volume candle produces `log(1e-10) ≈ -23`,
contaminating rolling window for its entire duration.
**Fix:** `np.log(np.clip(volume_ratio, 1e-3, None))` — floor at 1e-3, worst case `log(0.001) = -6.9`

## Fix 13 (addendum): 🔴 Stale EMBARGO_GAP Fallback
**Bug:** In `merge_timeframes.py`, if `config.py` failed to import, fallback silently used `700`.
**Fix:** Updated fallback to `3000` and added loud `print("WARNING...")`.

## Fix 14: 🔴 Trend Features Unbounded After Std-Only Scaling
**Bug:** `ema_cross` and `dist_EMA_50` scaled by std only (no mean subtraction — correct for trend direction).
But during low-vol consolidation periods, rolling std shrinks → division creates huge spikes.
**Evidence:** `dist_EMA_50` raw max = **17.55** (Apr 2019 BTC breakout from $4k→$5k in 1 hour),
`ema_cross` max = **7.78**. 1,625 total values beyond ±5 existed in parquet.
These extreme out-of-distribution values hit the model at exactly the most volatile regime transitions.
**Fix:** Added `np.clip(df[c], -FEATURE_CLIP_RANGE, FEATURE_CLIP_RANGE)` immediately after std scaling.
Imports `FEATURE_CLIP_RANGE` from `config.py` (single source of truth).
**Verification:** After fix: `ema_cross` |x|>5 = **0**, `dist_EMA_50` |x|>5 = **0** ✅

## Fix 15: 🟠 Merge Validation Dead Code
**Bug:** `nan_count = base_df.isna().sum().sum()` ran AFTER `dropna()` → always 0 → always "Validation passed".
Any data loss from merge misalignment was invisible.
**Fix:** Capture `rows_before`, report `rows_dropped` and % with >5% WARNING threshold.
Also added inf check (which dropna() doesn't catch).
**Observation:** Merge drops 8,225 rows (2.7%) — within normal range, no alarm triggered.

## Fix 16: 🟡 ADX DM Cross-Contamination
**Bug:** `minus_dm` filter compared against already-zeroed `plus_dm` (violates Wilder's spec).
**Fix:** Save `plus_dm_raw` / `minus_dm_raw` originals; both filters compare against originals.

## Fix 17: 🔴 `cols_to_scale` Z-Score Not Clipped
**Bug:** `cols_to_scale` (13 features: MACD_pct, OFI, BB_width, momentum, etc.) had rolling z-score applied but NO subsequent clip. Same root cause as `ema_cross`: low-vol consolidation → tiny rolling std → regime-breakout spike to hundreds.
**Fix:** Added `np.clip(df[c], -FEATURE_CLIP_RANGE, FEATURE_CLIP_RANGE)` inside the z-score loop. Imports `FEATURE_CLIP_RANGE` from config once before the loop.
**Verification:** `Max absolute value in feature matrix: 5.0000`, zero unclipped columns ✅

## Fix 18: 🟡 Time Features From Open-Time (Systematic Drift)
**Bug:** `hour_sin/cos`, `dow_sin/cos` computed from raw open-time index in `feature_engineering.py`. `merge_timeframes.py` then shifts the index from open→close time (+15min for 15-m). Candles crossing hour/day boundaries had stale time labels (e.g. `23:50` open → `00:05` close still shows hour=23).
**Fix:** After the index shift in `merge_timeframes.py`, vectorized recompute of all 4 time features from the corrected close-time index using `close_idx.hour.values` and numpy trig.
**Side effect:** Merge row drops fell from 8,225 (2.7%) to 929 (0.3%) — better alignment!

## Fix 19: 🟡 Collinear Features Not Dropped at Parquet Level (Bug 6)
**Bug:** `COLLINEAR_FEATURES` drop list only applied at training time in `trading_env.py`. Raw parquets contained all collinear features. Any script consuming parquets directly would get unfiltered data.
**Fix:** Apply drop at source inside `feature_engineering.py` before saving parquet. Prefix-aware logic strips TF prefix to match per-TF column names.
**Result:** 15-m parquet: 31 → 22 features. 1-h parquet: 31 → 19 features. Merged parquet: 0 collinear features found ✅

---

## Fix 1: 🔴 `ema_cross` / `dist_EMA_50` — Z-Score Destroying Trend Signal
**Bug:** Both features were in `cols_to_scale` which applies `(x - rolling_mean) / rolling_std`.
In a sustained bull market, EMA_50 stays above EMA_200, so `ema_cross` hovers at +0.05.
Rolling mean → +0.05, z-score → 0.0. **Trend direction completely erased.**

**Worse:** If bull market just consolidates (ema_cross drops from +0.07 to +0.04, still bullish),
z-score goes **NEGATIVE** — model interprets this as a bear signal and shorts!

**Fix:** Changed to **std-only scaling** — `x / rolling_std` instead of `(x - mean) / std`.
Preserves sign (bull = positive, bear = negative) and level, only normalizes scale.

**Files:** `feature_engineering.py` lines 215-222
**Verification:** ema_cross mean went from 0.000 → **0.061** (positive bias in bull training data ✅)

---

## Fix 2: 🔴 `avg_trade_size_ratio` — All Zeros (Dead Feature)
**Bug:** Feature used `df['trades']` column, but `process_zips.py` line 95 only keeps
`['open', 'high', 'low', 'close', 'volume', 'taker_buy_base']` — `trades` is dropped.
Result: `avg_trade_size_ratio = 1.0` → z-scored → 0.0 across ALL 5 timeframes.

**Fix:** Removed feature generation from `feature_engineering.py`.
Added all `*_avg_trade_size_ratio` to `COLLINEAR_FEATURES` drop list in `config.py`.

**Files:** `feature_engineering.py` (removed lines 157-167), `config.py` COLLINEAR_FEATURES

---

## Fix 3: 🔴 `1-h_volume`, `1-h_taker_buy_base` — Dead (Clipped to 5.0)
**Bug:** `log1p(raw_volume)` where raw volume = 500+ BTC → `log1p(500) = 6.2`.
After `np.clip(-5, 5)` → constant 5.0. std = 0.032 (near dead).

**Fix:** Added to `COLLINEAR_FEATURES` drop list. Volume activity already captured by `volume_ratio`.

---

## Fix 4: 🔴 HTF ATR — Saturated at 5.0
**Bug:** `1-h_ATR_14`, `4-h_ATR_14`, `1-d_ATR_14` were in `price_cols` → transformed as
`log(close / ATR)` = `log(60000 / 400)` = 5.01 → clipped to 5.0 = constant.

**Fix:**
- Removed from `price_cols` in `trading_env.py` (no longer log-transformed)
- Added to `COLLINEAR_FEATURES` drop list (ATR is for SL/TP execution, not a NN feature)

**Files:** `trading_env.py` lines 76-82, `config.py` COLLINEAR_FEATURES

---

## Fix 5: 🔴 `month_sin`/`month_cos` — Memorization Gateway
**Bug:** Training data spans ~7 years → only **4-5 cycles** of month features.
12 unique (month_sin, month_cos) values. Time2Vec allocated 16 embedding dimensions
to month features (1/3 of all time representation).

With N=5 samples per month, the network memorizes year-specific events:
- November 2017 retail euphoria
- November 2018 capitulation to $3.1k
- November 2020 institutional breakout
- November 2021 ATH at $69k

This creates spurious calendar correlations that destroy out-of-sample generalization.

**Fix:**
- Removed `month_sin`/`month_cos` generation from `feature_engineering.py`
- `N_TIME_FEATURES = 4` (was 6), `TIME_FEATURE_COLS` updated
- `hour_sin/cos` (~1800 cycles) and `dow_sin/cos` (~255 cycles) have enough samples

**Files:** `feature_engineering.py` lines 144-146, `config.py` lines 54, 109

---

## Fix 6: 🟡 TOTAL_STEPS 6.4M → 2M (Overfitting Prevention)
**Bug:** 6.4M steps = 31× full data passes × 10 PPO epochs = **313× gradient passes**
over 204k training rows. Financial data is a single non-stationary trajectory,
not an interactive simulator. This causes extreme memorization.

**Fix:** Reverted to 2M steps (smoke test duration). Will increase only if underfitting is detected.

---

## Fix 7: 🟡 Embargo Gap Between Train/Val/Test Splits
**Bug:** No gap between splits. Rolling z-score window (672 bars ≈ 1 week) and LSTM
episodes leak information across split boundaries.

**Fix:** Added 700-row gap (~7 days) between train→val and val→test.
- Val: 43,790 → 43,090 rows (-700)
- Test: 43,790 → 43,090 rows (-700)

**Files:** `merge_timeframes.py` lines 106-113, `config.py` EMBARGO_GAP

---

## Feature Count Progression
| Version | Market | Time | Account | Total Obs | Key Change |
|---------|--------|------|---------|-----------|------------|
| v4.0 | 134 | 6 | 16 | 150 | Baseline |
| v4.1 | 108 | 6 | 16 | 124 | Bug fixes (RSI, CCI, Time2Vec) |
| v4.2 | 128 | 6 | 16 | 144 | +trend features |
| v4.3 | 71 | 6 | 16 | 87 | Clean & lean (-5m, -collinear) |
| **v4.4** | **56** | **4** | **16** | **76** | **Critical fixes (this version)** |

## Final Feature Set (v4.4)
Per timeframe (11 features × 4 TFs = 44):
1. MACD_pct — momentum
2. RSI_14 — oscillator
3. ADX_14 — trend strength
4. BB_width — volatility
5. BB_pct — mean reversion position (clipped, not z-scored)
6. volume_ratio — volume activity
7. momentum_20 — medium-term momentum
8. OFI_sma_10 — order flow imbalance
9. dist_EMA_50 — price vs EMA (std-only scaled, trend preserved)
10. ema_cross — EMA50/200 trend direction (std-only scaled, KEY feature)
11. cvd_14 — cumulative volume delta

Plus:
- HTF log-distance prices: 12 (4 per TF × 3 HTFs)
- Time features: 4 (hour_sin/cos, dow_sin/cos)
- **Total market: 60, Total obs: 76**

## Config Changes
- `RUN_VERSION = "version4.4"`
- `TOTAL_STEPS = 2_000_000`
- `N_TIME_FEATURES = 4`
- `EMBARGO_GAP = 700`
- `TIME_FEATURE_COLS = ['hour_sin', 'hour_cos', 'dow_sin', 'dow_cos']`
- Updated all drop lists

## Next Steps
- Train v4.4 with 2M steps
- Compare zero-friction results with v4.2 (last meaningful comparison)
- Key metrics to watch: ema_cross effect on L/S balance, zero-friction return sign

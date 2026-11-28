# Version 4.2 Changelog — Trend Features Addition
**Date:** 2026-09-19

## New Features Added (from existing data — no new downloads needed)

### 1. Average Trade Size Ratio (`avg_trade_size_ratio`)
- Formula: `(volume / trade_count) / SMA_20(volume / trade_count)`
- Source: Binance `trades` column (already in raw CSV, was unused)
- Purpose: Detects institutional accumulation vs retail noise
- Large ratio = big players active = trend likely continues
- Applied: All 5 timeframes (15m, 5m, 1h, 4h, 1d)

### 2. EMA Golden/Death Cross (`ema_cross`)
- Formula: `(EMA_50 - EMA_200) / EMA_200`
- Purpose: Explicit trend direction signal
- Positive = bull trend (EMA_50 above EMA_200)
- Negative = bear trend (EMA_50 below EMA_200)
- This is the MOST CRITICAL feature for fixing the short bias
- Applied: All 5 timeframes

### 3. Cumulative Volume Delta (`cvd_14`, `cvd_50`)
- Formula: `sum(taker_buy - taker_sell)` over 14 and 50 periods
- Purpose: Persistent buying/selling pressure detection
- Rising CVD = buyers dominating = trend up
- Falling CVD = sellers dominating = trend down
- Applied: All 5 timeframes

## Feature Count Change
- v4.1: 108 market features
- v4.2: 128 market features (+20 from new trend features across 5 timeframes)
- Total obs shape: 144 (128 market + 16 account)

## Why These Features Fix Short Bias
v4.1 had a short bias (14-17% Short vs 0-3% Long in a +93% bull market) because:
- The model lacked explicit trend direction context
- Without knowing "we're in a bull market", it defaulted to mean-reversion (shorting after rises)
- ema_cross directly tells the model: "EMA_50 > EMA_200 = bull trend, don't short!"
- cvd shows accumulated buying pressure
- avg_trade_size shows institutional participation confirming the trend

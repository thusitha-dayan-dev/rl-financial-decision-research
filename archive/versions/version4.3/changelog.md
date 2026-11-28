# Version 4.3 Changelog — Clean & Lean
**Date:** 2026-09-19

## Goal
Reduce feature noise by removing 57 redundant/noisy features (128 → 71) and train 3.2x longer (6.4M steps).

## Changes

### 1. ALL 5-Minute Features Removed (21 features dropped)
**Reason:** 5-m data merged to 15-m base skips 2/3 of bars. The resulting indicators capture single-bar noise, not structural signals.
- Dropped: ALL 5-m_* prefixed features (MACD, RSI, ADX, BB, momentum, OFI, CCI, EMA, CVD, avg_trade_size)

### 2. Collinear Features Removed (36 features dropped — 9 per timeframe × 4 TFs)
Each group: kept BEST signal, dropped redundant alternatives.

| Kept | Dropped (Collinear With) |
|------|--------------------------|
| MACD_pct | MACD_hist_pct (derivative of MACD) |
| momentum_20 | momentum_10 (shorter, noisier version) |
| BB_width | Garman_Klass_vol, volatility_regime (all measure volatility) |
| RSI_14 | CCI_20 (both oscillators, RSI more standard) |
| ema_cross, dist_EMA_50 | VWAP_dist, dist_EMA_200 (trend distance overlap) |
| cvd_14 | cvd_50 (same signal, longer window) |
| — | Amihud_illiquidity_sma_20 (exotic, low signal) |

### 3. Training Duration: 2M → 6.4M Steps
**Reason:** Cleaner, smaller feature set needs longer training to find subtle patterns.

## Feature Count Progression
| Version | Market Features | Obs Shape | Key Change |
|---------|----------------|-----------|------------|
| v4.0 | 134 | 150 | Baseline (many dead features) |
| v4.1 | 108 | 124 | Bug fixes (RSI, CCI/ADX, Time2Vec) |
| v4.2 | 128 | 144 | +20 trend features (ema_cross, CVD, avg_trade) |
| **v4.3** | **71** | **87** | **-57 noise/collinear features** |

## Final Feature Set Per Timeframe (12 clean signals)
1. **MACD_pct** — momentum/trend
2. **RSI_14** — oscillator (overbought/oversold)
3. **ADX_14** — trend strength
4. **BB_width** — volatility
5. **BB_pct** — mean reversion (position in Bollinger bands)
6. **volume_ratio** — volume activity
7. **momentum_20** — medium-term momentum
8. **OFI_sma_10** — order flow imbalance (microstructure)
9. **dist_EMA_50** — price vs EMA distance
10. **avg_trade_size_ratio** — institutional vs retail detection
11. **ema_cross** — EMA_50 vs EMA_200 trend direction (KEY for short bias fix)
12. **cvd_14** — cumulative volume delta (buying/selling pressure)

Plus: HTF price data (1-h/4-h/1-d open/high/low/close/ATR), 6 time features

## Previous Version Results (for reference)

### v4.1 (Bug Fixes Only — 108 features, 2M steps)
- Entropy: STABLE at -1.02 (fixed from v4.0 collapse)
- Best zero-friction: -4.52% @ 1.75M
- Short bias: 14.8% S vs 2.9% L (bad in bull market)

### v4.2 (+ Trend Features — 128 features, 2M steps)  
- Short bias FIXED: 4.7% S vs 6.7% L
- Best zero-friction: -3.60% @ 1.5M (PF: 0.86, WR: 33.4%)
- Best win rate: 37.5% @ 1.75M
- Entropy: stable -0.976

## Next Steps (After v4.3 Training)
- If zero-friction return goes POSITIVE → Edge found! Scale up.
- If still negative → Add Funding Rate + Open Interest data (external download)
- If still negative after that → Revisit SL/TP parameters or architecture

import os
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

import pandas as pd
import numpy as np

PROCESSED_FOLDER = os.path.join("data", "processed")
TIMEFRAMES = ["5-m", "15-m", "1-h", "4-h", "1-d"]

def add_technical_indicators():
    print("Starting Advanced Feature Engineering...")

    for tf in TIMEFRAMES:
        file_path = os.path.join(PROCESSED_FOLDER, f"BTC_USDT_{tf}_master.parquet")
        if not os.path.exists(file_path):
            print(f"Warning: File '{file_path}' not found. Skipping...")
            continue

        print(f"Calculating indicators for [{tf}]...")
        df = pd.read_parquet(file_path)

        # Trend
        df['EMA_50'] = df['close'].ewm(span=50, adjust=False).mean()
        df['EMA_200'] = df['close'].ewm(span=200, adjust=False).mean()
        ema_12 = df['close'].ewm(span=12, adjust=False).mean()
        ema_26 = df['close'].ewm(span=26, adjust=False).mean()

        # MACD
        macd = ema_12 - ema_26
        macd_signal = macd.ewm(span=9, adjust=False).mean()
        df['MACD_pct'] = macd / (ema_26 + 1e-10)
        df['MACD_hist_pct'] = (macd - macd_signal) / (ema_26 + 1e-10)

        # RSI
        delta = df['close'].diff()
        gain = delta.where(delta > 0, 0).ewm(alpha=1/14, adjust=False).mean()
        loss = (-delta.where(delta < 0, 0)).ewm(alpha=1/14, adjust=False).mean()
        rs = gain / (loss + 1e-10)
        df['RSI_14'] = 100 - (100 / (1 + rs))

        # Stochastic RSI removed to reduce collinearity with RSI_14

        # ATR
        high_low = df['high'] - df['low']
        high_close = (df['high'] - df['close'].shift(1)).abs()
        low_close = (df['low'] - df['close'].shift(1)).abs()
        tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
        df['ATR_14'] = tr.rolling(window=14).mean()

        # ADX (trend strength)
        # v4.4 FIX: Save originals before filtering — minus_dm filter must compare
        # against original plus_dm, not the already-zeroed one (Wilder's spec).
        plus_dm_raw = df['high'].diff()
        minus_dm_raw = -df['low'].diff()
        plus_dm = plus_dm_raw.where((plus_dm_raw > minus_dm_raw) & (plus_dm_raw > 0), 0)
        minus_dm = minus_dm_raw.where((minus_dm_raw > plus_dm_raw) & (minus_dm_raw > 0), 0)

        atr_14 = df['ATR_14']
        plus_di = 100 * plus_dm.rolling(14).mean() / (atr_14 + 1e-10)
        minus_di = 100 * minus_dm.rolling(14).mean() / (atr_14 + 1e-10)
        dx = 100 * abs(plus_di - minus_di) / (plus_di + minus_di + 1e-10)
        df['ADX_14'] = dx.rolling(14).mean()

        # Bollinger Bands
        bb_middle = df['close'].rolling(window=20).mean()
        bb_std = df['close'].rolling(window=20).std()
        bb_upper = bb_middle + (bb_std * 2)
        bb_lower = bb_middle - (bb_std * 2)
        df['BB_width'] = (bb_upper - bb_lower) / (bb_middle + 1e-10)
        df['BB_pct'] = (df['close'] - bb_lower) / (bb_upper - bb_lower + 1e-10)

        # Volume
        # v1.4: OBV rolling fix — cumsum grows infinitely over years of data,
        # destroying predictive signal. Replace with 200-period rolling window
        # normalized by rolling volume (same fix applied to VWAP in v1.3).
        # v1.10: Removed OBV completely due to outlier/collinearity issues.
        # Keeping only volume_ratio and bounded VWAP distances.
        volume_sma_20 = df['volume'].rolling(window=20).mean()
        df['volume_ratio'] = df['volume'] / (volume_sma_20 + 1e-10)

        # VWAP (Rolling 96 periods)
        typical_price = (df['high'] + df['low'] + df['close']) / 3
        rolling_vp = (typical_price * df['volume']).rolling(window=96).sum()
        rolling_vol = df['volume'].rolling(window=96).sum()
        vwap = rolling_vp / (rolling_vol + 1e-10)
        df['VWAP_dist'] = (df['close'] - vwap) / (vwap + 1e-10)

        # Momentum
        df['momentum_10'] = df['close'].pct_change(10)
        df['momentum_20'] = df['close'].pct_change(20)

        # Volatility regime & Advanced Estimators
        # Standard Volatility removed to prevent overload
        df['volatility_regime'] = df['ATR_14'] / df['close'].rolling(100).mean()

        # Garman-Klass Volatility
        log_hl = np.log(df['high'] / df['low']) ** 2
        log_co = np.log(df['close'] / df['open']) ** 2
        rs = 0.5 * log_hl - (2 * np.log(2) - 1) * log_co
        gk_mean = rs.rolling(20).mean().clip(lower=0.0)
        df['Garman_Klass_vol'] = np.sqrt(gk_mean)

        # Parkinson Volatility removed (subsumed by Garman-Klass)

        # Microstructure Features
        # Order Flow Imbalance (OFI) Approximation: (Taker Buy - Taker Sell) / Total Volume
        taker_sell_base = df['volume'] - df['taker_buy_base']
        ofi = (df['taker_buy_base'] - taker_sell_base) / (df['volume'] + 1e-10)
        df['OFI_sma_10'] = ofi.rolling(10).mean()

        # Amihud Illiquidity: absolute return / dollar volume
        dollar_volume = df['close'] * df['volume']
        amihud_illiquidity = np.log1p(df['close'].pct_change().abs() * 1e6 / (dollar_volume + 1e-10))
        df['Amihud_illiquidity_sma_20'] = amihud_illiquidity.rolling(20).mean()

        # Aroon removed due to jagged non-differentiable transitions

        # Williams %R removed due to collinearity with fast stochastic

        # CCI (Commodity Channel Index)
        # Bug #4 fix: CCI formula uses Mean Absolute Deviation (MAD), not std().
        # Using std() (L2 norm) instead of MAD (L1 norm) changes the indicator's scale,
        # breaks standard ±100 thresholds, and produces a degraded feature signal.
        tp = (df['high'] + df['low'] + df['close']) / 3
        tp_sma = tp.rolling(20).mean()
        tp_mad = tp.rolling(20).apply(lambda x: np.mean(np.abs(x - np.mean(x))), raw=True)
        df['CCI_20'] = (tp - tp_sma) / (0.015 * tp_mad + 1e-10)

        # CRITICAL-4 FIX: Replace monotonic Unix-epoch time features with bounded cyclical encodings.
        # Old fractional_days/weeks grew to ~19,000+ (unbounded), causing Time2Vec's linear component
        # to wildly extrapolate on unseen future data, breaking generalization entirely.
        # Cyclical sin/cos features are bounded [-1, 1] by definition and repeat correctly.
        if not np.issubdtype(df.index.dtype, np.datetime64):
            dt_index = pd.to_datetime(df.index)
        else:
            dt_index = pd.DatetimeIndex(df.index)
        # Drop old monotonic features if they exist
        df.drop(columns=['fractional_days', 'fractional_weeks'], inplace=True, errors='ignore')
        # Hour of day cycle (0-23)
        df['hour_sin'] = np.sin(2 * np.pi * dt_index.hour / 24.0).astype(np.float32)
        df['hour_cos'] = np.cos(2 * np.pi * dt_index.hour / 24.0).astype(np.float32)
        # Day of week cycle (0=Monday, 6=Sunday)
        df['dow_sin']  = np.sin(2 * np.pi * dt_index.dayofweek / 7.0).astype(np.float32)
        df['dow_cos']  = np.cos(2 * np.pi * dt_index.dayofweek / 7.0).astype(np.float32)
        # v4.4: month_sin/cos REMOVED — only 4-5 cycles in training data (~7 years).
        # With N=5 samples per month, Time2Vec uses these as memorization keys for
        # year-specific events (Nov 2017 euphoria, Nov 2021 ATH), not genuine seasonality.

        # EMA distance
        df['dist_EMA_50'] = (df['close'] - df['EMA_50']) / df['EMA_50']
        df['dist_EMA_200'] = (df['close'] - df['EMA_200']) / df['EMA_200']

        # -------------------------------------------------------------------
        # v4.2 NEW FEATURES — Trend Context (fix short bias in bull markets)
        # -------------------------------------------------------------------

        # v4.4: avg_trade_size_ratio REMOVED — 'trades' column is dropped by
        # process_zips.py (only keeps open/high/low/close/volume/taker_buy_base).
        # The feature was always all-zeros across all timeframes.

        # 2. EMA Golden/Death Cross Signal
        #    Positive = EMA_50 above EMA_200 (bull trend)
        #    Negative = EMA_50 below EMA_200 (bear trend)
        #    This gives the model explicit trend direction context.
        df['ema_cross'] = (df['EMA_50'] - df['EMA_200']) / (df['EMA_200'] + 1e-10)

        # 3. Cumulative Volume Delta (CVD) — rolling
        #    Buy pressure - Sell pressure, accumulated over window.
        #    Rising CVD = persistent buying (trend up).
        #    Falling CVD = persistent selling (trend down).
        taker_sell = df['volume'] - df['taker_buy_base']
        volume_delta = df['taker_buy_base'] - taker_sell
        df['cvd_14'] = volume_delta.rolling(14).sum()
        df['cvd_50'] = volume_delta.rolling(50).sum()

        # ---------------------------------------------------------------------
        # [SCALING OVERHAUL]: Rolling Z-Score Standardization
        # Apply standard scaling to unbounded quantitative features
        # so they have mean 0 and unit variance for the LayerNorm.
        # ---------------------------------------------------------------------
        # v4.4b FIX: Per-timeframe rolling window — every TF gets statistically stable lookback.
        # Import from config.py (single source of truth) to prevent training-serving skew.
        try:
            from config import ZSCORE_WINDOWS
        except ImportError:
            ZSCORE_WINDOWS = {"5-m": 2016, "15-m": 672, "1-h": 168, "4-h": 84, "1-d": 30}
        rolling_window = ZSCORE_WINDOWS.get(tf, 672)
        min_per = max(rolling_window // 7, 4)  # reasonable warm-up

        # MEDIUM-1 FIX: RSI_14, ADX_14, CCI_20 were missing from the scaling list.
        # Apply manual scaling first for bounded oscillators (they have known ranges).
        if 'RSI_14' in df.columns:
            df['RSI_14'] = (df['RSI_14'] - 50.0) / 50.0        # Maps [0,100] → [-1, 1]
        if 'ADX_14' in df.columns:
            df['ADX_14'] = (df['ADX_14'] - 25.0) / 25.0        # Centered on neutral trend strength
        if 'CCI_20' in df.columns:
            df['CCI_20'] = np.clip(df['CCI_20'] / 200.0, -1.0, 1.0)  # Typical range → [-1, 1]

        # v4.4b FIX: volume_ratio — log transform BEFORE z-score.
        # Floor at 1e-3 (not 1e-10) to prevent log(-23) outlier on zero-volume candles
        # contaminating the rolling window for its entire duration.
        if 'volume_ratio' in df.columns:
            df['volume_ratio'] = np.log(np.clip(df['volume_ratio'], 1e-3, None))

        # Import clip range once — used for both cols_to_scale and trend_cols
        try:
            from config import FEATURE_CLIP_RANGE
        except ImportError:
            FEATURE_CLIP_RANGE = 5.0

        cols_to_scale = [
            'VWAP_dist', 'momentum_10', 'momentum_20',
            'volatility_regime', 'Garman_Klass_vol',
            'OFI_sma_10', 'Amihud_illiquidity_sma_20', 'BB_width',
            'MACD_pct', 'MACD_hist_pct',
            'cvd_14', 'cvd_50',
            'volume_ratio',  # v4.4b: now log-transformed, add to z-score list
        ]
        for c in cols_to_scale:
            if c in df.columns:
                rmean = df[c].rolling(window=rolling_window, min_periods=min_per).mean()
                rstd = df[c].rolling(window=rolling_window, min_periods=min_per).std()
                df[c] = (df[c] - rmean) / (rstd + 1e-8)
                # v4.4 FIX: Clip immediately after z-score — same root cause as ema_cross:
                # low-vol consolidation → tiny rolling std → huge z-score on regime breakout.
                df[c] = np.clip(df[c], -FEATURE_CLIP_RANGE, FEATURE_CLIP_RANGE)

        # v4.4 FIX: Trend features — scale by STD ONLY (preserve sign & level).
        # Rolling z-score (subtracting mean) destroys persistent trend direction:
        # In a sustained bull market, ema_cross hovers at +0.05, rolling mean → +0.05,
        # z-score → 0. Worse: if bull moderates to +0.04, z-score goes NEGATIVE,
        # making the model think it's a bear market!
        trend_cols_std_only = ['ema_cross', 'dist_EMA_50']
        for c in trend_cols_std_only:
            if c in df.columns:
                rstd = df[c].rolling(window=rolling_window, min_periods=min_per).std()
                df[c] = df[c] / (rstd + 1e-8)
                # CRITICAL: clip immediately — low-vol consolidation → tiny std → huge spike
                # Confirmed: dist_EMA_50 reached 17.55 during Apr 2019 BTC breakout
                df[c] = np.clip(df[c], -FEATURE_CLIP_RANGE, FEATURE_CLIP_RANGE)

        # BB_pct: bounded by construction, clip to [-3, 3] instead of z-scoring
        if 'BB_pct' in df.columns:
            df['BB_pct'] = np.clip(df['BB_pct'], -3.0, 3.0)

        # NOTE on raw price columns (open/high/low/close/ATR_14/volume):
        # These are intentionally KEPT in the parquet output here.
        # trading_env.py extracts them as self.raw_close/raw_high/raw_low/raw_open/raw_atr
        # numpy arrays for realistic trade execution (spread calculation, stop-loss checks,
        # slippage simulation). AFTER extraction, trading_env.py drops them from self.df
        # so they never enter the feature matrix fed to the neural network.
        # Dropping them here would cause a KeyError: 'close' crash in trading_env.py.
        ABSOLUTE_COLS_TO_DROP = [
            'EMA_50', 'EMA_200',          # Redundant (dist_EMA_50/200 replace them)
            'taker_buy_quote',             # Redundant with taker_buy_base
        ]
        df.drop(columns=ABSOLUTE_COLS_TO_DROP, inplace=True, errors='ignore')

        # v4.4 FIX: Also drop collinear features at source (parquet level),
        # not just at training time in trading_env.py. Ensures clean parquets.
        try:
            from config import COLLINEAR_FEATURES
            tf_prefix = f"{tf}_"
            cols_to_drop_here = []
            for feat in COLLINEAR_FEATURES:
                if feat.startswith(tf_prefix):
                    # e.g. '1-h_MACD_hist_pct' → strip '1-h_' → 'MACD_hist_pct'
                    bare = feat[len(tf_prefix):]
                    if bare in df.columns:
                        cols_to_drop_here.append(bare)
                elif not any(feat.startswith(f"{other}_") for other in ["5-m","15-m","1-h","4-h","1-d"]):
                    # unprefixed feature (e.g. 'MACD_hist_pct') — belongs to 15-m TF
                    if tf == '15-m' and feat in df.columns:
                        cols_to_drop_here.append(feat)
            df.drop(columns=cols_to_drop_here, inplace=True, errors='ignore')
        except ImportError:
            pass

        # Drop NaN
        df.dropna(inplace=True)

        # FIX: Move time features to the end so custom_networks.py slicing works correctly.
        # v4.4: Only 4 time features now (month_sin/cos removed — memorization risk)
        time_cols = ['hour_sin', 'hour_cos', 'dow_sin', 'dow_cos']
        time_cols = [c for c in time_cols if c in df.columns]  # safe filter
        other_cols = [c for c in df.columns if c not in time_cols]
        df = df[other_cols + time_cols]

        output_path = os.path.join(PROCESSED_FOLDER, f"BTC_USDT_{tf}_features.parquet")
        df.to_parquet(output_path, compression='snappy')
        print(f"Saved {tf} with {len(df.columns)} features: {len(df)} rows -> {output_path}")

    print("Step 2 Complete: Feature Engineering Finished!")


if __name__ == "__main__":
    add_technical_indicators()
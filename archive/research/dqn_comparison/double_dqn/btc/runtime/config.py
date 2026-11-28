"""
Global Configuration File for BTC RL Trader
Change parameters here instead of hardcoding them in multiple files.
"""

# ==========================================
# 1. RUN & EXPERIMENT CONFIG
# ==========================================
RUN_VERSION = "version4.11"
PROCESSED_DATA_DIR = "data/processed/version4.11"
DATA_INSTRUMENT = "binance-usdm-btcusdt-perpetual"
FUNDING_MODE = "historical"   # Actual scheduled cashflows; never a future-rate input
TOTAL_STEPS = 2_000_000      # Retain the baseline training budget
MODE = "ppo"                 # Discrete actions require PPO; TQC is unsupported
NUM_ENVS = 8                 # RTX 5070: 8 parallel envs
RANDOM_SEED = 42
RESUME_FROM_CHECKPOINT = False

# ==========================================
# 2. ENVIRONMENT & TRADING RULES
# ==========================================
MAX_POSITIONS = 1            # Thin MDP starts with 1 position
LEVERAGE = 3.0
MIN_HOLDING_STEPS = 48       # Trailing freeze; protective SL/TP exits remain active
REENTRY_COOLDOWN_STEPS = 48  # Wait time after closing a trade before opening another
ACCOUNT_TRADE_WINDOW = 192  # Recent entries over two days of 15-minute candles

# Fixed Risk Management (Discrete Actions)
FIXED_SL_MULT = 1.5          # Stop Loss (x ATR)
FIXED_TP_MULT = 3.0          # Take Profit (x ATR)
FIXED_SIZE_PCT = 0.08        # 8% of equity per trade

# ==========================================
# 3. MARKET FRICTION & COSTS
# ==========================================
TRANSACTION_FEE = 0.0005     # User-reported Futures taker fee: 0.05%
MAKER_FEE = 0.0002           # User-reported Futures maker fee: 0.02%
SPREAD_PCT = 0.0002          # 0.02% spread
PARTIAL_FILL_PROB = 0.0      # Set to >0 later for realism
ENTRY_COST_PENALTY = 0.0     # Extra shaping penalty for entering (0.0 for pure equity)

# ==========================================
# 4. PPO HYPERPARAMETERS
# ==========================================
LEARNING_RATE = 3e-5
N_STEPS = 2048               # per env (total = N_STEPS × NUM_ENVS = 16,384 per rollout)
BATCH_SIZE =2048  #1024             # RTX 5070: bigger batches for GPU
N_EPOCHS = 10
GAMMA = 0.999
GAE_LAMBDA = 0.95
CLIP_RANGE = 0.15
ENT_COEF = 0.03              # v4.1: moderate entropy to prevent collapse
VF_COEF = 0.5
MAX_GRAD_NORM = 0.5
TARGET_KL = 0.05             # Early stopping threshold

# ==========================================
# 5. DATA PIPELINE & FEATURES
# ==========================================
N_TIME_FEATURES = 4           # v4.4: hour_sin/cos + dow_sin/cos only (month removed)
FEATURE_CLIP_RANGE = 5.0      # Final feature clipping [-5, 5]
# v4.4b: Per-TF rolling z-score windows (~1 week for 15-m/1-h/5-m,
# but 2 weeks for 4-h and 1 month for 1-d for statistical stability).
# n=7 gives ~29% noise in std estimate, n=30 gives ~13%, n=42 gives ~11%.
ZSCORE_WINDOWS = {"5-m": 2016, "15-m": 672, "1-h": 168, "4-h": 84, "1-d": 30}
# Embargo: must cover longest HTF window on 15-m grid = 30 days × 96 bars/day = 2880
EMBARGO_GAP = 3000            # v4.4b: covers 1-d 30-day window (was 700)

# ---------------------------------------------------------------------------
# v4.3 "CLEAN & LEAN" + v4.4 fixes: DROP noisy & redundant features
# ---------------------------------------------------------------------------

# ALL 5-minute features — DROP completely.
DEAD_5M_FEATURES = [
    '5-m_open', '5-m_high', '5-m_low', '5-m_close',
    '5-m_ATR_14', '5-m_volume', '5-m_taker_buy_base',
    '5-m_MACD_pct', '5-m_MACD_hist_pct', '5-m_RSI_14', '5-m_ADX_14',
    '5-m_BB_width', '5-m_BB_pct', '5-m_volume_ratio', '5-m_VWAP_dist',
    '5-m_momentum_10', '5-m_momentum_20', '5-m_volatility_regime',
    '5-m_Garman_Klass_vol', '5-m_OFI_sma_10', '5-m_Amihud_illiquidity_sma_20',
    '5-m_CCI_20', '5-m_dist_EMA_50', '5-m_dist_EMA_200',
    '5-m_ema_cross', '5-m_cvd_14', '5-m_cvd_50',
]

# Redundant time features + month memorization risk
REDUNDANT_TIME_FEATURES = [
    '5-m_hour_sin', '5-m_hour_cos', '5-m_dow_sin', '5-m_dow_cos', '5-m_month_sin', '5-m_month_cos',
    '1-h_hour_sin', '1-h_hour_cos', '1-h_dow_sin', '1-h_dow_cos', '1-h_month_sin', '1-h_month_cos',
    '4-h_hour_sin', '4-h_hour_cos', '4-h_dow_sin', '4-h_dow_cos', '4-h_month_sin', '4-h_month_cos',
    '1-d_hour_sin', '1-d_hour_cos', '1-d_dow_sin', '1-d_dow_cos', '1-d_month_sin', '1-d_month_cos',
    # v4.4: drop month from base 15-m too (memorization risk — only 4-5 cycles)
    'month_sin', 'month_cos',
]

# Collinear + dead features to DROP
COLLINEAR_FEATURES = [
    # 15-m collinear
    'MACD_hist_pct', 'momentum_10', 'Garman_Klass_vol', 'volatility_regime',
    'CCI_20', 'VWAP_dist', 'dist_EMA_200', 'cvd_50', 'Amihud_illiquidity_sma_20',
    # 1-h collinear
    '1-h_MACD_hist_pct', '1-h_momentum_10', '1-h_Garman_Klass_vol', '1-h_volatility_regime',
    '1-h_CCI_20', '1-h_VWAP_dist', '1-h_dist_EMA_200', '1-h_cvd_50', '1-h_Amihud_illiquidity_sma_20',
    # 4-h collinear
    '4-h_MACD_hist_pct', '4-h_momentum_10', '4-h_Garman_Klass_vol', '4-h_volatility_regime',
    '4-h_CCI_20', '4-h_VWAP_dist', '4-h_dist_EMA_200', '4-h_cvd_50', '4-h_Amihud_illiquidity_sma_20',
    # 1-d collinear
    '1-d_MACD_hist_pct', '1-d_momentum_10', '1-d_Garman_Klass_vol', '1-d_volatility_regime',
    '1-d_CCI_20', '1-d_VWAP_dist', '1-d_dist_EMA_200', '1-d_cvd_50', '1-d_Amihud_illiquidity_sma_20',
    # v4.4: dead features (all zeros — trades column not in pipeline)
    'avg_trade_size_ratio', '5-m_avg_trade_size_ratio',
    '1-h_avg_trade_size_ratio', '4-h_avg_trade_size_ratio', '1-d_avg_trade_size_ratio',
    # v4.4: HTF volumes — dead/clipped after log1p + clip to 5.0
    '1-h_volume', '1-h_taker_buy_base',
    # v4.4: HTF ATR — log(close/ATR) saturates at 5.0 (CONFIRMED defect)
    '1-h_ATR_14', '4-h_ATR_14', '1-d_ATR_14',
]

# 15-m time feature column names (must be LAST in feature matrix for Time2Vec)
TIME_FEATURE_COLS = ['hour_sin', 'hour_cos', 'dow_sin', 'dow_cos']

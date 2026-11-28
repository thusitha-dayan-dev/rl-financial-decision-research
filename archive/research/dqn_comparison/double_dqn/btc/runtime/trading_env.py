import os
from collections import deque
import gymnasium as gym
from gymnasium import spaces
import numpy as np
import pandas as pd


def configured_env_kwargs():
    """Shared execution rules for training and both evaluation entry points."""
    import config
    return dict(leverage=config.LEVERAGE, max_positions=config.MAX_POSITIONS,
                min_holding_steps=config.MIN_HOLDING_STEPS,
                reentry_cooldown_steps=config.REENTRY_COOLDOWN_STEPS,
                entry_cost_penalty=config.ENTRY_COST_PENALTY,
                account_trade_window=config.ACCOUNT_TRADE_WINDOW,
                funding_mode=config.FUNDING_MODE,
                transaction_fee=config.TRANSACTION_FEE, maker_fee=config.MAKER_FEE,
                spread_pct=config.SPREAD_PCT)


class CryptoTradingEnv(gym.Env):
    """
    Candle-based crypto trading simulator with execution costs and margin.
    Actions execute at the observed close; the next candle is processed once.
    Reward is log equity change (plus optional entry shaping, disabled in config).
    """
    metadata = {"render_modes": ["human"]}

    def __init__(self, data_path, initial_balance=10000.0, leverage=3.0,
                 transaction_fee=0.0004, maker_fee=0.0001, funding_rate=0.0,
                 spread_pct=0.0002, slippage_model='atr', slippage_bps=0.0005,
                 max_positions=1, liquidation_margin_ratio=0.05,
                 random_start=True, max_episode_steps=2000,
                 use_regime_reward=True, partial_fill_prob=0.05,
                 enable_gap_risk=True, funding_oscillation=True,
                 start_step=None, fixed_episode_length=None, verbose=False,
                 min_holding_steps=48, reentry_cooldown_steps=8,
                 entry_cost_penalty=1.0, account_trade_window=192,
                 funding_mode='synthetic'):
        super(CryptoTradingEnv, self).__init__()

        # Load data
        if not os.path.exists(data_path):
            raise FileNotFoundError(f"Master dataset not found at: {data_path}")

        self.data_path = os.path.abspath(data_path)
        self.df = pd.read_parquet(data_path)
        required = ['open', 'high', 'low', 'close', 'ATR_14']
        if not all(c in self.df for c in required):
            raise ValueError(f"Dataset must contain execution columns: {required}")
        if (not isinstance(self.df.index, pd.DatetimeIndex) or self.df.index.hasnans
                or not self.df.index.is_monotonic_increasing or not self.df.index.is_unique
                or len(self.df) < 2):
            raise ValueError("Dataset needs at least two unique, ordered candle timestamps")
        if not np.isfinite(self.df.to_numpy(dtype=float)).all():
            raise ValueError("Dataset has missing/nonfinite features; rebuild the bounded timeframe merge")
        if (self.df[required[:4]] <= 0).any().any() or (self.df['ATR_14'] < 0).any():
            raise ValueError("Execution prices must be positive and ATR nonnegative")
        if funding_mode not in ('synthetic', 'historical'):
            raise ValueError('Unsupported funding mode')
        self.funding_mode = funding_mode
        funding_cols = ['funding_event', 'funding_rate_event', 'funding_mark_price']
        if funding_mode == 'historical':
            if not all(c in self.df for c in funding_cols):
                raise ValueError('Historical funding requires verified settlement columns')
            if funding_rate != 0:
                raise ValueError('Synthetic funding rate cannot be combined with historical funding')
            events = self.df['funding_event']
            if not events.isin([0, 1]).all():
                raise ValueError('Invalid funding event flag')
            active = events == 1
            if ((self.df.loc[active, 'funding_mark_price'] <= 0).any()
                    or (self.df.loc[~active, funding_cols[1:]] != 0).any().any()):
                raise ValueError('Invalid historical funding mark or non-event settlement values')
            self.raw_funding_event = active.to_numpy()
            self.raw_funding_rate = self.df['funding_rate_event'].to_numpy(dtype=np.float64)
            self.raw_funding_mark = self.df['funding_mark_price'].to_numpy(dtype=np.float64)
        # Settlement rates/marks are future outcomes, not policy observations.
        self.df = self.df.drop(columns=funding_cols, errors='ignore')
        # Missing/irregular intervals are episode boundaries, never one 15-minute step.
        breaks = np.flatnonzero(np.asarray(self.df.index[1:] - self.df.index[:-1])
                                != np.timedelta64(15, 'm')) + 1
        self.session_starts = np.r_[0, breaks]
        self.session_ends = np.r_[breaks - 1, len(self.df) - 1]
        self.valid_start_steps = np.flatnonzero(np.asarray(self.df.index[1:] - self.df.index[:-1])
                                               == np.timedelta64(15, 'm'))
        if not len(self.valid_start_steps):
            raise ValueError("Dataset has no contiguous 15-minute transition")

        # Raw price data for realistic execution
        # CRITICAL-3 compatibility fix: feature_engineering.py now drops raw OHLCV columns
        # to prevent them from blowing out LayerNorm. We extract the raw numpy arrays FIRST
        # before any feature processing, then those columns are excluded from the feature matrix.
        if 'close' in self.df.columns:
            self.raw_close = self.df['close'].values.astype(np.float32)
        else:
            raise FileNotFoundError(
                f"'close' column not found in {data_path}.\n"
                "This usually means you are loading an OLD feature parquet that already had "
                "raw prices dropped. Please re-run the full data pipeline:\n"
                "  python process_zips.py\n"
                "  python feature_engineering.py\n"
                "  python merge_timeframes.py"
            )

        self.raw_high  = self.df['high'].values.astype(np.float32)  if 'high'   in self.df.columns else self.raw_close.copy()
        self.raw_low   = self.df['low'].values.astype(np.float32)   if 'low'    in self.df.columns else self.raw_close.copy()
        self.raw_open  = self.df['open'].values.astype(np.float32)  if 'open'   in self.df.columns else np.roll(self.raw_close, 1)
        self.raw_atr   = self.df['ATR_14'].values.astype(np.float32) if 'ATR_14' in self.df.columns else np.full_like(self.raw_close, self.raw_close.mean() * 0.01)

        # NOW drop the raw price/volume columns from the DataFrame so they are NOT
        # included in the feature matrix fed to the network (prevents LayerNorm destruction).
        # These are preserved in self.raw_* numpy arrays above for execution simulation.
        _raw_cols_to_exclude = ['open', 'high', 'low', 'close', 'ATR_14',
                                 'volume', 'taker_buy_base', 'taker_buy_quote']
        self.df = self.df.drop(columns=_raw_cols_to_exclude, errors='ignore')

        # Regime detection availability
        self.has_regime = 'trend_strength' in self.df.columns or 'ADX_14' in self.df.columns

        # Feature preprocessing (same logic, cleaner)
        # Note: base TF raw price cols (open/high/low/close/ATR_14) already dropped above.
        # Only HTF price cols remain in self.df at this point (from merge_timeframes output).
        # v4.4 FIX: Removed *_ATR_14 from price_cols.
        # log(close / ATR) = log(60000 / 400) = 5.01 → clips to 5.0 = dead constant.
        # ATR is used for SL/TP execution (self.raw_atr), not as a network feature.
        price_cols = [c for c in [
                                   '1-h_open', '1-h_high', '1-h_low', '1-h_close',
                                   '4-h_open', '4-h_high', '4-h_low', '4-h_close',
                                   '1-d_open', '1-d_high', '1-d_low', '1-d_close'] if c in self.df.columns]
        
        # Drop redundant unscaled raw volume variables and legacy features
        cols_to_drop = [
            'volume', 'taker_buy_base', 'OBV', 'volume_sma_20', 
            '4-h_volume', '4-h_taker_buy_base', '4-h_OBV', '4-h_volume_sma_20',
            '1-d_volume', '1-d_taker_buy_base', '1-d_OBV', '1-d_volume_sma_20',
            'MACD_signal', '4-h_MACD_signal', '1-d_MACD_signal',
            'MACD', '4-h_MACD', '1-d_MACD',
            'hour', 'day_of_week', '4-h_hour', '4-h_day_of_week', '1-d_hour', '1-d_day_of_week',
            # Remove any stale monotonic time features if old data is loaded
            'fractional_days', 'fractional_weeks',
        ]
        # v4.1 FIX: Drop dead 5-m features (clipped to constant 5.0) and redundant time duplicates
        # v4.3: Also drop ALL remaining 5-m indicator features + collinear features
        try:
            from config import DEAD_5M_FEATURES, REDUNDANT_TIME_FEATURES, COLLINEAR_FEATURES
            cols_to_drop.extend(DEAD_5M_FEATURES)
            cols_to_drop.extend(REDUNDANT_TIME_FEATURES)
            cols_to_drop.extend(COLLINEAR_FEATURES)
        except ImportError:
            pass
        self.df = self.df.drop(columns=cols_to_drop, errors='ignore')

        # Price features: log returns for base TF, log distance for HTF
        for col in price_cols:
            if col.startswith('1-h_') or col.startswith('4-h_') or col.startswith('1-d_'):
                # HIGH-2 FIX: 1-h_ columns were missing from this block and fell into the
                # shift(1) log-return branch below. Since 1h data is forward-filled across 4
                # 15-minute steps, shift(1) produces 0.0 for 3 of every 4 rows, destroying
                # 75% of the 1-hour momentum signal. All HTF columns must use log-distance.
                # Convert HTF absolute value to log relative distance from current base close
                self.df[col] = np.log(self.raw_close / (self.df[col] + 1e-8))
            else:
                # Use structurally symmetric log returns instead of asymmetric pct_change
                self.df[col] = np.log(self.df[col] / self.df[col].shift(1)).fillna(0.0)

        # Final clean
        self.df = self.df.replace([np.inf, -np.inf], np.nan).ffill().fillna(0.0)

        # Scale oscillators and clip unbounded features before market-only
        # VecNormalize. Bounded account features bypass that running scaler.
        # v4.1 FIX: RSI_14, ADX_14, CCI_20 are ALREADY scaled to [-1, 1]
        # in feature_engineering.py. Do NOT divide again here!
        # (Previous code divided CCI by 200 twice = /40,000 total, crushing signal to ±0.0025)
        for col in self.df.columns:
            if 'CCI_20' in col:
                self.df[col] = np.clip(self.df[col], -1.0, 1.0)  # Safety clip only, no division
            elif 'buy_sell_ratio' in col:
                self.df[col] = np.clip(self.df[col], 0.0, 5.0)
            # volume_ratio is a signed log-ratio z-score from the pipeline.
            # Preserve it here; the configured final symmetric clip applies below.

        # FIX BUG-A: Apply log1p to 1-h raw volume columns (std was 1453 and 732).
        # These are not in price_cols (no price-relative meaning) and not in oscillator rules.
        # log1p scales them to std~0.79, compatible with other features, while preserving signal.
        for col in ['1-h_volume', '1-h_taker_buy_base']:
            if col in self.df.columns:
                self.df[col] = np.log1p(self.df[col])

        # FIX BUG-D consequence: After correcting fractional_days to true seconds since epoch,
        # fractional_days/weeks now have std~132/19 (range 17000-20200 days).
        # Normalize all *_fractional_days and *_fractional_weeks columns to z-score.
        # This preserves temporal ordering (strictly monotonic) while making the scale
        # compatible with other features (std ~1.0). Use global z-score since these are
        # monotonic time features — a rolling z-score would distort the ordering signal.
        for col in self.df.columns:
            if 'fractional_days' in col or 'fractional_weeks' in col:
                col_mean = self.df[col].mean()
                col_std = self.df[col].std()
                if col_std > 1e-8:
                    self.df[col] = (self.df[col] - col_mean) / col_std

        # Trading parameters
        self.initial_balance = initial_balance
        self.leverage = leverage
        self.transaction_fee = transaction_fee
        self.maker_fee = maker_fee
        self.funding_rate = funding_rate
        self.spread_pct = spread_pct
        self.slippage_model = slippage_model
        self.slippage_bps = slippage_bps  # FIX BUG-B: parameterized slippage (default 5 bips of notional)
        self.max_positions = max_positions
        self.liquidation_margin_ratio = liquidation_margin_ratio
        self.random_start = random_start
        self.max_episode_steps = max_episode_steps
        self.use_regime_reward = use_regime_reward
        self.partial_fill_prob = partial_fill_prob
        self.enable_gap_risk = enable_gap_risk
        self.funding_oscillation = funding_oscillation if funding_mode == 'synthetic' else False
        self.start_step = start_step
        self.fixed_episode_length = fixed_episode_length  # FIX BUG-F: deterministic eval
        self.verbose = verbose
        # Policy guardrails. Protective SL/TP exits are never delayed.
        self.min_holding_steps = int(min_holding_steps)
        self.reentry_cooldown_steps = int(reentry_cooldown_steps)
        self.entry_cost_penalty = float(entry_cost_penalty)
        if (isinstance(account_trade_window, bool)
                or int(account_trade_window) != account_trade_window
                or account_trade_window < 1):
            raise ValueError("account_trade_window must be a positive integer")
        self.account_trade_window = int(account_trade_window)

        # v4.0 — Discrete action space: 0=HOLD, 1=OPEN_LONG, 2=OPEN_SHORT
        # Replaced 4D continuous Box to remove the "set tight SL, recycle entries" gradient.
        self.action_space = spaces.Discrete(3)

        # Fixed risk parameters — removes SL/TP/size as learnable exploits.
        # R:R = 1:2 (1.5× ATR stop, 3.0× ATR target). Size = 8% equity per trade.
        try:
            from config import FIXED_SL_MULT, FIXED_TP_MULT, FIXED_SIZE_PCT, FEATURE_CLIP_RANGE, TIME_FEATURE_COLS
            self.FIXED_SL_MULT  = FIXED_SL_MULT
            self.FIXED_TP_MULT  = FIXED_TP_MULT
            self.FIXED_SIZE_PCT = FIXED_SIZE_PCT
            _clip_range = FEATURE_CLIP_RANGE
            _time_cols = TIME_FEATURE_COLS
        except ImportError:
            self.FIXED_SL_MULT  = 1.5
            self.FIXED_TP_MULT  = 3.0
            self.FIXED_SIZE_PCT = 0.08
            _clip_range = 5.0
            _time_cols = ['hour_sin', 'hour_cos', 'dow_sin', 'dow_cos']

        # Reorder columns so the base timeframe time features are LAST in the feature matrix.
        # The extractor receives the same time-feature count from config.py and slices this tail.
        existing_time_cols = [c for c in _time_cols if c in self.df.columns]
        other_cols = [c for c in self.df.columns if c not in existing_time_cols]
        self.df = self.df[other_cols + existing_time_cols]

        # Features matrix
        self.features = self.df.values.astype(np.float32)
        self.features = np.nan_to_num(self.features, nan=0.0, posinf=0.0, neginf=0.0)
        # Final feature clipping to prevent gradient saturation in LSTM/GRN.
        self.features = np.clip(self.features, -_clip_range, _clip_range)

        # Observation space
        self.n_market_features = self.features.shape[1]
        self.n_account_features = 17
        self.obs_shape = self.n_market_features + self.n_account_features
        self.observation_space = spaces.Box(
            low=-np.inf, high=np.inf, shape=(self.obs_shape,), dtype=np.float32
        )

        self.reset_env_state()

    def _scale(self, raw_val, value_range):
        lo, hi = value_range
        return lo + (float(np.clip(raw_val, -1.0, 1.0)) + 1.0) * 0.5 * (hi - lo)

    def reset_env_state(self):
        self.max_steps = len(self.df) - 1
        # Bug #4 fix: use self.np_random (gym's per-env isolated RNG) instead of the global
        # np.random, which is inherited identically by all SubprocVecEnv worker forks,
        # making every worker pick the same random start step every episode.
        # FIX BUG-F: if fixed_episode_length is set (e.g. for eval), use it deterministically.
        if self.fixed_episode_length is not None:
            self.episode_limit = self.fixed_episode_length
        else:
            # Keep short smoke-test/evaluation episodes valid.  The old fixed
            # lower bound of 500 made any max_episode_steps < 500 fail during
            # construction with ``ValueError: low >= high``.
            max_episode_length = max(1, min(self.max_episode_steps, self.max_steps))
            min_episode_length = min(500, max_episode_length)
            self.episode_limit = int(
                self.np_random.integers(min_episode_length, max_episode_length + 1)
            )
        self.episode_step_counter = 0

        if self.random_start:
            self.current_step = int(self.np_random.choice(self.valid_start_steps))
        else:
            self.current_step = int(self.start_step or 0)
            if self.current_step not in self.valid_start_steps:
                raise ValueError("start_step must have a contiguous next candle")
        self.session_end = int(self.session_ends[np.searchsorted(self.session_ends, self.current_step)])

        self.balance = self.initial_balance
        self.positions = []
        self.trades_count = 0
        self.recent_entry_steps = deque()
        self.closed_trade_rewards = []
        self.realized_pnl_history = []       # Raw PnL per trade (no bonuses) — used for win-rate
        self.tp_bonus_history = []           # v1.4 fix: TP bonuses stored separately to avoid double-count
        self.episode_trades = []             # Untruncated full trade log for evaluation
        self.returns_history = [self.initial_balance]
        self.equity_history = [self.initial_balance]

        self.peak_equity = self.initial_balance
        self.prev_equity = self.initial_balance
        self.start_price = float(self.raw_close[self.current_step])

        self.consecutive_same_dir = 0
        self.consecutive_losses = 0
        self.last_trade_dir = 0
        self.time_flat = 0
        self.last_exit_step = -10**9       # Required for post-exit hold gate (Change 1C)
        self.total_funding_paid = 0.0
        self._last_funding_step = -1
        self._episode_done = False
        self.episode_end_reason = None
        self._last_stop_check_step = self.current_step
        # v4.0: previous_action / T9 deque tracking removed (jitter penalty + T9 deleted)


    def _log_realtime_trade(self, msg):
        try:
            with open("realtime_trades.log", "a") as f:
                f.write(msg + "\n")
        except:
            pass

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.reset_env_state()
        return self._get_obs(), self._get_info()

    def _get_info(self):
        equity = self._get_equity(self.current_step)
        return {
            "step": self.current_step,
            "balance": self.balance,
            "equity": equity,
            "open_positions": len(self.positions),
            "trades": self.trades_count,
            "drawdown": (self.peak_equity - equity) / (self.peak_equity + 1e-8),
            "funding_paid": self.total_funding_paid,
            "episode_end_reason": self.episode_end_reason,
            "price": float(self.raw_close[self.current_step]),
            "timestamp": str(self.df.index[self.current_step]),
            "position_direction": self.positions[0]['direction'] if self.positions else 0,
            "position_size": sum(p['size_pct'] for p in self.positions),
            # Bug #3 fix: snapshot episode_trades here so evaluate.py can read it
            # from the info dict BEFORE DummyVecEnv auto-resets the environment.
            # After auto-reset, raw_env.episode_trades is wiped — reading it directly
            # causes missed trades on the terminal step (including liquidations).
            "episode_trades": list(self.episode_trades),
        }

    def set_friction(self, fee: float, spread: float, mult: float = 1.0,
                     *, maker_fee: float | None = None):
        """Set taker/spread independently; an omitted maker preserves its rate.

        Legacy zero-fee diagnostics zero both commissions. Supply maker_fee
        explicitly to restore fees afterwards or to set a distinct maker rate.
        """
        self.transaction_fee = fee
        if maker_fee is not None:
            self.maker_fee = maker_fee
        elif fee == 0:
            self.maker_fee = 0.0
        self.spread_pct = spread
        self.friction_mult = mult


    def require_contiguous_evaluation(self):
        if len(self.session_starts) != 1:
            raise ValueError("Full evaluation requires a contiguous 15-minute dataset; select an explicit session")

    def _get_spread(self, step_idx, execution_price=None, information_step=None):
        price = self.raw_close[step_idx] if execution_price is None else execution_price
        known_step = step_idx if information_step is None else information_step
        base = price * self.spread_pct
        vol_adj = self.raw_atr[known_step] * 0.05
        mult = getattr(self, 'friction_mult', 1.0)
        return (base + vol_adj) * mult

    def _get_slippage(self, step_idx, size_pct, is_stop=False, execution_price=None,
                      information_step=None):
        # FIX BUG-B: Previous ATR*0.03 produced 5.79% round-trip on min-size notional (~60x too high).
        # New model: base slip = price * slippage_bps (default 5 bips = 0.0005).
        # This represents price impact per executed unit, properly scaling for any position size.
        # slippage_bps is a configurable constructor param for stress testing (try 0.0001 and 0.001).
        price = self.raw_close[step_idx] if execution_price is None else execution_price
        known_step = step_idx if information_step is None else information_step
        base = price * self.slippage_bps

        stop_mult = 2.0 if is_stop else 1.0
        gap_mult = 1.5 if (self.enable_gap_risk and step_idx > 0 and
                          abs(self.raw_open[step_idx] - self.raw_close[step_idx - 1]) > self.raw_atr[known_step]) else 1.0
        
        mult = getattr(self, 'friction_mult', 1.0)
        return base * stop_mult * gap_mult * mult

    def _get_funding_rate(self, step_idx):
        rate = self.funding_rate
        if self.funding_oscillation:
            phase = step_idx * 0.005
            # Bug #6 fix: use env-isolated RNG — global np.random is shared across all
            # SubprocVecEnv workers (forked processes inherit identical RNG state).
            noise = self.np_random.normal(0, abs(self.funding_rate) * 0.3)
            rate = self.funding_rate * (np.sin(phase) + 0.5 * np.sin(phase * 2.1) + noise)
        return rate / 32.0

    def _apply_funding(self):
        if self.funding_mode == 'historical':
            if self._last_funding_step == self.current_step or not self.raw_funding_event[self.current_step]:
                return 0.0
            self._last_funding_step = self.current_step
            rate = self.raw_funding_rate[self.current_step]
            mark = self.raw_funding_mark[self.current_step]
        else:
            rate = self._get_funding_rate(self.current_step)
            mark = self.raw_close[self.current_step]
        total_cost = 0.0
        for pos in self.positions:
            notional = pos['crypto'] * mark
            if pos['direction'] == 1:
                cost = notional * rate
            else:
                cost = notional * (-rate)
            pos['funding_paid'] += cost
            total_cost += cost
        self.balance -= total_cost
        self.total_funding_paid += total_cost
        return total_cost

    def _get_unrealized_pnl(self, step_idx):
        if not self.positions:
            return 0.0
        price = self.raw_close[step_idx]
        spread = self._get_spread(step_idx)
        total = 0.0
        for pos in self.positions:
            # Bug #5 fix: deduct realistic liquidation cost (spread + slippage + exit fee).
            # Without this, the agent sees a sharp negative reward spike when it closes a
            # position (real exit cost suddenly applied), and learns to hold forever to avoid it.
            slip = self._get_slippage(step_idx, pos['size_pct'], is_stop=False)
            if pos['direction'] == 1:
                adj_exit = price - spread / 2 - slip
                gross = pos['crypto'] * max(adj_exit, 0.01)
                exit_fee = gross * self.transaction_fee
                total += pos['crypto'] * (adj_exit - pos['entry']) - exit_fee
            else:
                adj_exit = price + spread / 2 + slip
                exit_fee = pos['crypto'] * adj_exit * self.transaction_fee
                total += pos['crypto'] * (pos['entry'] - adj_exit) - exit_fee
        return total

    def _get_position_net_value(self, step_idx):
        return self._get_unrealized_pnl(step_idx)

    def _get_equity(self, step_idx):
        margin_used = sum(p['margin_used'] for p in self.positions)
        return self.balance + margin_used + self._get_position_net_value(step_idx)

    def _get_free_margin(self):
        # self.balance already represents free unencumbered cash because we deduct margin_used upon entry.
        return self.balance

    def _liquidate_all(self, reason='margin_call'):
        price = self.raw_close[self.current_step]
        for pos in self.positions[:]:
            self._close_position(pos, price, 'liquidation')
        self.positions = []

    def _close_position(self, pos, raw_price, reason):
        """Close position. raw_price is the unmodified market price.
        Spread and slippage are applied here ONCE based on reason."""
        is_stop = reason in ['sl', 'gap_sl', 'margin_call', 'liquidation']
        is_tp = reason in ['tp', 'gap_tp']
        
        # Limit orders (TP) do not incur spread or slippage, and use maker fee
        if is_tp:
            spread = 0.0
            slip = 0.0
            applicable_fee = self.maker_fee
        else:
            # A stop executes before this candle closes. Its eventual ATR/close
            # cannot determine an earlier fill; use the last completed candle.
            known_step = max(0, self.current_step - 1) if reason in ('sl', 'gap_sl') else self.current_step
            spread = self._get_spread(self.current_step, raw_price, known_step)
            slip = self._get_slippage(self.current_step, pos['size_pct'], is_stop=is_stop,
                                      execution_price=raw_price, information_step=known_step)
            applicable_fee = self.transaction_fee

        # Extra slippage for extreme scenarios
        if reason == 'liquidation':
            slip *= 1.5
        elif reason == 'gap_sl':
            slip *= 1.5

        if pos['direction'] == 1:
            adj_exit = raw_price - spread / 2 - slip
            borrowed = pos['cost_basis'] * (self.leverage - 1)
            gross = pos['crypto'] * max(adj_exit, 0.01)
            exit_fee = gross * applicable_fee
            net_gross = gross - exit_fee
            returned_cash = net_gross - borrowed
        else:
            adj_exit = raw_price + spread / 2 + slip
            gross_pnl = pos['crypto'] * (pos['entry'] - adj_exit)
            exit_fee = pos['crypto'] * adj_exit * applicable_fee
            returned_cash = pos['cost_basis'] + gross_pnl - exit_fee

        # MEDIUM-3 FIX: Subtract funding costs from realized PnL.
        # Old code excluded pos['funding_paid'] meaning the reported PnL ignored
        # the total cost of holding a leveraged position over time (funding payments).
        realized_pnl = returned_cash - pos['cost_basis'] - pos['fees_paid'] - pos['funding_paid']
        self.balance += returned_cash
        self.realized_pnl_history.append(realized_pnl)   # Raw PnL — no bonuses added here
        self.closed_trade_rewards.append(realized_pnl)
        self.last_exit_step = self.current_step
        
        dir_str = "LONG" if pos['direction'] == 1 else "SHORT"
        self._log_realtime_trade(f"[CLOSE] Step: {self.current_step} | {dir_str} | Reason: {reason.upper()} | Entry: {pos['entry']:.2f} -> Exit: {adj_exit:.2f} | PnL: ${realized_pnl:.2f}")
        
        # Log to untruncated history for backtest evaluation
        self.episode_trades.append({
            'trade_id': len(self.episode_trades) + 1,
            'step': self.current_step,
            'entry_step': pos['entry_step'],
            'direction': pos['direction'],
            'entry_price': pos['entry'],
            'exit_price': adj_exit,
            'position_size': pos['size_pct'],
            'leverage': self.leverage,
            'gross_pnl': realized_pnl + exit_fee + pos['fees_paid'] + pos['funding_paid'],
            'fees': exit_fee + pos['fees_paid'],
            'funding': pos['funding_paid'],
            'slippage': slip * pos['crypto'] + pos.get('entry_slippage_cost', 0.0),
            'exit_slippage_per_unit': slip,
            'quantity': pos['crypto'],
            'pnl': realized_pnl,
            'holding_duration': self.current_step - pos['entry_step'],
            'reason': reason
        })

        # v4.0: TP bonus REMOVED — non-equity shaping that creates incentive to chase TPs.
        # Costs already reduce equity → already in the log-return reward signal.
        self.tp_bonus_history.append(0.0)

        # Truncate lists to prevent memory leak over long training times
        if len(self.realized_pnl_history) > 1000:
            self.realized_pnl_history = self.realized_pnl_history[-500:]
            self.closed_trade_rewards = self.closed_trade_rewards[-500:]
            self.tp_bonus_history = self.tp_bonus_history[-500:]

        if realized_pnl < 0:
            self.consecutive_losses += 1
        else:
            self.consecutive_losses = 0

        return realized_pnl

    def _open_position(self, direction, size_pct, sl_mult, tp_mult):
        price = self.raw_close[self.current_step]
        spread = self._get_spread(self.current_step)
        slip = self._get_slippage(self.current_step, size_pct, is_stop=False)

        if direction == 1:
            fill_price = price + spread / 2 + slip
        else:
            fill_price = price - spread / 2 - slip

        # MEDIUM-2 FIX: Use total equity for position sizing instead of remaining cash.
        # Old code used self.balance (remaining free cash after other positions are margined),
        # which caused each successive position to be sized smaller than the previous one.
        # Using total equity ensures consistent sizing regardless of number of open positions.
        trade_allocation = self._get_equity(self.current_step) * size_pct
        notional = trade_allocation * self.leverage
        entry_fee = notional * self.transaction_fee
        buffer = trade_allocation * 0.02
        total_required = trade_allocation + entry_fee + buffer

        # Prevent fee-churning immediately after any exit.
        if self.current_step - self.last_exit_step < self.reentry_cooldown_steps:
            return False, 0.0

        if len(self.positions) >= self.max_positions:
            return False, 0.0  # Silently convert blocked action to 'Hold' without penalty

        # REAL-WORLD GUARDRAIL: No DCA into losing trades / No position spamming
        if len(self.positions) > 0:
            same_dir_positions = [p for p in self.positions if p['direction'] == direction]
            if len(same_dir_positions) > 0:
                last_pos = same_dir_positions[-1]
                
                # Calculate TRUE unrealized PnL of the last position including immediate execution costs
                slip = self._get_slippage(self.current_step, last_pos['size_pct'], is_stop=False)
                if direction == 1:
                    adj_exit = price - spread / 2 - slip
                    pnl_pct = (adj_exit - last_pos['entry']) / (last_pos['entry'] + 1e-8)
                else:
                    adj_exit = price + spread / 2 + slip
                    pnl_pct = (last_pos['entry'] - adj_exit) / (last_pos['entry'] + 1e-8)
                
                # Rule: Do not allow opening a new position if the last one is NOT in clear profit
                if pnl_pct <= 0.005:  # Must be at least 0.5% in true net profit to pyramid
                    return False, 0.0  # Silently convert blocked DCA attempt to 'Hold' without penalty

        if self.balance < total_required:
            return False, 0.0  # Silently convert to hold without penalty

        # Partial fill simulation
        fill_ratio = 1.0
        # Bug #6 fix: use env-isolated RNG for partial fills (same reason as funding noise)
        if size_pct > 0.05 and self.np_random.random() < self.partial_fill_prob:
            fill_ratio = float(self.np_random.uniform(0.6, 0.9))
            if self.verbose:
                print(f"Partial fill: {fill_ratio:.2%}")

        actual_allocation = trade_allocation * fill_ratio
        actual_notional = actual_allocation * self.leverage
        actual_fee = actual_notional * self.transaction_fee
        crypto_amount = actual_notional / (fill_price + 1e-8)

        atr = max(self.raw_atr[self.current_step], price * 0.005)
        if direction == 1:
            sl = fill_price - (atr * sl_mult)
            tp = fill_price + (atr * tp_mult)
        else:
            sl = fill_price + (atr * sl_mult)
            tp = fill_price - (atr * tp_mult)

        pos = {
            'direction': direction,
            'entry': fill_price,
            'crypto': crypto_amount,
            'sl': sl,
            'tp': tp,
            'sl_mult': sl_mult,
            'tp_mult': tp_mult,
            'highest': fill_price,
            'lowest': fill_price,
            'cost_basis': actual_allocation,
            'margin_used': actual_allocation,
            'size_pct': size_pct * fill_ratio,
            'entry_step': self.current_step,
            'funding_paid': 0.0,
            'fees_paid': actual_fee,
            'entry_slippage_cost': slip * crypto_amount,
        }

        self.positions.append(pos)
        self.balance -= (actual_allocation + actual_fee)
        
        dir_str = "LONG" if direction == 1 else "SHORT"
        self._log_realtime_trade(f"[OPEN] Step: {self.current_step} | {dir_str} | Entry: {fill_price:.2f} | SL: {sl:.2f} (x{sl_mult:.2f}) | TP: {tp:.2f} (x{tp_mult:.2f})")

        self.trades_count += 1
        self.recent_entry_steps.append(self.current_step)

        if self.last_trade_dir == direction:
            self.consecutive_same_dir += 1
        else:
            # LOW-1 FIX: First trade of episode (last_trade_dir==0) should set counter to 1,
            # not 0. Previously: `1 if last_trade_dir != 0 else 0` → first trade got 0.
            self.consecutive_same_dir = 1
        self.last_trade_dir = direction

        # The equity update includes execution cost.  This small explicit term
        # makes a marginal signal pay its estimated round-trip crossing cost
        # at entry, discouraging excessive low-edge trades.
        expected_exit_fee = actual_notional * self.transaction_fee
        expected_spread_cost = crypto_amount * spread
        expected_slippage_cost = crypto_amount * slip * 2.0
        expected_round_trip_cost = actual_fee + expected_exit_fee + expected_spread_cost + expected_slippage_cost
        penalty = -self.entry_cost_penalty * (expected_round_trip_cost / (self._get_equity(self.current_step) + 1e-8)) * 100.0

        return True, penalty

    def _check_stops_and_gaps(self):
        # Each closed candle is consumed once; never replay it with a new stop.
        if self.current_step <= self._last_stop_check_step:
            return
        self._last_stop_check_step = self.current_step
        if not self.positions:
            return

        curr_open = self.raw_open[self.current_step]
        curr_high = self.raw_high[self.current_step]
        curr_low = self.raw_low[self.current_step]
        atr = max(self.raw_atr[self.current_step], self.raw_close[self.current_step] * 0.005)

        remaining = []

        for pos in self.positions:
            # Gap risk: pass raw open price, _close_position handles slippage
            if self.enable_gap_risk and self.current_step > 0:
                gap_hit = False
                if pos['direction'] == 1:
                    if curr_open <= pos['sl'] and pos['sl'] > 0:
                        self._close_position(pos, curr_open, 'gap_sl')
                        gap_hit = True
                    elif curr_open >= pos['tp'] and pos['tp'] > 0:
                        self._close_position(pos, curr_open, 'gap_tp')
                        gap_hit = True
                else:
                    if curr_open >= pos['sl'] and pos['sl'] > 0:
                        self._close_position(pos, curr_open, 'gap_sl')
                        gap_hit = True
                    elif curr_open <= pos['tp'] and pos['tp'] > 0:
                        self._close_position(pos, curr_open, 'gap_tp')
                        gap_hit = True

                if gap_hit:
                    continue

            # Normal stops: pass raw SL/TP price, _close_position handles slippage
            if pos['direction'] == 1:
                sl_hit = curr_low <= pos['sl'] and pos['sl'] > 0
                tp_hit = curr_high >= pos['tp'] and pos['tp'] > 0
                if sl_hit and tp_hit:
                    # Bug #6 fix: both levels breached in one candle — resolve by proximity to open.
                    # Previously SL was always triggered first, creating an artificial pessimistic
                    # bias. Now whichever level was closest to curr_open wins (more realistic).
                    if abs(curr_open - pos['sl']) <= abs(curr_open - pos['tp']):
                        self._close_position(pos, pos['sl'], 'sl')
                    else:
                        self._close_position(pos, pos['tp'], 'tp')
                    continue
                elif sl_hit:
                    self._close_position(pos, pos['sl'], 'sl')
                    continue
                elif tp_hit:
                    self._close_position(pos, pos['tp'], 'tp')
                    continue

            else:
                sl_hit = curr_high >= pos['sl'] and pos['sl'] > 0
                tp_hit = curr_low <= pos['tp'] and pos['tp'] > 0
                if sl_hit and tp_hit:
                    # Bug #6 fix: same proximity-to-open logic for short positions
                    if abs(curr_open - pos['sl']) <= abs(curr_open - pos['tp']):
                        self._close_position(pos, pos['sl'], 'sl')
                    else:
                        self._close_position(pos, pos['tp'], 'tp')
                    continue
                elif sl_hit:
                    self._close_position(pos, pos['sl'], 'sl')
                    continue
                elif tp_hit:
                    self._close_position(pos, pos['tp'], 'tp')
                    continue


            # Stops above were active before this candle. New trailing levels
            # become active only on the NEXT candle. TP stays fixed at entry.
            pos['highest'] = max(pos['highest'], curr_high)
            pos['lowest'] = min(pos['lowest'], curr_low)
            if self.current_step - pos['entry_step'] >= self.min_holding_steps:
                close = float(self.raw_close[self.current_step])
                if pos['direction'] == 1:
                    # A newly placed sell stop cannot be above the current market.
                    new_sl = min(pos['highest'] - atr * pos['sl_mult'], close)
                    pos['sl'] = max(pos['sl'], new_sl)
                else:
                    new_sl = max(pos['lowest'] + atr * pos['sl_mult'], close)
                    pos['sl'] = min(pos['sl'], new_sl)

            remaining.append(pos)

        self.positions = remaining

    def _get_obs(self):
        step = min(self.current_step, self.max_steps)
        market = self.features[step]

        equity = self._get_equity(step)
        unrealized = self._get_unrealized_pnl(step)
        free_margin = self._get_free_margin()
        margin_used = sum(p['margin_used'] for p in self.positions)
        drawdown = (self.peak_equity - equity) / (self.peak_equity + 1e-8)

        vol = 0.0
        if len(self.equity_history) > 20:
            recent = np.array(self.equity_history[-21:], dtype=np.float64)
            if len(recent) > 1 and np.all(recent > 0):
                rets = np.diff(recent) / recent[:-1]
                vol = float(np.std(rets) * np.sqrt(96 * 365))  # 96 candles/day (15m), 365 days/year (crypto)

        regime = 0.0
        if self.has_regime:
            if 'trend_strength' in self.df.columns:
                regime = float(self.df['trend_strength'].iloc[step]) / 100.0
            elif 'ADX_14' in self.df.columns:
                # v4.1 FIX: ADX_14 is already scaled to [-1, 1] in feature_engineering.py
                # Don't divide by 100 again. Map from [-1,1] to [0,1] for account feature.
                regime = np.clip((float(self.df['ADX_14'].iloc[step]) + 1.0) / 2.0, 0.0, 1.0)

        # Determine net directional exposure for state representation
        current_direction = 0.0
        if len(self.positions) > 0:
            current_direction = float(self.positions[0]['direction'])

        # Let the policy observe the two trade guardrails.
        youngest_position_age = min(
            (self.current_step - p['entry_step'] for p in self.positions),
            default=0,
        )
        cooldown_remaining = max(
            0,
            self.reentry_cooldown_steps - (self.current_step - self.last_exit_step),
        )

        # Entries in (t-window, t], not lifetime episode count. The denominator
        # is the maximum possible entries with one action per candle and the
        # configured post-exit cooldown (an entry exits no earlier than t+1).
        while (self.recent_entry_steps
               and self.recent_entry_steps[0] <= step - self.account_trade_window):
            self.recent_entry_steps.popleft()
        max_recent_entries = min(self.account_trade_window, self.max_positions * (
            1 + (self.account_trade_window - 1) // (self.reentry_cooldown_steps + 1)))

        account = np.array([
            np.clip(self.balance / (self.peak_equity + 1e-8), 0.0, 1.0),
            np.clip(equity / (self.peak_equity + 1e-8), 0.0, 1.0),
            np.clip(free_margin / (equity + 1e-8), 0.0, 1.0),
            np.clip(margin_used / (equity + 1e-8), 0.0, 1.0),
            len(self.positions) / self.max_positions,
            np.clip(unrealized / (equity + 1e-8), -1.0, 1.0),
            np.clip(drawdown, 0.0, 1.0),
            np.clip(len(self.recent_entry_steps) / max_recent_entries, 0.0, 1.0),
            np.clip(vol / 2.0, 0.0, 1.0),
            regime,
            np.clip(self.consecutive_same_dir / 10.0, 0.0, 1.0),
            np.clip(self.consecutive_losses / 5.0, 0.0, 1.0),
            current_direction,
            np.clip(youngest_position_age / max(self.min_holding_steps, 1), 0.0, 1.0),
            np.clip(cooldown_remaining / max(self.reentry_cooldown_steps, 1), 0.0, 1.0),
            # LOW-3 FIX: Replaced dead hardcoded 0.0 with time_flat signal.
            # time_flat counts consecutive steps with no open position, giving the
            # agent awareness of how long it has been idle (useful for exploration pressure).
            np.clip(self.time_flat / 100.0, 0.0, 1.0),
            # Session/data-end settlement is a finite task boundary. Expose its
            # horizon, but never the external random sampling cutoff. Reciprocal
            # encoding is bounded and remains distinct at every remaining step.
            1.0 / (1.0 + max(self.session_end - step, 0)),
        ], dtype=np.float32)

        account = np.clip(account, -1e6, 1e6)
        return np.nan_to_num(np.concatenate([market, account]), nan=0.0, posinf=0.0, neginf=0.0)

    def step(self, action):
        """Observe close t, execute at close t, then settle candle t+1 once.

        Funding accrues for this interval on the exposure at its start. Stops
        use levels established before the new candle; trailing changes apply
        to the following candle. Sampling cutoffs preserve the continuation
        state; only economic termination settles remaining holdings.
        """
        if self._episode_done or self.current_step >= self.session_end:
            raise RuntimeError("Episode ended; call reset() before step().")
        action = int(action)
        if not self.action_space.contains(action):
            raise ValueError(f"Invalid discrete action: {action}")
        self.closed_trade_rewards = []
        equity_before = float(self._get_equity(self.current_step))
        penalty = 0.0

        # Reentry cooldown and open-position age are separate rules.
        can_trade = (
            self.current_step - self.last_exit_step >= self.reentry_cooldown_steps
            and all(self.current_step - p['entry_step'] >= self.min_holding_steps
                    for p in self.positions)
        )
        if can_trade and action in (1, 2):
            _, penalty = self._open_position(
                1 if action == 1 else -1, self.FIXED_SIZE_PCT,
                self.FIXED_SL_MULT, self.FIXED_TP_MULT,
            )

        # Keep legacy synthetic experiments explicit. Historical funding settles
        # at the reached close, after intrabar exits and before the next action.
        if self.funding_mode == 'synthetic':
            self._apply_funding()
        self.current_step += 1
        self.episode_step_counter += 1
        self._check_stops_and_gaps()
        if self.funding_mode == 'historical':
            self._apply_funding()

        equity = float(self._get_equity(self.current_step))
        margin_used = sum(p['margin_used'] for p in self.positions)
        liquidated = bool(margin_used > 0 and
                          equity / margin_used <= self.liquidation_margin_ratio)
        if liquidated:
            self._liquidate_all('liquidation')
            equity = float(self._get_equity(self.current_step))
        session_ended = self.current_step >= self.session_end
        terminated = liquidated or equity <= 0 or session_ended
        truncated = not terminated and self.episode_step_counter >= self.episode_limit
        self.episode_end_reason = (
            'liquidation' if liquidated else 'insolvency' if equity <= 0 else
            ('data_gap' if self.session_end < self.max_steps else 'data_end') if session_ended else
            'sampling_cutoff' if truncated else None
        )
        # SB3 bootstraps TimeLimit.truncated from terminal_observation using the
        # ongoing recurrent state. Do not alter holdings/cash/cooldown at a cap.
        # Real data/session termination includes settlement and never bootstraps.
        if terminated and self.positions:
            final_price = float(self.raw_close[self.current_step])
            for pos in list(self.positions):
                reason = self.episode_end_reason
                self._close_position(pos, final_price, reason)
            self.positions.clear()
            equity = float(self._get_equity(self.current_step))

        self._episode_done = bool(terminated or truncated)
        self.time_flat = self.time_flat + 1 if not self.positions else 0
        if not self.positions:
            self.last_trade_dir = 0
            self.consecutive_same_dir = 0
        self.peak_equity = max(self.peak_equity, equity)
        # Floor only protects the log at insolvency; normal rewards telescope.
        reward = penalty + 100.0 * np.log(max(equity, 1e-8) / max(equity_before, 1e-8))
        self.prev_equity = equity
        self.equity_history.append(equity)
        self.returns_history.append(self.balance)
        if len(self.equity_history) > 200:
            self.equity_history = self.equity_history[-150:]
        if len(self.returns_history) > 200:
            self.returns_history = self.returns_history[-150:]
        return (self._get_obs(), float(np.clip(reward, -1000.0, 1000.0)),
                bool(terminated), bool(truncated), self._get_info())

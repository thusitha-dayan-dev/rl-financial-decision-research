"""Small causal feature example, distinct from the archived 60-feature schema."""
import numpy as np
import pandas as pd

FEATURES = ('return_1', 'ema_8_distance', 'ema_32_distance', 'rsi_14', 'volume_z', 'range')


def synthetic_candles(rows=1024, seed=42):
    if rows < 96:
        raise ValueError('At least 96 rows required for warm-up and an episode')
    rng = np.random.default_rng(seed)
    close = 100 * np.exp(np.cumsum(rng.normal(0, .003, rows)))
    opening = np.r_[close[0], close[:-1]]
    spread = rng.uniform(.0002, .002, rows)
    return pd.DataFrame(dict(open=opening, high=np.maximum(opening, close)*(1+spread),
                             low=np.minimum(opening, close)*(1-spread), close=close,
                             volume=rng.lognormal(5, .3, rows), funding_rate=np.zeros(rows)),
                        index=pd.date_range('2020-01-01', periods=rows, freq='15min', tz='UTC'))


def engineer_features(frame):
    """At close t, use only rows <= t; drop the first 64 warm-up rows."""
    required = ['open', 'high', 'low', 'close', 'volume', 'funding_rate']
    if not isinstance(frame.index, pd.DatetimeIndex) or not frame.index.is_unique or not frame.index.is_monotonic_increasing:
        raise ValueError('Expected a unique chronological DatetimeIndex')
    values = frame[required].to_numpy(dtype=float)
    if not np.isfinite(values).all() or (frame[['open', 'high', 'low', 'close']] <= 0).any().any() or (frame.volume < 0).any():
        raise ValueError('Nonfinite values, invalid prices or negative volume')
    if (frame.high < frame[['open', 'close', 'low']].max(axis=1)).any() or (frame.low > frame[['open', 'close']].min(axis=1)).any():
        raise ValueError('Invalid OHLC range')
    out = frame[required].copy()
    close = frame.close
    out['return_1'] = np.log(close / close.shift(1)) * 100
    for span in (8, 32):
        out[f'ema_{span}_distance'] = (close / close.ewm(span=span, adjust=False).mean() - 1) * 100
    diff = close.diff()
    up = diff.clip(lower=0).ewm(alpha=1/14, adjust=False).mean()
    down = (-diff.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean()
    out['rsi_14'] = (up-down) / (up+down+1e-12)
    volume = np.log1p(frame.volume)
    out['volume_z'] = (volume-volume.rolling(32).mean())/(volume.rolling(32).std()+1e-8)
    out['range'] = (frame.high-frame.low)/close*100
    out[list(FEATURES)] = out[list(FEATURES)].clip(-5, 5)
    return out.iloc[64:].dropna()

"""Causal 28-completed-UTC-day features from close-labelled 15-minute bars."""
from dataclasses import dataclass
import numpy as np
import pandas as pd

DAYS = 28
HOURS = 24
FIELDS = ("open", "high", "low", "close", "volume")
DAILY_WIDTH = DAYS * len(FIELDS)
WIDTH = DAILY_WIDTH * (1 + HOURS)


def utc_index(index):
    if not isinstance(index, pd.DatetimeIndex) or index.hasnans:
        raise ValueError("Expected a UTC or UTC-naive close timestamp index")
    return pd.to_datetime(index, utc=True).as_unit("ns")


@dataclass
class CalendarHistory:
    days: pd.DatetimeIndex
    features: np.ndarray
    available: np.ndarray

    def day_indices(self, index):
        indices = self.days.get_indexer(utc_index(index).floor("D"))
        if (indices < 0).any():
            raise ValueError("Decision outside prepared calendar")
        return indices


def build_history(frame):
    index = utc_index(frame.index)
    if (index.empty or not index.is_monotonic_increasing or not index.is_unique
            or (index != index.floor("15min")).any()):
        raise ValueError("Expected sorted unique 15-minute close timestamps")
    bars = frame.loc[:, list(FIELDS)].astype("float64").copy()
    bars.index = index
    if (not np.isfinite(bars.to_numpy()).all() or (bars.iloc[:, :4] <= 0).any().any()
            or (bars.volume < 0).any() or (bars.low > bars[["open","close"]].min(axis=1)).any()
            or (bars.high < bars[["open","close"]].max(axis=1)).any()):
        raise ValueError("Invalid source OHLCV")
    agg = dict(open="first", high="max", low="min", close="last", volume="sum")
    # Index t is candle CLOSE. The 00:00 close completes the preceding UTC day.
    groups = bars.resample("1h", closed="right", label="right")
    hourly = groups.agg(agg).where(groups.size().eq(4), axis=0)
    days = pd.date_range(index[0].floor("D"), index[-1].floor("D"), freq="D")
    features = np.zeros((len(days), WIDTH), dtype=np.float32)
    available = np.zeros(len(days), dtype=bool)
    # A canonical 24-hour grid per day makes every missing hour explicit.
    hour_ends = pd.date_range(end=days[-1], periods=len(days)*HOURS, freq="h")
    hours = hourly.reindex(hour_ends).to_numpy().reshape(len(days), HOURS, 5)
    daily = np.column_stack((hours[:,0,0], hours[:,:,1].max(axis=1),
                             hours[:,:,2].min(axis=1), hours[:,-1,3], hours[:,:,4].sum(axis=1)))
    for end in range(DAYS-1, len(days)):
        start = end-DAYS+1
        h = hours[start:end+1]
        if not np.isfinite(h).all():
            continue
        d = daily[start:end+1]
        # Shared daily path relative to the last closed day, oldest first.
        prices = np.log(d[:,:4]) - np.log(d[-1,3])
        volume = np.log1p(d[:,4])
        daily_part = np.column_stack((prices, volume-volume.mean()))
        # Hourly details are anchored to each completed day's close and mean volume.
        detail_prices = np.log(h[:,:,:4]) - np.log(d[:,None,3,None])
        detail_volume = np.log1p(h[:,:,4]) - np.log1p(d[:,4,None]/HOURS)
        detail = np.concatenate((detail_prices, detail_volume[:,:,None]), axis=2)
        features[end] = np.concatenate((daily_part.ravel(), detail.ravel()))
        if not np.isfinite(features[end]).all():
            raise ValueError("Unrepresentable calendar history")
        available[end] = True
    return CalendarHistory(days, features, available)

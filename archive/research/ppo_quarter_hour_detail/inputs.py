"""Same-width calendar views. Each row is valid from its UTC midnight onward."""
import numpy as np
import pandas as pd

from research.ppo_calendar_history.candles import (
    CalendarHistory, DAYS, DAILY_WIDTH, FIELDS, build_history, utc_index,
)

PER_DAY = 96
WIDTH = DAILY_WIDTH + DAYS * PER_DAY * len(FIELDS)


def build_arm(frame, arm, last_close):
    """Restrict timeline before aggregation, including when invoked on a full TRAIN frame."""
    if arm not in ("hourly", "quarter"):
        raise ValueError("Unknown candle resolution")
    times = utc_index(frame.index)
    cutoff = utc_index(pd.DatetimeIndex([last_close]))[0]
    if cutoff not in times:
        raise ValueError("Partition must end on an actual decision close")
    return build_views(frame.loc[times <= cutoff])[arm]


def build_views(frame):
    daily = build_history(frame)
    bars = frame.loc[:, list(FIELDS)].set_axis(utc_index(frame.index))
    ends = pd.date_range(end=daily.days[-1], periods=len(daily.days) * PER_DAY, freq="15min")
    quarters = bars.reindex(ends).to_numpy(dtype=np.float64).reshape(-1, PER_DAY, 5)
    features = {arm: np.zeros((len(daily.days), WIDTH), dtype=np.float32)
                for arm in ("hourly", "quarter")}
    for end in np.flatnonzero(daily.available):
        q = quarters[end - DAYS + 1:end + 1]
        if not np.isfinite(q).all():
            raise ValueError("Quarter-hour grid disagrees with the hourly coverage mask")
        hours = q.reshape(DAYS, 24, 4, 5)
        coarse = np.stack((hours[:, :, 0, 0], hours[:, :, :, 1].max(2),
                           hours[:, :, :, 2].min(2), hours[:, :, -1, 3],
                           hours[:, :, :, 4].sum(2) / 4), axis=2)
        day_close = np.log(q[:, -1, 3])[:, None, None]
        vol_anchor = np.log1p(q[:, :, 4].mean(1))[:, None]
        for arm, detail in (("quarter", q), ("hourly", coarse.repeat(4, axis=1))):
            row = features[arm][end]
            row[:DAILY_WIDTH] = daily.features[end, :DAILY_WIDTH]
            path = row[DAILY_WIDTH:].reshape(DAYS, PER_DAY, 5)
            path[:, :, :4] = np.log(detail[:, :, :4]) - day_close
            path[:, :, 4] = np.log1p(detail[:, :, 4]) - vol_anchor
            if not np.isfinite(row).all():
                raise ValueError("Nonfinite quarter-hour input")
    return {arm: CalendarHistory(daily.days, table, daily.available.copy())
            for arm, table in features.items()}

"""Read-only input coverage and alignment for the permitted TRAIN file."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from research_access import require_access
from research.reward_alignment_execution import common
from .candles import FIELDS, build_history, utc_index


def check_inputs():
    require_access(common.DATA, "development")
    if common.sha(common.DATA) != common.DATA_SHA:
        raise ValueError("Unexpected TRAIN source")
    cols = list(FIELDS) + ["1-d_"+f for f in FIELDS]
    frame = pd.read_parquet(common.DATA, columns=cols)
    index = utc_index(frame.index)
    for rule in common.read(common.ROOT/"research/data_use_registry.json")["calendar_reservations"]:
        start = pd.Timestamp(rule["start_utc"], tz="UTC")
        stop = pd.Timestamp(rule["end_utc"], tz="UTC") + pd.Timedelta(days=1)
        if ((index >= start) & (index < stop)).any():
            raise ValueError("Reserved calendar")
    history = build_history(frame)
    available = history.available[history.day_indices(index)]
    coverage = [dict(rows=hi-lo, ready=int(available[lo:hi].sum())) for lo,hi in common.BLOCKS]
    # Verify the aggregation convention against the separately merged raw daily candles.
    bars = frame.loc[:,list(FIELDS)].set_axis(index)
    groups = bars.resample("1D", closed="right", label="right")
    daily = groups.agg(dict(open="first", high="max", low="min", close="last", volume="sum"))
    daily = daily.loc[groups.size().eq(96)]
    reference = frame.set_axis(index).loc[daily.index, cols[5:]].to_numpy()
    np.testing.assert_allclose(daily.to_numpy(),reference,rtol=1e-5,atol=1e-6)
    return dict(train_sha256=common.DATA_SHA, rows=len(frame), matching_complete_days=len(daily),
                relative_tolerance=1e-5, absolute_tolerance=1e-6, coverage=coverage)


if __name__ == "__main__":
    print(json.dumps(check_inputs(), indent=2))

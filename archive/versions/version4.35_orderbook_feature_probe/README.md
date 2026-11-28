# v4.35 live order-book feature data probe

**Superseded timing/quality logic:** v4.36 found that this initial reader used
local receipt time and admitted collector-rejected raw quotes. Saved exports
are retained for provenance, but must be regenerated with the corrected reader
before modelling. See `../version4.36_l2_time_quality/README.md` for fixed-input
evidence and regression tests. The original raw collector data remains usable.

This is an isolated data-preparation probe for the separately running v4.31
paper collector. It does not change the collector, training data, PPO code or
models, and does not access the protected test set.

## What it builds

`experiments/orderbook_feature_probe.py` reads collector depth events through a
read-only SQLite connection, decompresses each raw Binance response and checks
its SHA-256 before use. It derives spread, top-1/5/20 quantity imbalance,
microprice displacement, and bid/ask depth notionals. Public BTCUSDT USDT-M
15-minute klines are fetched for the same dates. Each completed candle is joined
only to a book snapshot received at or before that candle's close decision time.
Books older than 45 seconds are marked stale; missing or stale books are never
forward-filled. Gaps in the candle sequence fail closed.

Forward 1/4/16/96-bar labels are price returns only. They are not net trade PnL,
do not include fees/fill simulation and cannot demonstrate profitability. No
model was fit in this probe.

## Initial snapshot

On 2026-10-02, the accepted output contains 293 hash-verified depth snapshots
and 7 completed 15-minute candles. All 7 candle decisions had a fresh prior
book. Mature price labels: 6 at 1 bar and 3 at 4 bars; none had matured at 16
or 96 bars. This is enough to verify acquisition, parsing and time alignment,
not enough observations to evaluate predictive value or train a model.

The collector's separate operational audit reported SQLite integrity `ok`,
valid source pins and saved state, and successful replay of 232 ticks at the
time of that audit. At the 2026-10-02 06:35 UTC status snapshot it remained
live with no current error, a 4-second-old usable quote, 96.46% observed-slot
coverage, and one recorded gap. It had 3 startup-lookback funding events, but
no new eligible funding event, decision, or completed paper trade. The capture
continues independently; those zeros are not performance evidence.

## Reproduce

From the project root:

```powershell
python experiments/orderbook_feature_probe.py --out versions/version4.35_orderbook_feature_probe/initial_capture.parquet
python -m unittest tests.test_orderbook_feature_probe -v
```

The parquet sidecar records input and output fingerprints, source hashes,
coverage counts and label maturity. Use a new output path for later snapshots
to preserve prior evidence. Once substantially more aligned data has accumulated,
the next analysis can compare fixed OHLCV and OHLCV-plus-L2 predictors on
chronological folds. It must retain transaction costs in any trade-level screen
and remain separate from the protected test set.

## Verification

- Eight focused order-book probe tests pass, including raw-payload tamper
  detection, feature calculations, no-future alignment, stale-book handling,
  kline gap rejection, closed-candle boundaries and immature-label handling.
- The orphaned gradient-attribution test was restored with a pure diagnostic
  helper module; its 3 tests pass. Full discovery now passes: 207 tests.
- Gradient attribution is a diagnostic utility only. It does not alter PPO
  training or establish a cause for negative returns.

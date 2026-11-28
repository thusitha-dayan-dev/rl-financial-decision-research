# version4.10: BTCUSDT USD-M Futures data migration

Main training now uses official Binance BTCUSDT USD-M perpetual Futures candles
instead of the previously identified Spot candles. A fresh model and fresh
normalization statistics are required. No full production run was launched.

## Data construction

- 81 archives: 80 monthly ZIPs January 2020–August 2026 plus December 31, 2019
  daily history. Each was verified against its published SHA-256 checksum.
- 233,856 raw 15-minute candles, 2019-12-31 00:00 through 2026-08-31 23:45 UTC,
  with zero duplicate timestamps or missing intervals.
- Raw data retains OHLC, base volume, quote volume, trade count and both taker-buy
  volume fields. Parsing rejects invalid timestamps, nonfinite values, invalid
  OHLC and buy volume exceeding total volume.
- Higher timeframes are aggregated only from complete groups. Existing indicators
  are rebuilt from Futures candles. The policy retains 60 market + 17 account
  features. Extra raw columns are saved for later controlled experiments.
- Higher-timeframe inputs become visible only after the candle closes, using
  backward joins. Feature-merge prefix invariance and close-time visibility passed.
- Five-minute features were already excluded from the policy; this builder does
  not download or manufacture unnecessary five-minute inputs.

Source and checksum format: [Binance public data repository](https://github.com/binance/binance-public-data).
Exact `data.binance.vision/data/futures/um/` URLs and hashes are recorded in
`download_manifest.json`. The build pins completed monthly history through August;
it does not include the partial September month.

## Splits

Inclusive UTC candle-close decision timestamps:

| Split | Rows | First decision | Last decision | Missing intervals |
|---|---:|---|---|---:|
| Train | 132,938 | 2020-01-27 00:00 | 2023-11-11 18:15 | 0 |
| Validation | 43,187 | 2023-12-13 00:30 | 2025-03-06 21:00 | 0 |
| Test | 49,140 | 2025-04-07 03:15 | 2026-09-01 00:00 | 0 |

Development/validation/test boundaries are preserved, with the test end extended
to include new history. Training starts later because Futures coverage and
indicator warm-up limit the earliest usable row. Each inter-split embargo excludes
3,000 bars. Market and training coverage both changed, so this is not a direct
controlled comparison against the previous Spot run.

All splits passed schema, hash and continuity checks. No policy performance
evaluation was run on the real validation/test splits during this migration.
Historical periods inspected in earlier investigations should not be described
as a pristine, never-inspected statistical holdout.

## Integration and verification

`config.py` selects version4.10 and its matching data directory. Before starting
workers, training requires a manifest matching the instrument, interval,
timestamp semantics, hashes and ordered feature schema. The instrument and
manifest hash also enter the saved model's training contract. Existing exact
model/normalizer pairing and resume checks remain active.

- 54 regression tests passed, including six new Futures pipeline tests.
- Production-entrypoint smoke training passed at 512 steps, saved a paired model
  and normalizer, and resumed the same run to 768 steps.
- Actual GRN/Time2Vec/recurrent policy: 77 observations, finite parameters.
- A 256-step evaluator check passed on training-derived fixtures, with frozen
  normalization statistics. Its return is not profitability evidence.
- Smoke files are isolated under `validation/smoke_*`. No production
  `models/version4.10` checkpoint was created. Full run budget remains 2M steps.

Local evidence: `dataset_manifest.json`, `download_manifest.json`, `tests.log`,
`smoke.log` and `validation/training_smoke.json`. Generated datasets, logs and
download caches are ignored by Git but retained on this machine.

## Limits and next action

The instrument mismatch is fixed; profitability remains unproven. Historical
funding and mark-price-based liquidation are not newly implemented here. The
existing funding default remains zero, so these results cannot yet establish
live Futures net performance.

Order-book inputs remain in the version4.9 limited-period experiment. Filling
unobserved years with zeros would not create genuine order-book history. Existing
fee/spread/slippage and reward settings remain unchanged for this candle baseline.

Run `python train_agent.py` from the project directory for fresh version4.10
training. Assess validation returns after costs and trade/action behavior, not
training reward alone. The unchanged 2M-step budget guarantees neither convergence
nor profit.

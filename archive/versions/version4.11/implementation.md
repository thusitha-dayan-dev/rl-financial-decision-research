# version4.11: Historical Futures funding cashflows

Historical BTCUSDT USD-M funding is now included in production training and
evaluation. The new default is version4.11, with fresh model/normalization state.
No full 2M-step production training run was started during this implementation.

## Data and provenance

The version4.10 candle datasets and chronological boundaries are retained, with
three execution-only columns added: `funding_event`, `funding_rate_event`, and
`funding_mark_price`. Market and account observations remain 60 + 17 = 77.

- 7,306 settlement records, January 1, 2020 through September 1, 2026 00:00 UTC.
- 80 monthly funding archives verified against published SHA-256 checksums.
  Funding API history was paginated and cross-checked against every archive rate
  and settlement slot. The final September 1 settlement comes from the API.
- 3,108 events include a positive settlement mark price in the funding API.
- For 4,198 older events whose API mark is empty, the builder uses the official
  one-minute **mark-price candle open** at the scheduled boundary. This is a
  price proxy, not an exact historical settlement mark and not a trade price.
- 46 checksum-verified monthly mark archives supplied these proxies. Eight days
  omitted from those monthly archives were recovered from checksum-verified daily
  archives. No missing price was silently carried forward or set to zero.
- Timestamp processing delays range up to 47 ms in this data. The simulator maps
  them to the preceding 15-minute boundary; the builder rejects delays of one
  minute or more and duplicate settlement slots. This is a documented candle-time
  approximation, not exchange matching-engine timestamp precision.

Official references: [funding history API](https://developers.binance.com/docs/derivatives/usds-margined-futures/market-data/rest-api/Get-Funding-Rate-History),
[Binance funding explanation](https://www.binance.com/en/support/faq/detail/360033525031),
and [public archive/checksum documentation](https://github.com/binance/binance-public-data).
Raw API responses are retained beside this report; exact archive URLs, hashes,
API request parameters and response hashes are in `dataset_manifest.json`.

| Split | Candle rows | Settlement rows |
|---|---:|---:|
| Train | 132,938 | 4,155 |
| Validation | 43,187 | 1,349 |
| Test | 49,140 | 1,536 |

Events in warm-up/embargo intervals are retained in the full event table but not
included in the split counts. A split/episode starts flat after its initial
boundary; an event on that initial row is not charged retroactively.

## Environment behavior

For each position eligible at settlement:

`funding cost = signed direction × BTC quantity × settlement mark × funding rate`

Positive rates charge longs and credit shorts; negative rates reverse the flow.
Quantity already reflects leverage, so the formula does not multiply by leverage
again. Cash balance and the position's funding ledger are updated once. Reward
then sees that cashflow through equity change; no extra funding penalty is added.
Realized trade P&L and the evaluator's funding totals include both debits and credits.

One environment transition now processes the next candle's protective exits,
then funding at its closing boundary, then liquidation/terminal settlement. The
next agent action occurs after that boundary's funding. Thus positions stopped
intrabar do not pay the later funding, and positions opened after a boundary do
not pay its past event. Intrabar exit-versus-funding ordering at an exact boundary
is a candle-simulation convention; finer event ordering requires finer data.

Sampling truncation preserves a surviving position with funding already reflected
in terminal observations. Actual data-end liquidation follows the final funding
event. Reset clears the settlement cursor. Non-event rows pay nothing; rates are
never forward-filled and the old rate-divided-by-32 synthetic path is not used in
production. Synthetic mode remains explicit for historical tests/experiments.

All settlement columns are removed before observation preprocessing, so future
realized funding rates and prices cannot leak to the policy. No predictive
funding-rate feature was added by this change.

## Validation

- 65 regression tests passed. Funding tests cover both directions/rate signs,
  mark-price notional, flat accounts, boundary entries, intrabar stops, random
  episode starts, terminal/capped episodes, idempotence, fees and slippage,
  realized-P&L and reward reconciliation, invalid data and observation leakage.
- Production refuses the old candle-only manifest before creating workers when
  historical mode is selected. Funding mode and settlement semantics enter the
  artifact contract; dataset hashes also change, preventing silent old-model resume.
- Full production-entrypoint smoke training: 512 steps, paired save, then resume
  the same run to 768 steps. Finite network parameters, 77 observations, and frozen
  evaluation statistics all passed. The 256-step evaluator fixture received net
  funding of approximately 0.71004 USDT, showing credits propagate to reporting.
- Smoke training and evaluation used only train-derived fixtures. Real validation
  and test policy performance was not evaluated during implementation.

Evidence: `tests.log`, `smoke.log`, `validation/training_smoke.json`,
`dataset_manifest.json` and the generated funding event parquet under
`data/processed/version4.11`. Smoke outputs are isolated under this report's
`validation` directory; `models/version4.11` remains available for the fresh run.

## Start the next run

From the project directory run `python train_agent.py`. The prepared local data
already includes funding; no additional fetch command is needed before training.
Keep `RESUME_FROM_CHECKPOINT=False` for this first version4.11 run. The configured
budget remains 2,000,000 steps. Use the same-version resume switch only if this run
is interrupted.

Funding makes the cost model closer to the target market; it does not establish
profitability. Remaining limitations include the historical mark proxies,
bar-resolution event ordering, existing liquidation approximation and the separate
limited-coverage order-book experiment.

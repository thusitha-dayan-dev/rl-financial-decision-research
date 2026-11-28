# Execution evidence collected with this experiment

## Fee-rate correction

The user reported maker 0.02% and taker 0.05% in this chat before any v4.18
fit/replay. This experiment therefore uses 0.0002 / 0.0005, compared with the
production configuration's 0.0001 / 0.0004. These are user-reported applicable
rates, not an independently authenticated Binance account lookup.

All native net labels and all 36 nested/outer models are regenerated under those
fees. Production config and pinned previous studies remain unchanged. Results
of newly fitted models must not be compared to earlier studies as a fee-only
causal effect: both target fees and fitted predictions changed.

This finding does not explain historical losses by excessive fees. The earlier
configured fees were LOWER than the rates supplied by the user. Funding and
spread/slippage assumptions remain unchanged for the entry-selection study.

## Public depth observations

Three GET requests for Binance BTCUSDT USDT-M depth, limit1000, returned HTTP200
on 2026-09-30 around 17:17 UTC. Raw responses and SHA256 hashes are preserved in
public_depth/. The local request-to-response duration was approximately
0.43-0.54 seconds. No order, account credential or authenticated request was used.

For a notional $2,400 (the $10,000 starting equity times 8% times leverage3),
the required size was about 0.02852 BTC. All three displayed books had sufficient
quantity at their best price for both directions. The observed full bid/ask
spread was $0.10; half-spread was approximately 0.005943 basis points, with no
additional displayed depth-walking impact at this size.

This is far below the simulator's fixed 5-bps base slippage plus its spread
formula at those three displayed snapshots. It is evidence that the simulator
parameter has NOT been calibrated from this short displayed-book observation.
It is NOT proof that the assumed slippage is wrong across historical periods,
volatile stop executions, latency, or adverse selection.

Exchange event timestamps were approximately 670-698ms AHEAD of the local receipt
clock. Therefore the two clocks are not verified as aligned; do not use their
differences as network latency or freshness measurements. The saved monotonic
request duration is a local elapsed-time measure only. Raw hash and VWAP
recomputation checks passed and are recorded in public_depth/verification.json.

No fill actually occurred. Three observations over about eleven seconds cannot
estimate historical fill-cost distributions, stop/gap tails, queue position,
maker-fill probability, cancellation risk or execution during other regimes.
The observed best-price quantities may change before an actual order arrives.
No production spread or slippage value was replaced using these samples.

## Official source context

Binance documents bid/ask price-quantity arrays and exchange timestamps on its
public depth endpoint. Those are displayed market data rather than this
strategy's achieved fills.
[Official depth documentation](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data#order-book)

Account-specific maker/taker commission lookup is a signed endpoint. The present
study uses the user's supplied values and does not request credentials.
[Official commission documentation](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/account#user-commission-rate-user_data)

Applicable future calibration needs sustained timestamped quotes/depth across
market regimes, synchronized clocks, relevant sizes and order types, and
defensible execution-delay/maker-fill assumptions or historical actual fills.
The requested preliminary evidence check is complete; achieved-fill and
historical execution calibration remain unestablished.

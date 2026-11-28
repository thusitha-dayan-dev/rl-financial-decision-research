# Execution assumptions and evidence limits

Checked official public documentation on 2026-09-30. No authenticated endpoint,
account credential, live order or account modification was used.

Binance exposes symbol-specific user maker/taker commission through the signed
`GET /fapi/v1/commissionRate` endpoint. Its documented example values are not
evidence of this user's fee tier or historical fees. The project's configured
taker 0.0004 and maker 0.0001 therefore remain assumptions for this audit, not
newly verified account rates.
[Official commission documentation](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/account#user-commission-rate-user_data)

The public `GET /fapi/v1/depth` response provides bid/ask price-quantity levels and
event/transaction timestamps. It could support observation of displayed depth;
it is not a record of this strategy's achieved fills or historical depth across
the TRAIN folds. RPI orders are excluded from that response according to the
current documentation.
[Official order-book documentation](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data#order-book)

Local historical bookDepth work in
`versions/version4.9/orderbook_experiment/report.md` explicitly describes
percentage-band aggregates, not exact best bid/ask queues or individual fill
paths. Its period also does not cover the entire TRAIN history. It cannot
calibrate the current 5-bps slippage assumption or maker execution at TP.

The simulator currently charges half of a spread defined as
`price * 0.0002 + known_ATR * 0.05` on relevant crossing fills, plus default
`price * 0.0005` slippage, with stop/gap multipliers. TP exits assume maker fills
without spread/slippage. These are simulator rules, not empirical estimates
validated by the present documentation check.

To call a lower-cost regime attainable requires timestamped executable bid/ask
depth matched to order sizes, latency, order type and adverse market conditions,
plus actual applicable fee rates and a defensible maker-fill model. A single
current snapshot or a documentation example cannot substitute for this evidence.

Accordingly, no_fees, no_crossing and no_execution_cost are deliberately
unattainable/uncalibrated sensitivity cases. Historical funding stays active.
Positive results there cannot pass the full-cost profitability screen or justify
changing production costs merely to improve a backtest.

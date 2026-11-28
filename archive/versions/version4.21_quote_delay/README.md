# v4.21 postcollection quote-delay analysis

Accepted run: `20261001T180613Z`. The earlier `20261001T180302Z` attempt is provisional and retained; use the accepted run after clock/recovery review corrections.

## Findings

Both collectors completed at 2026-10-01 23:09:22 Asia/Colombo. The scheduled 23:20 postanalysis was not evidenced by saved analysis artifacts when manually inspected at 23:24; the reason is not established. Postanalysis was then executed in this chat.

REST: 8,722 records verified; 8,616 depth attempts, 8,602 usable, 4 request errors and 10 flagged books. Coverage of scheduled 10-second slots is 99.5602%. The largest REST gap is about 171 seconds. USD600/2400/9600 had sufficient displayed depth in every usable REST sample.

WebSocket: 2,041,077 records verified, including 780,687 depth snapshots, 1,177,898 aggregate trades and 82,449 mark updates. The longer interruptions (~29 minutes and ~3 minutes) remain missing; nothing was backfilled. Streams ended within the original deadline.

For USD2400, REST immediate book-walk median cost was about 0.00597 bps per side (0.0000597%), before fees. This is displayed liquidity, not achieved execution. The 100ms stream gave the same ordinary median.

## Fixed delay study

First quote in each exchange-event second is selected before screening. BTC quantity stays 2400 / anchor mid, and the first future quote meeting each horizon is used. No interpolation, no reconnect/gap bridging, and no selection based on profitable direction.

82,454 candidate seconds; 76,865 eligible anchors after clock/freshness screening. 53,207 individual depth quotes failed that screen, with one detected wall-clock jump. Original receipt timestamps are not independently authenticated. All eligible anchors had sufficient immediate displayed depth.

| Requested delay | Retained pairs | Actual delay median | Buy p99 bps | Sell p99 bps | Worst buy bps | Worst sell bps |
|---|---:|---:|---:|---:|---:|---:|
| 250 ms | 75,715 | 306 ms | 1.048 | 1.017 | 5.586 | 11.558 |
| 500 ms | 75,145 | 516 ms | 1.343 | 1.326 | 6.660 | 11.340 |
| 1000 ms | 73,535 | 1032 ms | 1.909 | 1.871 | 9.372 | 10.376 |

All displayed costs above exclude fees and are signed relative to the anchor mid; favorable market movement can produce negative cost. These are separate buy/sell hypotheticals, not a captured round trip. At 1000ms the median actual delay is 1032ms due to discrete updates; nominal 250ms is usually about 306ms.

Local monotonic receipt-time sensitivity agrees broadly: 1000ms buy/sell p99 approximately 1.916/1.870 bps. Neither timeline measures the latency of an actual submitted order. Clock uncertainty and between-probe drift prevent that inference.

Tails are CONDITIONAL on freshness, same-connection continuity and no gaps above 300ms. At 1000ms 3,330 eligible anchors fail a horizon check (including 3,032 gaps); all reasons and unmet end horizons are retained in summary.json. Excluded congestion/volatile conditions may have worse costs. Overlapping horizons and observations are not independent statistical trials.

User-reported taker fee is 5 bps per executed side (0.05%), maker 2 bps (0.02%). Marketable orders use taker fees. Fee-inclusive median buy cost is about 5.006 bps per side. At 1000ms fee-inclusive buy p99 is about 6.910 bps. Maker queue position, adverse selection, partial fills, stop gaps and actual execution are unmeasured.

## Context and interpretation

Raw captured aggressive buy notional: $5,556,685,872.09; sell: $5,554,538,076.10. This small aggregate difference is not a trading signal. Missing intervals preclude a full-day volume claim.
Mark/index basis median: -4.128 bps; p99 -1.122 bps. minute_context.json preserves fixed exchange-minute context, with no predictive fitting or cross-stream trading claim.

The native environment has 5bps base slippage per side plus half of its 2bps base full spread and an ATR adjustment; stops/gaps can cost more. This is much larger than ordinary quotes during this particular day. It supports investigating sensitivity to crossing assumptions; it does not establish that all modeled stress costs are wrong. Fee costs remain economically material.

Prior v4.17 already showed that removing costs can change outcomes, while v4.18 with user fees selected HOLD in all TRAIN outer folds. Next bounded diagnostic: replay v4.18 frozen zero-threshold signals at crossing multipliers 0, 0.1, 0.25, 0.5, 1, keeping user fees/funding and matched shuffled controls. This is a sensitivity bound, not a fitted production replacement. See v4.22.

## Verification and limitations

Both databases passed SQLite quick_check and every saved raw payload SHA. REST book metrics and raw-derived clock samples reproduced; all WebSocket decoded metadata, row counts and trade-flow totals reproduced. Original source hashes, parent links, recovery source hashes, recovery backup hashes and deadlines verified. Input database/source fingerprints stayed unchanged during analysis. REST historical quality flags are reused, not independently rederived. Hashes demonstrate consistency of saved evidence, not external authentication of capture.

An independent code review identified raw-clock verification and backward-clock invalidation issues; both corrected before the accepted run, with regression tests. Clock changes across reconnects and between-probe drift remain limits. Training code/config and holdout datasets were not changed or evaluated. No profitability claim follows from this study.

Reproduce (creates a new preserved timestamped attempt): `python experiments/quote_delay_analysis.py`.

## Completion record

Accepted quote analysis and the justified fee-inclusive replay are complete.
Final full suite: 142 tests passed. See ../version4.22_fee_crossing/README.md
for all 60 replay conclusions. Original training recipes and holdout remain
unchanged. The completed collector heartbeat is paused; no duplicate collection
or training was launched.

# v4.32 funding robustness — completed

Accepted run: `20261002T050727Z`. This follows the frozen v4.30 funding study
while the separate v4.31 prospective paper collector keeps running.

## Decision

Keep the funding hypothesis as an unconfirmed, tail-sensitive research lead.
Do not promote it into PPO training or live trading on these results. There is
no newly demonstrated profit-restoring reward or accounting bug. This audit
reproduces the funding diagnostic's accounting; it is not a new full audit of
the original RL environment or evidence that every possible code bug is absent.

## Evidence

All 95 original trades and both cost cases reproduced; 950 independent scalar
checks cover gross, crossing, taker fees, funding and net cash accounting.

| Quantity | Crossing 1 bp per leg | Crossing 5 bps per leg |
|---|---:|---:|
| Mean net bps/trade | +17.377 | +9.366 |
| Median net bps/trade | -14.815 | -22.812 |
| Win rate | 46.32% | 44.21% |
| Profit factor | 1.152 | 1.079 |
| Sum net bps | +1650.851 | +889.733 |
| Sum without single largest winner | -112.726 | -865.133 |
| Sum without five largest winners | -4534.619 | -5253.237 |

Removing either March 2023 or June 2023 reverses the pooled sign at BOTH cost
assumptions. Removing either positive fold also reverses the pooled sign at
5 bps crossing. The two positive folds each turn negative when their own
largest winning trade is removed. These observations quantify concentration;
they do not mean winners could be identified or excluded in real time, or that
any tail-dependent strategy must be unprofitable.

Total gross price PnL is 2797.970 bps. Fees cost approximately 951.399 bps,
funding costs 5.440 bps, and crossing costs 190.280 / 951.399 bps. Thus the
positive result comes from directional price movement rather than net funding
receipts. Historical algebraic break-even crossing is 9.676 bps/leg, conditional
on the same trades, not a capacity estimate or prospective safety margin.

The existing timing comparison is unchanged: candidate above 90/100 saved
controls but below the 95th percentile. No significance or future profit
probability follows. All results reuse TRAIN and existing execution/mark-price
assumptions, including historical funding mark proxies where present. No
holdout confirmation or new market-regime generalization has been established.

## Collector observation during this work

The existing PID 42136 was left running without a source change or restart.
Four clock requests took 3.07–4.66 seconds, exceeding its frozen 2-second
quality limit. They were correctly rejected; normal subsecond responses and
usable quotes resumed automatically. This was a transient response-latency
episode, not evidence that the clock validation needs loosening. Accepted raw
evidence and state replay passed, including source pin validation.
The subsequent status snapshot recorded one gap, zero missed decisions, current
error null and usable quotes. The gap is retained as missing coverage.

## Next action

Complete the agreed 24-hour operational review of the collector: coverage,
reconnect gaps, quote freshness, settled funding timing, source integrity and
missed decision counts. It is useful even with zero candidate trades; it cannot
validate profitability of a rule that only produced 95 historical trades across
these scoring periods. Review time is 2026-10-03 approximately 10:12 Asia/Colombo.
The collector's existing code still has a 180-day enrollment horizon; there is
NO automatic 24-hour stop and this work did not change its pinned runtime.

Do not make waiting for candidate fills a prerequisite for future offline work.
Any next signal implementation should first specify its economic hypothesis,
baseline, costs, sample adequacy and stopping criterion. Repeated tests on this
same reused TRAIN cannot turn it into fresh confirmation. Retain the failed
promotion gate and unopened protected/September data.

## Verification

- Synthetic regression tests: 3 passed after the initial expected missing-module failure.
- Full suite: 192 tests passed.
- Saved ledger and metrics reproduced exactly; 950 scalar component checks.
- Four saved artifact hashes and nested source/data fingerprints verified.
- Collector audit: SQLite integrity OK, 234 raw records verified, 70 ticks
  replayed, state valid, source pins valid, zero positions at that snapshot.

Reproduce this completed diagnostic, without training or fetching:

```powershell
python experiments/funding_robustness.py verify --out versions/version4.32_funding_robustness/20261002T050727Z
```

Detailed results: `20261002T050727Z/report.md`, `results.json`, `trades.parquet`.

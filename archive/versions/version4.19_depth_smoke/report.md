# BTCUSDT displayed-depth recorder summary

State: complete; final: True. Start 2026-09-30T17:38:03.799190+00:00; deadline 2026-09-30T17:39:03.799190+00:00.
Usable books 12 / attempts 12; scheduled-slot coverage 100.00%.
Largest gap including edges: 5.0s.
At least one sampled >=5bps move: False. This does not prove stress coverage.

| Notional USD | Buy crossing p50 bps | Buy p99 bps | Sell p99 bps | Unavailable books |
|---|---:|---:|---:|---:|
| 2400 | 0.005955539531271968 | 0.005959321936766954 | 0.005959321936766954 | 0 |
| 600 | 0.005955539531271968 | 0.005959321936766954 | 0.005959321936766954 | 0 |
| 9600 | 0.005955539531271968 | 0.005959321936766954 | 0.005959321936766954 | 0 |

Raw compressed observations and hashes remain in observations.sqlite.
Costs are displayed half-spread plus book-walking impact; no fees, latency,
adverse selection, queue, maker-fill or stop/gap execution model is included.
24h is a pilot, not historical fill calibration. 10s sampling misses intrainterval
extremes. Clock offsets are estimates with RTT bounds, not OS synchronization.
Do not lower production costs or start training on these figures alone.

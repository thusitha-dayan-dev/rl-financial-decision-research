# BTCUSDT displayed-depth recorder summary

State: complete; final: True. Start 2026-09-30T17:39:22.868172+00:00; deadline 2026-10-01T17:39:22.868172+00:00.
Usable books 8602 / attempts 8616; scheduled-slot coverage 99.56%.
Largest gap including edges: 171.2s.
At least one sampled >=5bps move: True. This does not prove stress coverage.

| Notional USD | Buy crossing p50 bps | Buy p99 bps | Sell p99 bps | Unavailable books |
|---|---:|---:|---:|---:|
| 2400 | 0.005970430844548535 | 0.006001760579199403 | 0.006002655046757598 | 0 |
| 600 | 0.005970427279948344 | 0.006001006535447736 | 0.006001489568313872 | 0 |
| 9600 | 0.005970580561689577 | 0.01862158805679637 | 0.018091232079531044 | 0 |

Raw compressed observations and hashes remain in observations.sqlite.
Costs are displayed half-spread plus book-walking impact; no fees, latency,
adverse selection, queue, maker-fill or stop/gap execution model is included.
24h is a pilot, not historical fill calibration. 10s sampling misses intrainterval
extremes. Clock offsets are estimates with RTT bounds, not OS synchronization.
Do not lower production costs or start training on these figures alone.

# v4.19: bounded public depth collection

Started 2026-09-30 23:09:22 Asia/Colombo; stops 2026-10-01 23:09:22.
PID at launch: 6968. Next completion check: October 1, 23:20 Asia/Colombo.

## Current operation

One hidden Python worker requests Binance BTCUSDT USDT-M displayed depth every
10 seconds for 24 hours. No credentials, orders, model training, GPU or production
fee changes. Keep the computer awake and connected; display off is fine. No OS
power settings were changed. OS sleep/reboot/network outage creates recorded gaps;
there is no reboot service. No cooling pause is applied to this lightweight task.

From D:\Project\Final-ml:

```powershell
python experiments/depth_recorder.py status
```

Live read-only terminal viewer (separate from recorder; closing it is safe):

```powershell
powershell.exe -NoProfile -File experiments/watch_depth_recorder.ps1
```

Viewer opened on request, initial viewer PID 48424. Refreshes local status every
2 seconds; does not request market data or restart the worker. Ordinary network
errors are logged and retry with exponential waits capped at 60 seconds (request
timeouts also add time). Reconnection resumes collection while the original
deadline has not passed. Rate-limit Retry-After may be longer; HTTP blocks and
fatal errors need review. Missing snapshots cannot be recovered and do not extend
the deadline. Reboot/process termination needs manual resume. An isolated fake
network failure test verified degraded -> running recovery, four valid books
after reconnection, one retained error and the unchanged deadline; the real
network and collector were not interrupted. All pinned sources remain unchanged.

If the worker has exited before its original deadline, resume with:

```powershell
python experiments/depth_recorder.py run
```

The original deadline and saved observations remain; simultaneous runs are refused.
Do not edit the pinned recorder, metrics, tests or plan while the run is in progress.
After completion (automatic summary normally generated):

```powershell
python experiments/depth_recorder.py analyze
```

## Verification at launch

Full suite: 124 tests passed. Separate 60-second live smoke: 12 unique usable books,
100% scheduled coverage, no errors, all 17 stored lifecycle/clock/depth records
hash verified and depth metrics reproduced. A second live worker was refused by
the OS lock. Completed rerun did not fetch more observations. Fake-clock tests
confirmed retry waits do not extend deadline; an interrupted/resumed lifecycle
preserved the original deadline and never fetched after it. Source/runtime hashes
are pinned in manifest.json. Independent reviewer was unavailable following its
prior usage-limit failure; no independent-review approval is claimed.

## Decision after collection

First verify coverage, gaps, timestamps, clock bounds, raw hashes and reproduced
metrics. Compare half-spread and book-walking costs at $600/$2400/$9600, percentiles,
and sampled-move bins. Full data remain compressed in observations.sqlite.

24h is an initial feasibility/ordinary-liquidity sample. Small BTC candle movements
do not mean constant spread/liquidity. A quiet day cannot establish stressed costs;
even observing a 5bps sampled move is not proof of broad regime coverage. Ten-second
sampling misses intrainterval extremes. Displayed-book costs exclude fees, latency,
adverse selection, queue priority, maker fills and stop/gap execution. They cannot
establish historical fills or justify lowering production costs by themselves.

Prior v4.18 negative net-edge/selector HOLD findings remain unchanged. The next
question is execution-assumption realism, not another blind PPO or threshold sweep.
The heartbeat will analyze after the deadline and pause. It will not automatically
extend collection, alter production costs, touch held-out sets or launch training.

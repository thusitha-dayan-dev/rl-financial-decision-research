# v4.20: concurrent microstructure evidence

Started 2026-09-30 23:42 Asia/Colombo (PID48448). Ends at the original v4.19
deadline 2026-10-01 23:09:22. This is about23h27m, NOT a separate full24h run.
One hidden worker, two public WebSocket connections. No credentials, orders,
training, GPU, fee changes, validation/test access or production dataset changes.

## Purpose

- BTCUSDT depth20@100ms: top20 bid/ask levels, including best quotes, to examine
  changes missed by10s snapshots and displayed cost sensitivity to quote delays.
- BTCUSDT aggTrade: observed trades, prices, quantities and taker direction;
  buyer-maker true means aggressive seller. Preserve raw fields/aggregate IDs.
- BTCUSDT markPrice@1s: mark/index basis and indicated funding context; the
  indicated rate is not a realized/historical funding payment.

These are received public observations, not achieved fills or evidence of a
profitable predictive model. Existing historical candles/funding do not require
another overnight duplicate collection. Liquidation completeness, private account
fills and exact one-way latency are outside this experiment.

## Operation

From D:\Project\Final-ml:

```powershell
python experiments/microstructure_recorder.py status
powershell.exe -NoProfile -File experiments/watch_depth_recorder.ps1
```

The combined viewer reads both collectors; closing it stops neither worker.
Keep PC awake and connected. Network errors reconnect automatically with bounded
backoff (server Retry-After can be longer). Gaps remain; no automatic backfill or
deadline extension. HTTP blocks/protocol/storage errors stop for inspection.
After a killed process, unchanged-source resume before the original deadline:

```powershell
python experiments/collector_status_recovery.py
```

A recorded failed state requires inspection rather than blind rerun. A completed
rerun only verifies/analyzes. OS locks prevent duplicate workers per directory.
Raw events use compressed SHA256-checked SQLite WAL with transaction flush at
least every1s or1000events; abrupt termination can lose an uncommitted batch
(roughly1s under normal load). Slow disk/event-loop scheduling can enlarge this.
Stops at4GiB data or under1GiB free disk. No silent sampling/drop policy.

## Windows status-file incident and recovery

At 2026-09-30 23:56 SL, the fast collector stopped with WinError5 while Python
atomically replaced status.json. The connection status had still shown both
feeds connected; traceback locates the failure at os.replace, not Binance.
A Windows file handle opened without FILE_SHARE_DELETE reproduces this exact
PermissionError, consistent with a concurrent live viewer read. The original
locking handle was not logged, so viewer attribution is a strong hypothesis,
not certain proof. 18,183 pre-recovery event records passed raw SHA256 checks.
An SQLite online backup and the old status/logs are preserved in
recovery_20261001_status_lock/. The gap runs from the last old received messages
around 18:26:53 UTC to restart near 18:55:49 UTC; no backfill is possible.

Fast collection resumed under PID46900 with the identical original deadline
and fingerprinted original code; only that process injects a bounded two-second
retry for atomic status writes. The live viewer's REST panel now reads the
SQLite WAL read-only, avoiding a handle on the REST status.json. The REST
collector (PID6968) was never stopped. Any cross-restart horizon comparison
must exclude the WebSocket outage and reconnect boundary.

Later, on October1 around08:49 SL, both worker processes were absent following a
user-reported app update. Verified recovery resumed REST under PID4804 and fast
streams under PID43820, with receipt gaps of166.695s and172.848s respectively.
Both now use collector_status_recovery.py (REST adds --depth). See each directory's
restart_report_20261001.json. The original deadline still applies. Earlier PID and
"never stopped" statements above describe only the first status-lock incident.

REST status is now read through experiments/depth_live_status.py from a SQLite
read-only connection instead of repeatedly opening the atomically replaced JSON
file. After this change, both workers continued refreshing status with no new
errors. The full project suite passes133 tests, including the bounded writer
retry cases; the live viewer refresh and SQLite reader were exercised directly.

## Verification and scheduled analysis

131 tests passed, including simulated network disconnect/reconnect, deadline
cancellation, fatal sibling cancellation, trade direction, invalid schemas,
duplicate filtering, raw corruption and immutable deadline/recipe. Separate60s
smoke saved563 depth updates,853 aggregate trades and59 mark updates, zero invalid
records/reconnects. All1481 records hash verified; market metadata reproduced.
Live duplicate launch refused. Completed rerun added no events. Smoke worker
used about45MB RAM and0.66CPU-seconds over about59seconds (not a future guarantee).
v4.19 pinned sources remain unchanged. Full details in launch_verification.json.
Independent reviewer remained unavailable following a previous quota failure;
no independent review approval is claimed.

The existing October1 23:20 Asia/Colombo heartbeat now covers BOTH collectors.
After completion the collector automatically writes integrity/coverage/flow
summary.json; manual verification:

```powershell
python experiments/microstructure_recorder.py analyze
```

The detailed delayed-crossing comparison is a post-collection task, not yet a
completed finding. Predeclared250/500/1000ms horizons, USD2400, overlapping valid
time only; exclude reconnect boundaries, stale quotes and gaps. Retain unavailable
depth/unmet horizons instead of extrapolating. Use parent clock calibration and
uncertainty. Quantify trade-flow and mark/index context descriptively. Do not choose
favorable latency or lower production costs solely from these displayed books.

Partial depth IDs are not contiguous and are not diff-book sequence validation.
ID jumps (also normal for millisecond mark timestamps) are diagnostic counts,
not missing trade volume. Message-second occupancy is NOT completeness: trades
need not occur every second. Reconnect sessions, arrival gaps and clock issues
must be considered before joining streams or computing horizon statistics.

Official routing documentation:
https://developers.binance.com/en/docs/products/derivatives-trading-usds-futures/websocket-market-streams/Important-WebSocket-Change-Notice
https://developers.binance.com/en/docs/products/derivatives-trading-usds-futures/websocket-market-streams/Connect

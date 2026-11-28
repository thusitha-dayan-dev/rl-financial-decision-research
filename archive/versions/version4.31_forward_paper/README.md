# v4.31 prospective funding paper observation

This is the user-authorized prospective observation of the frozen v4.30 funding
rule. It does NOT reverse the failed historical gate, consume protected test
data, send exchange orders or train a model. No API key is needed or read.

## Running and viewing

Detailed visible terminal dashboard (added on user request, collector unchanged):

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File experiments/watch_paper_funding.ps1
```

Or `python experiments/paper_dashboard.py`; use `--once` for one snapshot.
It shows connection/process freshness, historical versus current errors, raw
record counts, storage, coverage, bid/ask/spread, funding thresholds and events,
signals/missed entries, pending/open positions, indicative close-now PnL, final
cost-scenario PnL and controls. Quotes/PnL are explicitly simulated. The24h
operational review is separate from the configured180-day enrollment deadline;
the dashboard does not stop or reschedule collection. Coverage includes the
current incomplete30-second slot, so short-lived dips between polls are expected.
All SQLite reads use read-only/query-only mode with short consistent snapshots.
Closing the terminal stops only the viewer. Original pinned collector files
were not edited. Full suite after dashboard addition:189 tests passed.

From `D:\Project\Final-ml`:

```powershell
python experiments/paper_funding.py status
python experiments/paper_funding.py watch
```

`watch` is a read-only terminal dashboard, refreshed every15 seconds. Ctrl+C
closes the viewer without stopping the separately running recorder. A running
process alone is not health: check quote_usable, current_error, last success
age and coverage. No signals yet is a normal outcome, not a failed training run.

Resume after PC/process shutdown using:

```powershell
python -u experiments/paper_funding.py run
```

Same directory resumes the original180-day window and state; it does not reset
the observation clock. A single-process lock rejects duplicate instances. Do
not edit pinned sources or the protocol during collection: changes fail closed.
Network interruption retries automatically while the process remains alive.
Windows reboot does NOT auto-start this program. Sleep suspends collection;
keep the machine awake and connected for continuous evidence. Screen off is
fine. Windows power/startup settings were not changed.

The initial launch is a hidden background Python process with launch details in
`launch.json`. Logs are `run.stdout.log` and `run.stderr.log` in this folder.
Use the resume command if the PID is gone; PID alone can be reused by the OS,
so the dashboard also checks freshness. A stale snapshot is not live progress.

## Fixed rule and simulations

BTCUSDT USDT-M: LONG after settled funding below-0.000023535, SHORT above
0.000603555, strict. Observe the settlement15minutes later, enter another15min
later, hold24h. Only new settlements after inception can initiate entries.
Historical lookback on first startup exists solely for funding ledger support.

Paper size is2400USD at entry midpoint, converted to a fixed BTC quantity.
Walk actual displayed20-level depth for both entry and exit, with0/1/5bps extra
adverse slippage and0.05% taker fee each leg. Report historical funding cashflows
at actual fundingTime, with no same-event capture and no invented mark prices.
These are displayed-book simulated fills, not actual achieved execution. Extra
slippage here is in addition to spread/depth; it is not identical to the old
fixed-midpoint historical crossing model. No compounding, leverage or stops.

Same-schedule always-LONG and reverse controls are retained. An independent
fixed-time LONG baseline enters at00:30UTC on even epoch-days, holds24h, with
identical size/cost rules. Its number of trades and exposure differ, so this
is a calendar-time comparison, not matched-count randomization.

## Missed data and recovery

Missed entries are skipped and logged; no retrospective quote is invented.
An open position whose exit was missed closes at the next usable observed book
and is flagged late, with its actual delayed outcome retained separately from
timely outcomes. Funding outcomes finalize only after a complete API history
fetch through15minutes after exit. Unexplained funding gaps>8h flag integrity.
An exchange correction to an already stored funding event is a visible failure
requiring audit, not a silent overwrite. Invalid/uncertain clocks or stale books
cannot produce fills. HTTP errors retain raw evidence and retry with backoff.

SQLite WAL/FULL atomically commits raw observations and state. Each accepted
tick stores enough input to reproduce the entire state machine, including
quotes, decisions, positions, gaps and outcomes. Audit a snapshot with:

```powershell
python experiments/paper_funding.py audit
```

Audit uses a consistent database read transaction, checks raw hashes and source
pins, replays every tick, and reconciles completed paper cash ledgers. For a
months-long database a full audit takes longer; `status` is the lightweight view.
The runner caps database/WAL at2GB and stops visibly below2GB free disk.

## Observation and interpretation

Enrollment is180calendar days from server-time inception; existing positions
then drain and finalize. Exact start/end are in `live/manifest.json`. Do not
expect a reliable answer in24h or even30days. The historical rule traded95times
across roughly21months; the future frequency can differ, so180days may still
produce too few observations. No automatic extension or relaxed thresholds.

The frozen `protocol.md` defines at least50valid candidate trades, at least10
in each fixed90-day half, >=95% observation-slot coverage, <=5% missed eligible
signals and baseline count/integrity requirements. Only then compare net in
each half under both extra-cost scenarios and the independent LONG baseline.
Too few trades or inadequate coverage is INCONCLUSIVE. A passed observational
screen would justify further confirmation, not automatic deployment or a
profitability guarantee. Report all-observed and timely-valid outcomes together.
Interim operational checks must not be used to tune the rule on future results.

## Verification at setup

Full suite186 tests passed. Twelve paper-specific tests cover frozen strict
thresholds, scheduling, duplicate prevention, restart persistence, missing
quotes, missed entries, delayed exits, fixed quantity, long/short funding,
funding ownership, depth/clock validation, raw evidence tampering, read-only
process detection and an inconclusive assessment with insufficient data.

Separate60-second live smoke runs in `smoke_01` exercise network acquisition and
resume, with fresh depth and database/state replay checks. Smoke evidence is
not included in `live`. No real market trade lifecycle was forced for testing;
entry/exit/funding edge cases use deterministic fixtures. Setup has self-review,
tests and reproducibility checks, not an independent agent review.

This low-duty polling process is not a GPU training run. Training's existing
five-hour/20-minute cooling policy is unchanged; artificial cooling gaps are
not inserted in prospective observation. No recurring assistant heartbeat or
frequent model polling was added: the local Python process does the work.

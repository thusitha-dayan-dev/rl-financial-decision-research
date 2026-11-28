# v4.31 prospective funding paper observation

User approved forward paper testing of frozen v4.30 funding thresholds. This
is a NEW prospective observational protocol after an unsuccessful historical
screen, not a retroactive pass of v4.30 or access to its gated September window.
No exchange orders, account credentials, model training or historical test use.

## Frozen signal and clock

BTCUSDT Binance USDT-M perpetual, public REST only. Lower=-0.000023535 and
upper=0.000603555, strict tails, LONG below lower and SHORT above upper. Events
settled before run inception cannot initiate positions. Use actual fundingTime
for cashflow ownership; floor to15min only for scheduling if delay<60s. Decision
at scheduled settlement+15min; intended entry at settlement+30min; exit24h after
intended entry. No forward-filled signals or future funding observations.
Funding event must actually have arrived before decision. Poll nominally20s;
allow60s lateness for decisions/entries/exits, log actual times and slippage.

Use server clock, require time request RTT<=2s and no local clock jump>100ms.
Require depth E/T sensible, event age<=3s with clock uncertainty<=1s, RTT<=2s,
sorted positive uncrossed levels and enough displayed size. Record raw public
responses, wall receipt/RTT, exchange times and hashes. No stale quote is a fill.
Book snapshots every successful tick, supporting quotes at decision and fills.

## Paper accounting

Simulated quantity=2400 USD / entry midpoint, constant raw-entry notional.
At entry/exit walk displayed20-level depth for that fixed BTC quantity; both
sides recorded. Record bid/ask, midpoint, VWAP, spread, quote age and timing.
Primary paper result uses observed-depth VWAP plus1bp adverse extra slippage
per leg; stress plus5bps. This is extra to observed spread/depth, not the earlier
fixed midpoint crossing assumptions. Also report zero-extra observed-book proxy.
All fees0.05% on executed notional. Funding=sum(side*quantity*rate*mark) for
actual entry observation time<actual fundingTime<=actual exit observation time.
Require positive API mark, no silent proxy; raw history is retained. Report
USD cash accounting and net bps on2400, no compounding, leverage or liquidation.
Displayed-book simulation is not an achieved fill or evidence of order priority.

One candidate position or pending entry at a time. Same-schedule always-LONG
and reverse controls use the same quantity and quotes, with own direction fees/
funding. Independent LONG timing baseline: every second UTC calendar day,
epoch-day parity even, at00:30 UTC entry,24h holding. Max one baseline position.
This fixed baseline differs in exposure: report trade counts/exposure alongside
net per calendar day; never call it a matched-count timing null.

## Resilience and integrity

Single process lock; SQLite WAL/FULL stores raw events and complete state in
one transaction per successful tick. Duplicate funding IDs checked for changes;
idempotent decision/entry/exit logic survives restarts. Code/protocol/calibration
hashes frozen before first prospective tick; changed code must not append.
Network failures get bounded backoff and Retry-After compliance; later success
clears current error while retaining historical errors. Gaps>90s are explicit.
Missed decisions/entries are never backfilled. For an open position with a missed
exit, close at the next usable observed quote, flag late and exclude from valid
timely summary; always retain its actual delayed-close outcome separately.
Missing funding intervals>8h flag outcome funding integrity (no invented zero).
Finalize closed PnL only after a successful complete history fetch through at
least15min after exit; reported API history is an assumption, not proof of no
later exchange correction. Malformed/revised funding causes a visible failure.
Backfilled settlements repair cashflows but never retrospective entries.

Check resource use, cap database+WAL at2GB and free disk floor2GB; failure is
visible, preserves state. Source changes/config drift fail closed. Low-duty
public polling is not a GPU/CPU training run; do not insert training cooling
pauses that create20-minute observation holes. Existing training cooling remains
unchanged. No Windows sleep settings, startup tasks or scheduled reboot changes.
Network reconnect is automatic while running; after process/PC shutdown run the
same command to resume. OS reboot does not automatically restart this program.

## Duration and prospective decision criteria

Fixed180-day enrollment from recorded server-time inception; permit exits of
existing positions and funding settlement finalization after enrollment. No
new entry at/after end. Stop after all enrolled positions are closed/finalized.
Operational30/90-day checks may report coverage only; no tuning based on interim
PnL. Protocol-level assessment at180days plus drain: at least50 valid candidate
trades and at least10 in EACH fixed90-day half, >=95% observed30s slots, <=5%
eligible signals missed, no unresolved accounting/data errors. Missingness can
bias outcomes, so both all-observed and timely-only outcomes must be reported.
Insufficient count/coverage => INCONCLUSIVE, not automatic extension or failure.

Candidate positive net in each fixed half under both extra-slippage scenarios,
positive pooled net and net/calendar-day above independent LONG baseline at both
costs, provided baseline has>=20 valid trades in each half. Same-time LONG/reverse
are descriptive and may degenerate with one-sided signals. All results and
costs reported; no favorable-side selection. Criteria support only further
confirmation, never automatic deployment or profitability guarantee. Protocol
screening is conservative, not a universal requirement for profitable trading.

## Deliverables/verification

Core deterministic state machine + public-data runner + tests + read-only
status/watch. Synthetic time-sequence tests cover missed entry, stale data,
restart idempotence, pending overlap, both directions/fees/funding, delayed exit,
funding finalization, frozen thresholds and baseline timing. Full test suite.
Separate60s live smoke directory, raw-data/DB validation, then start production
paper observation hidden with stdout/stderr logs. Smoke is not added to primary
evidence. Preserve all earlier artifacts. Final report must state launch health,
paths, resume/status commands and whether any real signal was observed.

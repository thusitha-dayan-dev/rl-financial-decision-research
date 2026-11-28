# v4.30 settled-funding extremes: fixed hypothesis and confirmation gate

User authorized a distinct signal hypothesis and reserved-data confirmation.
This bounded extension uses existing cost replay, with no production changes.
Earlier price/volume rules failed stability screens. Funding settlement data
currently exist as cashflows but are excluded from market observation features.

Hypothesis: unusually positive settled funding can indicate crowded long
positions, and unusually negative funding crowded shorts; trading against the
crowded side may capture an unwind plus subsequent funding receipts. This is
unproven. The opposite may occur during persistent trends. BIS Crypto Carry
(https://www.bis.org/publications/working-paper-1087-crypto-carry) motivates
studying derivative demand/carry, not this exact perpetual contrarian rule or
its profitability. This is not hedged spot/futures cash-and-carry arbitrage.

## Data and frozen rule

Use only pinned v4.11 TRAIN and the existing3 outer fold boundaries. Calibration
uses funding events strictly before the first fold start73133. No price outcome
enters calibration. Lower threshold=min(0, event-rate10th percentile); upper
threshold=max(0.0001, event-rate90th percentile). NumPy linear quantiles. Strict
rate<lower gives LONG, rate>upper gives SHORT, otherwise HOLD. No quantile,
threshold, direction or holding-period search. One primary contrarian recipe.

Observe only a completed settlement: an event at index e generates a possible
decision at e+1 (15 minutes later), with fill at e+2. No signals between those
event decisions, no predicted upcoming funding and no same-settlement capture.
Dataset event times may have been floored by under60 seconds, which is covered
by this15-minute observation delay. Inactive rows must have zero rate; event
flags must be binary. Future funding enters realized costs only, never signals.

Hold96bars (24h) after entry. Existing pending/open trade exclusion and fold
boundary handling apply. Same 5bps taker fee/leg, historical funding, hypothetical
1bp/5bps adverse crossing per side, fixed raw-entry notional, no leverage,
compounding or guaranteed fills. Some historical funding marks are dataset
proxies, as documented in v4.11; do not call all marks exact exchange fills.

Same-schedule controls: reverse (funding-direction momentum), always long,
always short, cash,100 paired-count direction permutations. Opposite direction
is a control, not a second candidate to promote if primary fails. Report all.

## Gate and reserved confirmation

TRAIN gate: for BOTH costs, primary positive in EACH of3 folds with >=20 trades
per fold, and aggregate net above always-long, always-short, reverse, cash and
95th percentile of100 matched direction permutations. Descriptive screen only;
TRAIN has been reused and permutation exchangeability is not established.

Calibration values and source/data hashes saved before outcomes. Exact signal
and schedule saved before payoff. Freeze a confirmation plan now: a separately
downloaded BTCUSDT USDT-M interval 2026-09-02 00:00 UTC through2026-09-28 23:45 UTC
(completed-close decision timestamps). This is after the protected test endpoint
2026-09-01 and before the inspected live collection. It is not loaded in this
stage. Re-audit local provenance before any fetch/evaluation to verify this
window was not already used for strategy selection. Do not call it prospectively
collected data: it is a newly held-back historical interval, conditional on that
provenance audit. Verify price/funding archives and instrument before evaluation.

Only if the TRAIN gate passes may the frozen candidate advance to that separate
confirmation stage. That stage must preserve these numeric calibrated thresholds,
fees/delay/holding and exact rule, require at least20 completed trades total and
positive net at both costs, plus positive net in each half of the reserved period
with at least5 trades per half. Insufficient observations means inconclusive,
not relaxed criteria. A single short interval cannot establish long-term edge.
The old protected test and reused validation remain untouched regardless.

If TRAIN fails, do not open confirmation, flip direction or relax thresholds;
save the failed hypothesis and gated confirmation plan. No new PPO run or
automatic further strategy search. User approval covers this bounded sequence;
it does not turn a failed TRAIN screen into a reason to consume the final test.

## Verification

Test signed/strict thresholds, exclusion of inactive funding rows, calibration
future-independence, one-bar publication delay, future event independence and
confirmation gate fails closed for incomplete/missing scenarios. Reuse tested
schedule/cost helpers; full suite before run. Pin parent fingerprints and new
source/protocol/tests. Reproduce thresholds, signals, schedules, every control,
cashflow, screen and decision from artifacts in a fresh verify. Direct scalar
cash accounting verifies a bounded sample independently. Save complete status,
results/report and hashes. Cooling5h/20m remains applicable if needed.

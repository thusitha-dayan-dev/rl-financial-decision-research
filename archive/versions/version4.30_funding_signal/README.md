# v4.30 settled-funding candidate — completed, unconfirmed lead

Primary accepted run: `20261002T042209Z`, 2026-10-02 Asia/Colombo.
Supplemental timing audit: `timing_20261002T042209Z`.
Both implemented, run and freshly verified. No model was trained or deployed.

## Conclusion

This distinct funding hypothesis produces a positive pooled result at BOTH
crossing assumptions and beats the median matched timing control in each fold.
That is an exploratory lead worth retaining. It does not satisfy the frozen
promotion gate: the first fold loses, the original direction controls are
degenerate, and even the supplemental timing result remains below the95th
percentile of its descriptive controls. No reserved confirmation data were
opened, no threshold was changed and no new PPO job was launched.

Requiring every fold to be positive is our conservative prespecified screening
choice, not a mathematical law that any profitable strategy must obey. Failure
does not prove that the population expected return is nonpositive. Conversely,
positive pooled PnL on95 selected historical trades does not establish it is
positive. Keep the hypothesis as unconfirmed, not as a validated trading model.

## Primary result

Fixed rule: after a settled funding event outside calibrated tails, go against
its sign. Publication delay is15minutes, then an additional15-minute simulated
entry delay; hold24hours. No capture of the already-completed funding payment.
Lower/upper thresholds use only2286 events before the first scoring fold:

- Lower: -0.000023535 decimal rate = -0.23535bps.
- Upper: +0.000603555 decimal rate = +6.03555bps.
- First scoring start index73133; no future outcomes used to set thresholds.

Mean net bps per fixed-notional trade, after5bps taker fee each leg and funding:

| Fold | Trades | Long / short | 1bp crossing/side | 5bps crossing/side |
|---|---:|---|---:|---:|
| 1 | 48 | 48 / 0 | -22.4945 | -30.4903 |
| 2 | 25 | 25 / 0 | +62.3308 | +54.3010 |
| 3 | 22 | 22 / 0 | +53.2872 | +45.2609 |
| Pooled | 95 | 95 / 0 | +17.3774 | +9.3656 |

These are not portfolio returns; prices/crossing are hypothetical fills and
there is no leverage, compounding or intratrade risk policy in this diagnostic.
Pooled constant-notional net sums are+1650.8513 and+889.7327bps respectively.
Do not rank these means directly against the370 breakout trades: populations,
entry schedules and exposure differ.

Mean funding paid is -0.1231 / +0.0914 / +0.4120bps per trade across folds.
Positive values are payments, negative values receipts. The positive later
folds therefore mainly come from price moves, not collecting large funding
payments. The rule is directional exposure, not hedged cash-and-carry.

## Why all entries were LONG

No scoring settlement exceeded the upper calibration threshold. Maximum rates
were0.0001,0.00045847,0.00020027 across the three folds, all below0.000603555.
Eligible negative-funding LONG signals before busy filtering numbered101,39,33;
SHORT signals numbered0 in every fold. This explains the one-sided result.
The threshold calibrated in earlier history did not identify positive funding
extremes in these later periods; it was not loosened after this observation.

Always-LONG at the same selected times and direction-count-preserving shuffles
are identical to the candidate by construction. Thus they cannot separate a
negative-funding timing effect from generic LONG exposure at those times. The
original gate is preserved, but that degenerate comparison is not interpreted
as evidence against a timing signal.

## Supplemental entry-timing diagnostic

The degeneracy motivated a separately documented POST-RESULT diagnostic. It is
not an originally preregistered or held-out confirmation. Each of100 controls
per fold has the same number of trades, UTC decision-hour counts, LONG direction,
24h holding, nonoverlap and costs, with different eligible settlement times.
Sequential constrained sampling is reproducible but not uniform over all legal
schedules and does not supply an exchangeable null or formal p-value.

At1bp crossing, mean bps/trade:

| Scope | Candidate | Timing-control median | Timing-control95th percentile | Fraction below candidate |
|---|---:|---:|---:|---:|
| Fold1 | -22.4945 | -49.3714 | +49.7897 | 69/100 |
| Fold2 | +62.3308 | +17.5689 | +100.8850 | 86/100 |
| Fold3 | +53.2872 | -2.7420 | +75.1332 | 93/100 |
| Aggregate | +17.3774 | -19.3377 | +28.4980 | 90/100 |

At5bps crossing, aggregate candidate is+9.3656 versus placebo median-27.3353
and95th percentile+20.4812. Fraction below remains90/100. This is suggestive of
entry selection value in this reused sample, but remains compatible with wide
variation in alternative schedules.90/100 is NOT a90% probability of future
profit, a confidence level or a statistical significance claim. All individual
control sums and schedules are saved, including unfavorable comparisons.

## Confirmation status and data audit

The dataset manifest reports TRAIN2020-01-27..2023-11-11, validation2023-12-13..
2025-03-06 and protected test2025-04-07..2026-09-01. Earlier learning/entropy/
critic reports explicitly used validation; it cannot be called untouched now.
Only manifest metadata and prior reports were read in that audit, not protected
validation/test performance or rows.

A gated confirmation plan was frozen for separately obtained BTCUSDT USDT-M
completed-close data2026-09-02..2026-09-28, after the protected test and before
the inspected live recording. That window is NOT downloaded or evaluated.
Its prior-use provenance must be audited before any future evaluation; we have
not certified that window as unseen merely from its dates. It would be a newly
held-back historical interval, not prospective evidence. Minimum counts and
both-half/both-cost requirements are recorded in `protocol.md` and the accepted
run's `confirmation_plan.json`. It remains gated off because primary TRAIN
criteria failed. The original protected test remains untouched.

## Verification

- Full suite174 tests passed after the supplemental implementation.
- Primary fresh verify reproduces630 control/fold/cost cases, calibration,
  signals, schedules, funding attribution, screens and confirmation decision.
- 312 scalar cash-ledger comparisons agree; all15 primary output hashes verified.
- Supplemental fresh verify exactly reproduces300 matched schedules and600
  cost cases; all3 supplemental output hashes verified.
- Tests cover strictly past active-event calibration, future independence,
  delayed signals, sign floors, threshold equality, invalid data, a fail-closed
  promotion gate, counts/hour matching, spacing and impossible sampling.
- Existing dataset funding marks include documented historical proxies; no
  claim is made that all marks or simulated closes are exact actual fills.
- No independent agent review performed; self-review and accounting checks
  are not represented as peer review. Existing5h/20m cooling was not due.

## Research boundary

Do not delete this positive lead, flip it to a different rule or start a2M RL
batch. The current result justifies keeping a clearly documented timing
hypothesis, not claiming a confirmed edge or consuming the final test. A future
replication needs an explicitly justified new protocol and sufficient reserved
observations; do not relax this gate retrospectively to promote this result.
No additional strategy sweep or continuous data collection started here.

Audit commands (no training):

```powershell
python experiments/funding_signal.py verify --out versions/version4.30_funding_signal/20261002T042209Z
python experiments/funding_timing.py verify
```

Motivation and data references: [BIS Crypto Carry](https://www.bis.org/publications/working-paper-1087-crypto-carry)
is background on derivative carry/demand, not validation of this rule;
[Binance funding history API](https://developers.binance.com/docs/derivatives/usds-margined-futures/market-data/rest-api/Get-Funding-Rate-History)
documents the historical settlement source used by the existing dataset.

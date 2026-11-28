# v4.45: existing-capture exploratory L2 comparison

The user explicitly requested using the already collected two-to-three-day
sample instead of waiting. v4.43's fixed first-four-day study remains failed
on its original quality gates. This is a separate, weaker exploratory study,
not a rerun that passes or rescues that protocol. Design recorded after data
coverage inspection but before fitting these market targets.

Use only the immutable v4.43 snapshot `prepared_51h_20261004T0756Z` (205 bars),
and exactly its first 192 decision slots plus two delayed endpoints (194 bars).
Anchor remains 2026-10-02 10:15 Asia/Colombo. Do not slide the window or backfill
missing books. Same prior eligibility including future gap exclusions; this
is retrospective complete-case QA, not advance knowledge of network outages.
Existing public OHLC warmups were already read; no saved protected dataset or
test performance is read. No new stream or historical fitting data is added.

Two expanding folds: train before offset 96 then score [96,144), and train
before 144 then score [144,192). Require delayed target endpoint t+2 strictly
before train boundary. Score every second slot anchored at each boundary;
training can overlap, scoring holding intervals cannot. Identical eligible
rows for current60 and current60+9 causal L2 features. Operational minimums:
60 training observations and 10 scoring opportunities per fold. These are
deliberately small exploratory limits, not a power analysis. No 90% coverage
claim: report observed membership and excluded slots explicitly.

Unchanged model recipe: fold-trained StandardScaler plus Ridge(alpha=10),
float64, one thread. Real and paired seed42 training-label permutations for
both arms, two folds: exactly 8 fits. No tuning or extra runs after results.
Target 10000*(close[t+2]/close[t+1]-1); predict at t, enter t+1, exit t+2.
LONG if prediction>12bps, SHORT if prediction<-12bps, otherwise HOLD.
Taker5bps/leg, crossing1 and5bps/leg, actual funding for entry<time<=exit;
reuse verified v4.43 ledger. Displayed liquidity is not a fill guarantee.

Save models/scalers, exact rows, permutations, targets, predictions, cost
ledgers, errors, hashes and source/runtime pins. Report each fold, aggregate
MSE versus paired baseline and training mean, gross/cost/net, trade direction,
and cumulative realized fixed-notional drawdown (not portfolio drawdown).
Shuffles are sanity checks, not a null distribution. No statistical
significance, profitable-model label, PPO promotion or v4.43 success claim.
Even positive results require separately reserved confirmation. If negative
or too sparse, stop this recipe; do not search settings on the same capture.

Verify strict purge, common rows/permutations, endpoint crop, train-only
scalers, no fit on undersized/invalid input, no overwrite, exact eight-model
reload and accounting. Collector remains unchanged and running.

## Pre-fit coverage amendment

The initial design required 12 scoring opportunities per fold; its unmodified
text is preserved as `protocol_initial_preflight.md`. Before ANY captured-market
fit, eligibility-only inspection found train/evaluation counts 88/21 and
131/11. To fulfill the user's explicit request to explore the existing capture,
the operational scoring minimum was reduced to 10. No market model predictions,
PnL or forecast metrics were examined in making this amendment. It is a
coverage-adapted exploratory design, not a strictly preregistered confirmation.
Thirty-two total opportunities give weak evidence; no power claim or deployment
decision follows. Keep all other settings/window boundaries fixed and report
the amendment with the results. Do not relax v4.43's original failed gates.

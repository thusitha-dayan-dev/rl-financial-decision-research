# v4.28 fixed breakout hypothesis (registered before outcomes)

User authorized the proposed new economic-signal baseline test. This extends
the existing TRAIN-only cost replay; it does not change production training.

Question: does a completed-close breakout beyond the previous 24-hour high/low,
confirmed by above-normal volume, predict continuation over the next 24 hours
after execution costs? Momentum is a plausible hypothesis, not a known edge.
Liu and Tsyvinski's broader cryptocurrency momentum finding motivates direction
only: https://www.nber.org/papers/w24877 . This is not a replication of that
paper, nor evidence for our horizon, exchange, filter or cost assumptions.

Alternatives considered: short-horizon order-flow prediction needs more than
the current one-day sample across regimes; another supervised hyperparameter
sweep does not address the missing economic signal. A transparent fixed rule
is the cheapest next diagnostic using the available historical raw OHLCV.

## Fixed recipe

- Use only the pinned v4.11 TRAIN file and v4.27 original outer boundaries.
  Reused TRAIN means exploratory evidence. Do not read validation/test data.
- Require valid contiguous 15-minute timestamps and finite positive raw OHLC,
  nonnegative volume, valid candle ranges and consistent funding arrays.
- Lookback 96 completed bars, excluding signal bar t from the channel:
  LONG when close[t] > max(high[t-96:t]); SHORT when close[t] < min(low[t-96:t]).
  Equality means HOLD. Warmup before t=96 means HOLD.
- PRIMARY: require volume[t] > median(volume[t-96:t]) and prior median > 0.
  ABLATION: the same channel breakout without the volume filter. No fitting,
  optimization, threshold search or post-result parameter adjustment.
- Decision uses completed bar t. Entry at close[t+1], exit close[t+97]. Hold
  exactly 96 bars (24h) after entry. Both fills have adverse crossing. Flat at
  each fold start; scan for first eligible signal from that start. Ignore new
  signals while a trade is pending/open. Next decision may occur at the prior
  exit close, with its entry one bar later. No truncated boundary trades.
- Reuse v4.27 unit raw-entry notional payoff with 0.05% taker fee each leg,
  historical funding entry < event <= exit, crossing 1 bp primary and 5 bps
  stress per side. No maker fills, leverage, compounding or portfolio drawdown.
  Next-close fills are hypothetical, not guaranteed executable prices.
- Raw close prices are the existing environment's float32 series promoted to
  float64 for consistency with v4.27 costs; channel/volume use raw TRAIN values.

## Controls, metrics and decision

For each candidate's exact scheduled entry/exit times evaluate original
directions, reversed directions, always LONG, always SHORT, cash HOLD, and
100 direction permutations (seeds 0..99 plus fold*1000), preserving each fold's
long/short counts. No control changes the schedule or fees. Permutations are
descriptive reference distributions, not a formal test: serial dependence and
endogenous event timing violate simple exchangeability assumptions.

Report all three folds, both costs, both recipes, trade counts, long/short
counts, exposure bars, gross/crossing/fees/funding/net sums in bps, mean bps per
trade, and mean bps per calendar decision opportunity including flat bars.
These are constant-notional accounting measures, not account returns.
Calendar opportunity count is end-start-96, i.e. t=start..end-97 inclusive.

Screen each recipe/cost independently: positive net in every fold, >=20 trades
in every fold, aggregate net greater than matched always-long, always-short,
reversed and the 95th percentile of 100 aggregate permutation results. The
volume-confirmed recipe remains primary regardless of which looks better.
The ablation does not become a selected strategy automatically. Screens only
decide whether future reserved-data confirmation is justified, not deployment.

If neither passes, record the failed hypothesis and stop this experiment; do
not launch new training or a rule sweep. If primary passes, record a candidate
for a separate prespecified confirmation while leaving holdouts untouched now.

## Implementation and verification

Create experiments/breakout_baseline.py and tests/test_breakout_baseline.py.
Test strict shifted channel/volume, no future dependence, mirrored short signal,
pending/open trade exclusion, fixed delayed endpoints, boundary handling,
no-event HOLD, controls preserving schedules and direction counts, gate rejects
a losing/low-count fold. Red test before implementation; full suite afterward.
Pin protocol, new sources/tests, parent completion plus recursive recipe/data
fingerprints and runtime before calculating outcomes. Write signals/schedules
before replay; save controls, costs and metrics. Reload artifacts and recompute
signals, schedules, costs, controls, screens and hashes. Separately check direct
scalar funding/cash accounting. Keep failed attempts and earlier artifacts.
The runner uses existing five-hour/20-minute cooling if ever applicable.

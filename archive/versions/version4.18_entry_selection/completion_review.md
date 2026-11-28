# Completed nested entry selection and preliminary execution evidence

## Decision

No tested threshold qualifies for trading under this protocol. Current60 Ridge
and combined301 Tree each select HOLD in all three outer TRAIN folds, as do their
shuffled controls. Selected portfolios therefore have 0 trades and 0% return.
They avoid the losses of the matching threshold-zero baselines, but this does
NOT establish a profitable strategy or a learned trading edge.

No new 2M PPO run or production feature/exit/threshold change is supported by
this experiment. The original negative-return problem remains unresolved as a
profitable trading strategy. This study further rejects the specific hypothesis
that a small, properly selected higher payoff threshold would solve it.

## Fee correction and scope

Before running, the user supplied maker 0.02% and taker 0.05%. Prior production
config uses 0.01% and 0.04%. This experiment uses the supplied 0.0002/0.0005 on
every native label and replay; all inner and outer predictors are refitted.
Production config and old artifacts remain unchanged so pinned studies can be
reproduced. A future approved production recipe must explicitly incorporate the
applicable fees rather than silently reuse the old lower values.

These are user-reported rates, not authenticated verification or reconstructed
historical fee tiers. The result cannot explain prior losses as excessive
configured fees: the earlier configured fees were lower. Spread/slippage and
historical funding were not reduced to improve these results.

## Selection and results

Each outer fold has two earlier expanding inner windows, ending strictly before
the outer first bar. Each fit purges pairs unless BOTH native exit labels end
strictly before its scoring window. Outer models are fitted only after the
threshold decision is persisted. A larger threshold is not picked after seeing
outer results.

Four fixed thresholds: 0, 0.025, 0.05, 0.10 percentage points of predicted NET
equity return. The last is predicted $10 on a $10,000 label account, not a 10%
return or an action probability. A threshold needs positive portfolio return
and >=10 closed trades in BOTH inner windows; otherwise the next outer fold
uses HOLD. The outer screen requires positive return and >=20 trades in each
fold and compound above the corresponding selected shuffled control.

| Predictor, reported fees | Outer 1 zero threshold | Outer 2 zero threshold | Outer 3 zero threshold | Selected outer returns |
|---|---:|---:|---:|---|
| Ridge current60 | -9.9253% | -8.3309% | -8.5338% | 0%, 0%, 0%; HOLD |
| Tree combined301 | -8.9756% | -12.3176% | -5.6033% | 0%, 0%, 0%; HOLD |

Zero-threshold trade counts: Ridge 280/235/217; Tree 279/221/177. Both newly
fitted baselines lose in all folds. Comparisons to older v4.15/v4.16 include
both changed fees AND changed fitted predictions, not an isolated fee effect.

Across real predictors, 24 threshold/window-pair candidates were examined.
None had both inner-window returns positive. Only 3 of the 48 individual
inner-window returns were positive. Every such inner replay had at least 80
trades, above the minimum10 requirement. HOLD was selected for lack of stable
positive returns, not simply because the sample-count requirement was too high.
These overlapping exploratory results are descriptive, not independent trials.

The screen's reused `better_than_current60_every_fold` metadata key refers in
this experiment to the matching freshly fitted threshold-zero control (including
combined301 Tree), not a universal comparison to original current60. Its true
value means flat cash avoided losses; `passes_screen` is false for both models.

## Public execution observations

Three public BTCUSDT USDT-M depth responses were collected about five seconds
apart. All had enough displayed best-bid/best-ask quantity for the initial
$2,400 notional (about 0.02852 BTC). Full spread was $0.10; displayed one-way
half-spread was approximately 0.005943 bps, with no further depth-walking impact.

That is far below the simulator's fixed 5-bps base slippage plus its spread
formula for these specific observations. It gives a concrete reason to measure
execution more carefully; it does NOT calibrate historical achieved slippage,
stop/gap impact, latency/adverse selection or maker fills. The raw best-price
quantity can disappear before an order arrives. No real orders were placed.

Exchange timestamps were 670-698ms ahead of the local receipt clock. Clock
alignment is therefore unverified; timestamp differences cannot be treated as
measured latency. Local monotonic request durations were 0.43-0.54 seconds.
Raw hashes and displayed VWAP calculations verify. No lower-cost production
setting was inferred from this short sample.

Official endpoint descriptions and evidence limits are recorded in
execution_evidence.md. The requested preliminary public evidence collection is
complete; actual historical execution calibration is still unestablished.

## Completed verification

- New isolated files: experiments/entry_selection.py and
  experiments/execution_book_probe.py; protocol frozen before outcomes.
- All 113 regression tests passed. New tests cover strict inner/outer purging,
  threshold units/ties/HOLD, minimum trades per window, displayed VWAP arithmetic,
  insufficient liquidity and malformed/crossed book rejection.
- 2,828 native directional label pairs regenerated with supplied fees. Anchor
  indices and native exit indices exactly match the previous study.
- 24 inner and 12 outer models fitted. 96 inner threshold and 24 outer matched
  baseline/selected portfolios completed. Total study runtime 331.3 seconds.
- All 36 saved models reload and reproduce predictions and actions. All 120
  saved portfolios reconcile returns, drawdowns, trade counts, net PnL and
  entry/cooldown rules. All 12 threshold decisions reconstruct from inner
  evidence; outer screens reconstruct independently.
- Four native label pairs, including longest duration, regenerate exactly.
  21,715 logged trade fee records reconcile to the supplied maker/taker rates;
  maximum fee identity residual is $0.000000371.
- Prior v4.15/v4.16 source/data/runtime/artifact fingerprints remain unchanged.
  No validation/test performance, live orders, credentials or PPO run used.
- No five-hour cooling break needed. No interrupted run or recovery.
- Independent reviewer remained unavailable after its prior usage-limit failure;
  no fresh independent-review approval is claimed. Local tests and verification
  are the actual evidence. Model/reasoning settings were not changed by tools.

## Next decision boundary

More blind threshold/feature/PPO sweeps are not justified by these failures.
The current fixed native-exit signal recipes do not demonstrate enough stable
net advantage to trade under the assumed crossing costs and reported fees.

There are now two separate open questions: (1) whether realistic execution at
this size is materially cheaper than the simulator across relevant regimes,
and (2) whether entry/payoff design can supply stronger stable signals. The
short public-book sample addresses only a tiny portion of (1).

The next meaningful execution task would be a bounded longer-lived public
quote/depth recorder with synchronized-time diagnostics and a predeclared
analysis by order size/regime, plus an explicit latency/fill model or available
historical fill evidence. It still would not prove old-period execution costs.
No such long-running recorder was started automatically in this task. A strategy
redesign should be specified and tested separately if conservative calibrated
costs continue to exceed the edge. Do not loosen this selector after seeing the
outer results merely to produce trades.

Recheck saved research evidence without fitting/training:

```powershell
python experiments/entry_selection.py verify
```

The terminal command for the public probe already ran successfully and preserves
existing evidence on rerun. There is no new training command the user needs to
run now. All results remain exploratory on repeatedly inspected TRAIN history;
HOLD avoids modeled losses but does not guarantee future profit.

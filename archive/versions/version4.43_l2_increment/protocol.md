# v4.43: prospective L2 incremental feature pilot

Frozen before fitting any captured-market labels. Approved scope: audit live
data, prepare a paired old-features/old+L2 comparison, and specify sample/cost
rules. No PPO training, production changes, collector changes or orders.

## Question and fixed design

Does adding nine causal top-20 book features improve the existing 60 market
features in a small, fixed Ridge forecast experiment? Both arms are refitted;
this is not a comparison against the saved PPO policy. Use the existing feature
formulas and feature order from the audited market catalog. L2 additions:
spread, L1/L5/L20 quantity imbalance, microprice displacement, and log1p of
bid/ask L5/L20 USD depth. Depth-level count is QA, not a predictor.

One horizon: one 15-minute bar, with one full bar execution delay. At completed
candle t, target = 10000*(close[t+2]/close[t+1]-1). Execute t+1, exit t+2. The
15-minute delay is a simulator convention, not measured exchange latency.
No future candle, book, funding settlement or target can enter features.

Public closed BTCUSDT USD-M candles supply only context/prices. Fetch 1344 base
bars, 672 hourly, 672 four-hourly and 800 daily bars before capture start for
indicator initialization. Higher frames enter only at their close. These
warmups may overlap dates of historical reserved periods, but no saved
validation/test file, historical label or historical model performance is
read or fitted; warmup rows never become supervised samples. Finite warmup
initialization is not bit-identical to the original all-history indicators.
Document this distinction. All learned scalers use fold training rows only.

## Fixed window and eligibility

Anchor = first 15-minute boundary strictly after the first committed book
observation upper receipt bound. Freeze this at preparation. Use exactly the
first 384 decision slots (four days), plus two bars to finish delayed labels.
Never slide/extend the window after viewing results. If coverage fails,
record failure; a new study needs an explicitly recorded new protocol.

Capture data comes from a read-only SQLite backup. Verify SQLite integrity,
all saved raw hashes, committed tick/raw depth agreement, bounded server
receipt time and exchange-event age <=45 seconds. Rejected ticks block fallback.
No stale/missing book imputation. Require all 20 levels. Candle timestamps
must be continuous; no gap-bridging returns. Both arms use exactly the same
eligible rows and endpoints. Omit an opportunity if a recorded collector gap
overlaps decision through exit. Settlements must be checked through capture end.

Three expanding folds: training before offsets 192/256/320; scoring the next
64 slots. Strict purge t+2 < fold start. All eligible training slots; >=160
training observations per fold. Evaluation every second slot, anchored to
fold start, so delayed holding intervals do not overlap: >=24 eligible of
32 opportunities per fold. >=90% common eligibility across the 384-slot window.
These are engineering pilot gates, not a statistical power calculation.

## Models, costs and controls

StandardScaler then Ridge(alpha=10), float64, one thread. Real and a fixed
seed-42 permuted-training-label control for each feature arm and fold: 12 fits.
Identical permutation for paired arms. No hyperparameter/horizon/threshold
search. Predict gross LONG bps; SHORT is its negative. Trade iff abs(pred)>12
bps; positive=LONG, negative=SHORT, else HOLD. Same decisions at both costs.

Taker fee 5bps per leg (user reported 0.05%). Maker rate 2bps is recorded but
unused because passive fills are not established. Evaluate crossing/slippage
1bp and 5bps per leg; price costs and exit fee scale with exit/entry price.
Include actual funding mark*rate for settlements entry < time <= exit, signed
by side, per initial notional. No leverage/compounding. These are simulated
costs, not achieved fills. Report gross, fees, crossing, funding, net per
opportunity/trade, LONG/SHORT/HOLD, MSE vs training-mean baseline, and cumulative
realized net bps maximum drawdown (not a marked-to-market portfolio drawdown).

## Decision and stopping rule

Candidate for a separately reserved confirmation only if augmented real has
>=10 trades per fold, positive net in every fold at BOTH costs, pooled net
above real baseline AND augmented shuffled control at BOTH costs, and pooled
MSE below real baseline. Even a pass is a preliminary lead, not significance,
profitability confirmation or permission to promote/retrain PPO. A single
shuffle is a sanity control, not a null distribution. Three short windows
remain related and same-regime. No trades is no edge evidence.

If sample gates fail: no fitting. If screen fails: report inconclusive/no
incremental support for this recipe; do not search more settings on these
same four days. Keep funding timing and collector projects separate.

## Verification and preservation

Test delayed labels, strict purge, input-prefix invariance, higher-frame close
alignment, identical membership, gap rejection, funding boundary/sign, fee
arithmetic, no overlap, insufficient-data blocking, scaler training-only,
model reload, artifact tampering and no-overwrite. Save exact input arrays,
model/scaler pairs, predictions, fold membership, source/runtime hashes and
result hashes. Offline verification reproduces results from saved models.
Use new snapshot/output paths; never modify existing artifacts/live source.
Collector continues while QA/preparation runs. No long training is expected;
existing five-hour/20-minute cooling remains applicable to any later long run.

# Revised net-target comparison: funding contribution and cost-aware decisions

Status: prepared, not implemented or run. Revision follows the algebra audit
recorded before any market fit for this proposal. It narrows the original
gross-versus-net suggestion rather than claiming a fee-only target refit is
new predictive information. Do not change this design after inspecting results.

## Exact distinction from earlier work

v4.23 refitted net targets with native exits that changed when costs changed.
Here delayed entry/exit indices are FIXED and identical for both directions.
Fees/crossing are constants per-leg, price-scaled in their existing ledger.
With the same StandardScaler, Ridge(alpha10, fitted unpenalized intercept),
features and training rows, linearity in target implies the following identity.

Let G=10000*(exit/entry-1), F=LONG funding cash/entry*10000, c=crossing bps/leg,
f=5bps taker/leg. Then:

M = -(c+f)*(2+G/10000)
D = (1+f*c/100000000)*G - F
LONG_net = M+D; SHORT_net = M-D.

Ridge fitted directly to those two net labels is equivalent (up to floating
point tolerance) to independently fitting G and F and applying these formulas
to their predictions. When F=0, another net-label fit is redundant: transform
the gross prediction. This identity does not apply to arbitrary nonlinear
learners, different training weights/designs or cost-dependent native exits.

Using the previous scalar (LONG-SHORT)/2 would discard M, including the common
round-trip cost. Absolute NET action values must instead feed the trade gate.
Funding is a separate prediction target, not a future-known input. The inherited
current60 inputs do not explicitly add new funding-rate features in this test.

## Four clearly separated reported arms

Reuse saved v4.42 ALIGNED REAL unbounded current60 Ridge forecasts. They already
represent gross G with the required purged chronological fits. Do not use the
bounded recipe from v4.48, or refit G merely to obtain the same prediction.

1. Legacy gross gate: saved v4.42 thresholds/actions/performance, contextual
   reference only. It is not the matched primary comparison.
2. Cost-aware gross baseline: predicted G, F_hat=0, transform to predicted
   LONG/SHORT net at c=1; learn its threshold using earlier inner windows only.
3. Learned net arm: same saved G predictions plus an additional current60
   Ridge predictor for F, then the exact net transformation.
4. Funding-shuffle control: same REAL G predictions as all matched arms;
   only the training F labels are shuffled before the funding fit. This
   isolates incremental funding predictability. It is not a shuffle of the
   entire price signal and must not be described as one.

Cost-aware baseline versus legacy measures gate/threshold changes. Learned
net versus cost-aware baseline isolates the extra funding component at fixed
model, rows, features and decision code. Never attribute all differences from
legacy to new predictive learning. No-fee-only model batch is needed.

## Fixed data, fit budget and labels

Use EXACT saved v4.42 aligned Ridge stage membership: horizons4/16/48 bars,
three outer folds, each with two earlier inner fits and one outer fit. Stride5
training anchors first48 and t+1+h strictly before boundary. Use original
v4.27 cost arrays and common input source/runtime hashes, no protected holdout.

F labels use actual saved historical settlement cash in entry<time<=exit,
divided by RAW entry price, exactly the LONG funding component of existing
payoff arrays. Retain the historical dataset's scheduled-boundary settlement
convention and stored precision; do not silently fetch/replace funding history.
Features are those observed at t, including only completed higher-frame bars.

Two funding models (real/permuted) x three horizons x three folds x three
stages =54 NEW fits. Saved G pipelines are loaded/replayed, not refitted.
Additional synthetic equivalence tests are software tests, not market trials.
Same StandardScaler and Ridge(alpha10); verify funding scalers match saved G
scalers exactly. Inner permutation seed42+(fold-1)*2+j, outer42+fold-1. Shuffled
F has the same marginal labels; no extra shuffle seeds or hyperparameters.

Save explicit G/F targets, stage membership, permutations, funding models,
gross predictions, funding predictions and net action values. Predictions of G
imply ratio1+G_hat/10000; reject nonfinite/nonpositive ratios as an invalid
prediction assumption rather than clipping them after outcomes are known.

## Causal threshold choice and executed decisions

All three primary arms use predicted net at1bp crossing for entry selection.
Select LONG or SHORT with highest predicted net; if exactly tied choose HOLD.
Trade only if that maximum EXCEEDS threshold. Threshold candidates
0/10/20/40/80 are now NET margins, not the legacy gross threshold semantics.

Each arm separately needs>=20 trades and positive actual net in BOTH earlier
inner windows at1bp crossing; otherwise HOLD. Choose highest pooled inner net
per opportunity; ties choose larger threshold. Persist the decision before
outer forecast evaluation, with an execution order that prevents outer outcomes
influencing threshold selection. No thresholds selected on outer labels.

Score identical outer actions at1 and5bps crossing, taker5bps/leg and actual
funding. Do not retune/retrain for stress costs. Report threshold0 diagnostic
alongside selected actions, without promoting it when the selected screen fails.
Both costs use fixed notional, not a compounded portfolio or achieved fills.

## Decision rule and output

For each horizon separately, a preliminary lead needs:

- Learned-net selected trades>=20 and positive net in ALL three outer folds at
  BOTH costs.
- Pooled learned-net selected net strictly greater than cost-aware gross
  baseline, funding-shuffle control and own threshold0 net, at BOTH costs.
- Pooled outer squared error averaged over LONG and SHORT predicted NET
  values (under1bp costs) strictly lower than cost-aware gross baseline.

Show legacy contextual deltas separately. Report funding prediction MSE against
both zero and training-mean funding predictions; net-target errors; all cost
ledger components, counts/directions/HOLD, per-opportunity/per-trade net and
threshold changes. Separate price PnL from realized funding receipts; a positive
funding correction does not prove profits are earned directly from funding.
Report every fold/horizon and the shuffled control without selecting a winner.

These are exploratory engineering screens, not power/significance claims.
TRAIN has been repeatedly researched. Sparse settlements/overlapping labels,
one funding shuffle and same current features limit conclusions. A pass only
justifies designing separately reserved confirmation; no automatic protected
test access, PPO retraining, collector restart or deployment.

If all horizons fail, close this net-target/fee-only hypothesis under this
budget. No extra cost levels, transforms, thresholds, seeds or alternative
funding subsets chosen from the same results. Ordinary fee relabeling cannot
be presented as a new signal search after the algebra shows equivalence.

## Verification before fitting and completion

Tests: net algebra; affine Ridge identity and fee-only equivalence; shuffled
labels; scaler train-only; constant-feature/intercept handling; net gate tie and
threshold rules; causal inner selection; exact old membership/prediction parity;
funding sign, entry exclusion/exit inclusion; prefix invariance; saved pipeline
reload; strict no-overwrite, partial-run detection and tamper rejection.

Run relevant/full suite and independent code review before the single market
attempt. Reload54 funding models plus saved gross models. Replay all labels,
decisions, predictions and ledgers. Verify the transformed predictions against
the affine identity using coefficients/intercepts, without adding market fits
just to prove a mathematical identity. Independently reconcile cost totals,
check all parent/current fingerprints and write full paired reporting. Preserve
failures; only verified implementation defects permit recovery. One CPU thread
and existing5h/20m cooling if needed; collector remains stopped.

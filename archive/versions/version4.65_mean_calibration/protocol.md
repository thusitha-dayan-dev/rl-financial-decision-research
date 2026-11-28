# Fixed chronological mean-calibration comparison

User approved earlier-segment correction followed by later-segment comparison.
Bounded hypothesis: v4.63 current60 direct-net mean forecasts may be too extreme
or biased; a fixed monotone affine correction may improve later forecast error
and cost-adjusted decisions. No promise that calibration creates absent alpha.
Use only existing v4.63 saved predictions/targets and frozen parent payoffs.
Do not refit trees, use v4.64 to choose features, or access protected outcomes.

For each h4/h16 and each of three original TRAIN outer folds, use the SAME
frozen v4.63 mean model. Its fit-label exits precede floor(.8*outer_start);
its nonoverlapping calibration label exits precede outer_start; outer scoring
follows. Exact memberships must match topology and parent membership helper.
Calibration support: >=300 opportunities,60UTC days,8epoch7day blocks, checked
for every cell before coefficients are estimated. Dense opportunity calibration
does not imply selected-trade/conditional coverage or independent observations.

Exactly12 scalar calibrators (6cells*2directions), zero new tree/PPO fits.
For calibration predictions p and realized stress-net y, per direction:
  v=mean((p-mean(p))^2)
  raw_slope=mean((p-mean(p))*(y-mean(y)))/v, if v>1e-12 else0
  slope=clip(raw_slope,0,1)
  intercept=mean(y)-slope*mean(p)
  corrected(p)=intercept+slope*p
This minimizes calibration squared error over affine slopes constrained[0,1]
with unrestricted intercept. No amplification, sign reversal, slope search,
regularization search or clipping of corrected outputs. This affine correction
can shift forecasts up or down; it is not guaranteed only to reduce predictions.
Degenerate variance threshold is a numerical rule in bps squared, not a tuned
hyperparameter. Calibration coefficients are saved for ALL SIX cells before
any outer predictions/outcomes/payoffs are loaded by this new experiment.
Earlier experiments have already examined these TRAIN outer periods: this is
exploratory reuse, not an untouched holdout or statistical confirmation.

Arms: original60, corrected60, train_constant, calibration_constant, HOLD.
Constants are each direction's average realized stress-net target on the
corresponding earlier segment. Calibration constant isolates average/bias
adaptation from model-dependent variation. A zero slope equals that control.
All forecast arms use positive-max/argmax entry, exact tie HOLD; fixed0 threshold.
Same actions at crossing1/5bps per leg, taker5bps/leg and historical funding.
No recalibration between outer rows. No seeds, windows, thresholds, new sources
or feature choices. Twelve calibrators are the entire estimator budget.

Report each fold and chronological pooled trade counts/directions, net/components,
mean/median, closed-trade drawdown/streak/top5 sensitivity and selected forecast
versus realized stress net. Report all-opportunity side MSE, mean bias, slopes,
intercepts and fraction of forecasts changed. HOLD has no return forecast/MSE.
Pooled forecasts use opportunity weighting; selected means use trade weighting.

Frozen exploratory gate per horizon: corrected>=20trades and positive net EACH
fold BOTHcosts; pooled net beats original, BOTH constants and HOLD BOTHcosts;
pooled side MSE below original and BOTH constants in BOTH directions. If all
HOLD or no improvement, fail/close this recipe; do not soften the slope/entry
rules. Success would justify separately specified confirmation, not deployment.

Verify synthetic known affine/constant/inverse/amplifying cases, invalid inputs,
causal memberships, all-calibrators-saved-before-outer ordering, no estimator
refits and immutable replay, both costs, gate failure on sparse/losing folds.
Save source/parent/data metadata pins and artifact hashes. Preserve all old
artifacts, production settings, stopped collector, validation/test/September.
No raw data pages or model deserialization required; source pins may hash TRAIN.
Run full suite, independent scoped review and exact coefficient/result replay.

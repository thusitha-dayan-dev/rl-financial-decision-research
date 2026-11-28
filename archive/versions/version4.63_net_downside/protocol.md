# Fixed direct-net mean versus downside pilot

New exploratory strategy family, not a workaround for v4.62's failed selected-
trade calibration. Hypothesis: features may contain downside information that
a mean-only net model does not represent. Same60features and fixed Tree capacity.
Conditional10th-quantile and mean regressions predict LONG/SHORT net returns
directly at stress execution costs. This is partial distribution modeling, not
a full return distribution, expected shortfall, probability of profit or CI.

TRAIN only: h4/h16, original3outerfolds. Fit boundary=floor(.8*outer_start).
Training indices follow common_indices ending strictly before fit boundary.
Calibration nonoverlapping grid starts at fit boundary, step=h, label exit
strictly before outer_start. Outer scoring uses frozen parent's original grid.
No refit after calibration, no cross-model residual pooling. Verify calibration
>=300opportunities on>=60UTC days and>=8epoch7day blocks; fail before fitting if
any insufficient. These engineering counts do not prove effective independence.
Unlike the rejected old filter, calibration universe is all opportunities per
direction, declared now; no conditional selected-trade coverage is claimed.

Budget24scalar estimators:6horizon/fold cells x2directions x2losses. Existing
HistGradientBoosting settings unchanged except loss squared_error vs quantile,
quantile=.1. Seed42; no hyperparameter/quantile/window/threshold searches.
Targets use exact delayed t+1 entry, t+1+h exit,5bps taker and5bps crossing/leg,
signed historical funding. Same-cost direct-net mean is the matched baseline;
oldG/F Tree60 results are context only (different train membership/objective).

Per direction fit mean and rawq10 on TRAIN prefix. Use calibration errors
y-q10 to compute empirical10thquantile with method='lower'; offset=min(0,q).
Only downward corrections allowed. Save offsets/calibration evidence before
loading outer labels or predicting/scoring outer rows. This one-sided empirical
correction is NOT conformal or conditional/time-series coverage guarantee.

Arms: HOLD; mean0 chooses argmax mean if max>0, exact tiesHOLD; downside0 chooses
argmax calibratedq10 among directions having mean>0 AND calibratedq10>0,
exact eligible lower-quantile tiesHOLD. Same frozen actions at1/5bps costs.
Do not silently reorder crossing mean/quantile outputs; report crossings.
The conservative rule may HOLD everywhere; that is a meaningful null result.

Report per fold and pooled: trade counts/directions, components, mean/median,
win fraction, closed-tradeDD, streaks, top5sensitivity. Per direction: raw and
adjusted pinball loss atalpha.1 versus constant TRAIN10thquantile, empirical
fraction actual below prediction, calibration/outer counts, and selected-action
quantile violations if selected (empty=>NA). No pvalues or sign flips.

Exploratory progression rule fixed now: downside>=20trades EACHfold, positive
net EACHfold BOTHcosts; pooled net exceeds matched mean ANDHOLD BOTHcosts;
pooled raw quantile pinball loss below constant TRAINquantile in BOTHdirections.
Failure closes this particular pilot; no validation/finaltest/September use.
AllHOLD is not profitability. Risk aversion here is a policy choice, not a
necessary condition for every profitable strategy. No coverage-profit claims.

Save all indices/targets/models/calibration/outerpredictions/actions/metrics;
exact replay with nofit. Parent outerpayoffs and scalar side accounting verified.
Synthetic learnable quantile signal and chronological/endpoints/gate tests,
fullsuite, review attempt, hashes. Preserve old artifacts/collector state.
Five-hour/20minute cooling applies if due. Refuse overwriting output.

API reference: https://scikit-learn.org/stable/auto_examples/ensemble/plot_hgbt_regression.html
Quantile loss models conditional quantiles; this protocol's policy and empirical
correction are research choices, not claims supplied by that documentation.

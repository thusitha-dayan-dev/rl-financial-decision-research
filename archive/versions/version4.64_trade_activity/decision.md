# Decision after the completed downside and activity comparisons

No candidate is promoted. Close the fixed v4.63 positive-q10 rule and the fixed
v4.64 four-feature activity bundle under their predeclared failure rules. These
are research conclusions, not production bug fixes or a proof no edge exists.

## What the two steps establish

1. Conditional lower-tail forecasts improve pinball loss over fit-prefix
   constants by roughly9.7–16.1%, but raw predicted q10 is negative everywhere.
   All-HOLD is already implied before empirical calibration, so calibration or
   the action implementation does not explain away that null result. Positive
   q10 is a conservative choice, not a prerequisite for every profitable model.
2. Adding trade-count intensity, typical quote trade size and instantaneous
   taker quote imbalance plus a no-activity flag marginally improves1h MSE
   (about0.09%) and reduces losses, but worsens4h MSE (about0.37%) and losses.
   It does not pass either trading screen. Current60 already has12 flow/volume
   indicators; raw activity fields are neither wholly absent nor a proven fix.
3. Every fitted mean arm has worse pooled MSE than its own fit-prefix constant
   mean on both directions and horizons. Exact error decomposition in
   prediction_attribution.json confirms forecast deviations do not recover
   their squared-error cost. A shuffled model can have lower MSE simply by
   producing less extreme forecasts; that does not make shuffled targets useful.
4. At stress cost, all six real64 folds lose. Selected expected net is positive
   by policy construction, but selected realized net is negative. Gross gains
   are too small to cover the assumed fees/crossing. These observations support
   a weak/unstable directional forecast mechanism for THESE recipes; they do
   not prove all original PPO losses share a single cause.

## Practical consequence

There is no justified long PPO retraining command or production feature change
from these results. Simply training longer, adding these four columns, removing
the downward correction, or reducing assumed crossing is not a demonstrated
profitability fix. Existing historical positive pockets remain exploratory.

Useful future work must be a distinct falsifiable question with a fixed budget.
One unresolved question is whether optimistic mean forecasts can be corrected
using only an earlier, time-separated calibration segment without refitting
the underlying model or selecting a favorable outer cutoff. Any such work must
freeze its calibration rule before scoring, compare against the constant prior
as well as HOLD/current mean, and preserve the failed branches. It is not run
or claimed successful here. This is a predictive reliability question rather
than another entropy/optimizer sweep. Additional data collection is not a
prerequisite for specifying that question.

## Completed scope and controls

Two pilots:48 new scalar fits total (24 each), no blind2M batch. v4.63 exact
replay44 hashes; v4.64 exact replay33 hashes. Latest six focused and full325
tests pass. Independent review scopes are documented separately. Saved-output
literal policy checks:37,368 and56,052, respectively. All files/models retained.
No validation/test/September evaluation, collector restart, deployment or orders.
No research training process from these pilots remains running; no action is
required from the user to finish these completed experiments.

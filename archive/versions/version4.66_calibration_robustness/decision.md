# Completed robustness diagnostic: useful selection, still insufficient support

Frozen v4.65 gates remain failed. This no-fit audit explains the observed result;
it does not create an alternative pass rule or select new months/directions.

## What the4h positive result does survive

- At stress cost, corrected82trades total+1,236.767 constant-notional bps.
  Removing any single entry month leaves the total positive; the worst case is
  +330.925bps after excluding May2022. Removing any single fold also stays positive.
  Removing just the largest winner leaves+559.478bps. Thus the result is not
  wholly explained by one winning trade or one calendar month.
- On those SAME82selected entry times, allLONG is-2,146.571bps and allSHORT is
  -1,132.413bps. The actual direction choices are better than either fixed side.
  Both actual selected LONG and SHORT subsets are positive (+583.409/+653.357bps).
  These conditional controls do not prove a future directional edge or assess
  timing skill against randomly selected entries.
- All82corrected trades retain their original directions and timestamps.
  No new trade or direction switch occurred. Calibration removed643 original
  trades whose combined stress net was-11,765.081bps. That exactly explains the
  original-to-corrected improvement. It is observed selection improvement from
  an earlier-trained correction, not an after-the-fact removal of losing trades.

## Limitations that remain

- Only11of22scoring calendar months have corrected trades; six are positive,
  five negative and eleven have no trade. Fold counts remain63/1/18. In the
  middle fold a single trade contributes only+0.138bps at stress costs.
- Removing the five largest winners yields-1,510.993bps. Those winners supply
  43.15% of positive PnL and occur in May/June2022 and August2023. Such tail
  concentration does not automatically invalidate every strategy, but it makes
  this small reused sample weak confirmation. The actual frozen failure is
  insufficient trades in two folds, not a newly invented top-five gate.
- Pooled win fraction is41.46%, median trade-16.577bps and closed-trade drawdown
  1,153.178bps. This is a skewed return distribution, not uniformly good trades.
  Drawdown is constant-notional closed-trade arithmetic, not portfolio MTM risk.
- These TRAIN periods were examined repeatedly. No untouched confirmation or
  realistic live-fill evidence is added by this descriptive audit.

At1h the retained45trades still lose546.411bps; calibration removes599 trades
with combined net-11,936.196bps (227winners and372losers at stress cost), but
does not establish a profitable1h policy. It is retained in all
reports rather than hiding the negative horizon.

## Consequence for the project

The evidence supports investigating forecast reliability/selection as a source
of earlier model failure, rather than assuming more PPO iterations or adding
volume columns alone will fix it. It does not identify a universal reward bug.
There is still no supported production-model promotion or new2M training batch.

The approved follow-up diagnostic is complete. Preserve this failed recipe and
its promising observations. Any future strategy experiment needs a separately
specified mechanism/budget; do not continue threshold/window/feature searches
on these same periods merely to force a pass. This diagnostic does not authorize
an exception to the untouched-test boundary or restart live collection.

Three focused tests, full333-test suite and exact3-artifact replay passed.
The separate report reconciles564 ledger/month/control/drawdown identities.
Independent review status is recorded in review.md. All work used saved TRAIN
artifacts and metadata, with no model fitting or protected market-data access.

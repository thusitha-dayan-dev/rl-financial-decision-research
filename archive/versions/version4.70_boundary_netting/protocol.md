# Same-boundary order netting, fixed forecasts and exposures

Economic hypothesis: independent fixed-horizon trials charge an exit and next
entry at the SAME delayed boundary even when adjacent signals have the same
direction. A constant-notional target-position implementation can trade only
the quantity difference. This changes turnover economics, not forecasts or
per-interval exposure. Prior v4.17 changed native SL/TP/caps; it did not test
this fixed-horizon identical-exposure cancellation mechanism. Historical v1.10
hysteresis likewise is not this isolated no-threshold comparison.

Use immutable v4.65 original60 and corrected60 actions, both 1h and4h, all three
TRAIN folds, existing gross/fee/crossing/funding ledgers. No re-fit, threshold,
seed, heldout access, raw data or collector. Do not select a favorable horizon.

The parent's quantity is N / entry-mid-price, and entry/exit costs use their
crossed execution prices. Adjacent decision indices differ by h, so prior exit
t+1+h equals next entry. Next decision is already known one bar before that
boundary. Net only adjacent active SAME-side intervals within a fold, never
across HOLD, gaps, reversals or fold boundaries. Rebalance at each boundary to
preserve the original interval's quantity exactly, including fractional sizing.

For r = prior exit-mid / prior entry-mid = 1 + side*gross_bps/10000,
cancelled notional per N is 2*min(r,1). Crossing saving is
2*min(r,1)*crossing_bps; fee saving is 2*min(r,1)*5bps: opposite buy/sell
crossed-price factors sum to2, so the fee crossing adjustments cancel exactly.
Original gross/funding and interval positions remain unchanged. Assign removed
boundary costs to the next interval for accounting, not a realized-trade claim.
Same-side resizing remains charged; do not pretend all continuation orders cost0.
Opposite-side flips still require closing plus opening; first/last legs charged.

Verify saved baseline components/net/counts against parent results. Independently
reconstruct arbitrary-scale positive mid-price chains from all long gross
returns, then enumerate original and netted orders with crossed execution and
fees. Orders include fold start/end and gap settlement; funding/gross reconciled
separately. No cancellation may occur without exact shared execution boundary.

Persist fold/pooled components, adjacent cancellations, active intervals,
contiguous position episodes, order-event/turnover totals, net deltas and interval
cumulative drawdown (not account MTM). Preserve original and negative results.
Descriptive viability only if netted result positive at BOTH costs in EVERY fold
and >=20 position episodes per fold. This is a new execution diagnostic screen,
not retroactive passage of v4.65; episode support can only decrease with netting.
No promotion regardless of outcome. Failure closes this mechanism/budget without
new durations, thresholds or continued-holding rules. Success only motivates
a separately specified model/implementation and development study.

Tests before implementation: constant-price repeated long/short, sizing changes,
flips/HOLD/gaps, literal costs including fee/crossing effects, both-side symmetry,
invalid inputs, direct cash-order parity, nonnegative actual order/pooled costs.
Boundary-credit interval attribution can be negative and must not be represented
as negative exchange fees or realized position-episode PnL. Check parent
hashes, preserve sources, replay exact saved results and get independent review.
This is idealized fractional execution using the same cost model, not evidence
of venue fills, minimum lot handling or future predictive edge. Reused TRAIN
observations remain development data. Do not unlock any protected reservation.

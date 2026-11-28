# Causal position-state decision comparison

Registered before outcomes. This separately authorized hypothesis changes actions;
it does not reopen v4.70's failed fixed-exposure screen or v4.65's failed gates.
Purpose: assess whether ignoring existing inventory when using roundtrip-net
forecasts causes avoidable exits or reversals. Research only, no PPO/live change.

Use frozen original60 and corrected60 stress-net side predictions from v4.65,
both h=4 and h=16, all three TRAIN folds and exactly the original opportunities.
No refits, raw market rows, new data, seeds, threshold search or heldout access.
Reused TRAIN is development evidence. v4.70 netted actions are the comparator.

Decision time t precedes execution t+1. Previous action is known; its realized
exit/next execution price is NOT known. Thus the decision function accepts ONLY
indices, frozen predictions and h. It cannot see realized payoff or price ratios.
Start flat each fold, and reset flat after gaps (diff(indices) != h).

Let pL,pS be predicted stress-net roundtrip bps (taker5 + crossing5 each leg,
and funding). A fixed unit-notional, zero-price-change planning approximation
has 10bps per leg. If currently flat, utilities relative to flat are 0,pL,pS.
If already positioned, absolute approximate utilities are flatten=-10,
continue=p_current+10 (save the new entry), reverse=p_opposite-10 (close old).
Subtract flatten's -10: utilities become 0,p_current+20,p_opposite.
Take the unique positive maximum; exact ties choose flat. This ties-to-flat rule
matches the parent policy, even if tied positive sides could also be defensible.
The 20bps is derived from costs, not selected from results. Use the SAME stress
policy/actions at both evaluation crossing costs 1 and5; do not optimize low-cost
decisions. No terminal bonus or future continuation value; settle flat at end.

This is an APPROXIMATE one-interval planning rule, not an exact expected utility
or a learned optimal exit policy. It ignores unknown price drift, resize costs,
and small crossed-price fee effects at decision time. Evaluated economics must
charge all of these exactly under the existing v4.70 idealized execution model.
Never feed the prior interval's realized ratio into action selection: that would
leak the next boundary price. No claim of live fills, minimum lots or queue costs.

For evaluation retain target quantity N/entry-mid for each chosen interval.
Select its saved long/short gross/funding/fee/crossing payoff. Net simultaneous
orders at boundaries using v4.70; resizing, reversal, first/last legs and gaps
are charged. Reconcile with explicit signed orders. Boundary credits assigned
to following intervals can make attributed fees negative; actual total/order
fees are nonnegative. Drawdown is interval-attributed, not intra-trade/account MTM.

Save all actions, utility scores, components, baseline deltas, active intervals,
long/short counts, entries from flat, reversals, exits (including terminal/gap),
same-side continuations, contiguous episodes and mean/max episode duration.
Save fold and pooled net/gross/cost/funding, turnover and attributed drawdown.
Descriptive screen: positive net at BOTH costs EVERY fold, >=20 episodes/fold,
and pooled net greater than v4.70 comparator at BOTH costs. No promotion under
any outcome. Failure closes this fixed rule; do not search nearby bonuses or
durations. Success requires a separate confirmation design with eligible data.

Test before implementation: literal entry/continue/exit/reversal paths, both
sides, ties, gap/fold reset, prefix invariance, invalid/nonfinite inputs, exact
cost accounting with nonzero resizing and funding, negative forecasts without
initial entry, synthetic end-to-end replay/tamper/overwrite checks. Independent
review before outcomes and after results. Verify source/input/output fingerprints,
parent actions/metrics, exact replay, focused tests and full existing suite.

# Saved continuation-forecast attribution

Bounded diagnostic approved after v4.71; no changed policy, fit, threshold,
seed, raw market data, reserved outcomes, collector or production edits.
v4.71 results already known. New attribution definitions fixed here before
computing them. This is post-result explanation, not preregistered confirmation.
Use both horizons4/16, all3 TRAIN folds, original60/corrected60 saved forecasts,
actions and ledgers. Do not cherry-pick the known losing 4h fold2 episode.

Primary forecast attribution uses stress crossing5 + taker5. Let p be saved
roundtrip-net forecast; G gross, F signed funding cost, C exact roundtrip fees
plus crossing, U=G-F and y=U-C. p+20 approximates gross-minus-funding under the
same flat-price cost proxy; it is NOT an independently fitted gross forecast.
All-opportunity long/short diagnostics compare p with y, and p+20 with U.
Save count, predicted/realized means, error bias/MAE/RMSE and positive fractions.
No p-values, confidence claims, fitted bins or data-selected thresholds.

For a selected same-side continuation, actual matching-order cancellation is
S=20*min(previous interval price ratio,1), using the existing v4.70 accounting.
Prior quantity is held fixed. Comparing continue to flatten at this boundary,
with a hypothetical terminal exit one interval later, the realized incremental
advantage is y+S. Its forecast proxy is p+20. Their error decomposes exactly:
  (p+20)-(y+S) = (p-y)+(20-S).
The first part is error in the roundtrip-net forecast and includes its cost
prediction error; the second isolates only the continuation-rebate approximation.
Also (p-y) = (p+20-U)+(C-20). These terms are correlated, not causal percentages.
For newly entered or reversed intervals score=p and advantage=y; previous
position's closure is common to candidate and flatten and cancels in comparison.

The ratio and all realized outcomes enter ONLY retrospective measurement,
never selection. Decisions remain exactly frozen v4.71. The one-step advantage
is not an optimal future value, a permanent-exit policy evaluation or a live
forecast. Its sum equals v4.71's boundary-attributed net ledger, NOT realized
independent-trade PnL. Later boundary credits belong to subsequent intervals.

Predeclared disjoint selected-action groups: entry (previous state flat or gap),
continue, reverse. Also allselected and continuations where parent action HOLD.
All-opportunity groups long/short include unselected outcomes. Compare baseline
and state with disjoint groups unchanged, added (old0/newactive), removed,
flipped; report gross/funding/fee/crossing/net deltas at BOTH costs. Unchanged
actions may have different attributed costs from neighboring changed actions.
No averaging across folds unweighted: pooled statistics use concatenated arrays.
Empty groups have n0 and null means/errors, never fabricated zero evidence.

Reconcile all selected scores and realized arrays to v4.71, and both-cost fold
and pooled deltas to saved results. Save explicit decomposition arrays, groups
and summaries. Separately describe already-known calibrated4hfold2 episode,
without choosing new rules. Preserve all failed gates; no promotion or training.

Review existing v4.37-40/v4.68 learning reports and current architecture as
recorded evidence only; do not imply these reports prove market capacity is
sufficient or rerun their artifacts. Tree forecast errors cannot identify a
neural-network depth defect. Recommend a further experiment only if evidence
justifies it, rather than automatically generating another research loop.

Tests: literal both-side/resizing/gap/flip cancellation against standalone signed
orders; error identities; selection masks disjoint/complete; empty and invalid
inputs; synthetic full write/replay/tamper refusal. Pin immediate parent files
and its referenced source/data hashes; preserve pinned ancestors. Run focused
and full tests, exact replay, independent source/result review. No profit claim.

# Single recency comparison on reused TRAIN

Motivation: v4.57 transfer fails before costs, v4.58 predictive errors, and
v4.59 score/outcome relationships vary across historical folds. Test one
specific hypothesis: limiting stale history improves this fixed Tree60 recipe.
This is an exploratory follow-up motivated by development evidence, NOT a
fresh test or claim that drift caused losses.

ONE new arm: trailing365calendar days (35040 contiguous15m bars) before EACH
fit boundary. Intersect the parent's existing eligible train-index array with
index>=boundary-35040, preserving stride/targets and t+1+h<boundary. No recency
weights, window alternatives, threshold changes, feature changes or seeds.
Baseline: saved expanding-history Tree60 from v4.53, never refit or reselected.
Both1h/4h,3outerfolds,2innerwindows plusouter per fold =18multioutput fits,
36scalar estimators. Same features60, contiguousfloat64 input, model factory,
targets[G,F], seed42settings, lowcost inner selection and1/5bps cost reporting.
Outer decision is saved before fitting/loading outer prediction outcomes.

Compare all fold/pooled trade counts, net sums/net per opportunity, components,
gross/funding/net MSE versus frozen full-history baseline; report HOLD too.
An exploratory improvement screen requires >=20selected trades EACH fold,
positive EACH fold at BOTH costs, higher pooled selected net than baseline at
BOTH costs, and lower pooled gross MSE. Report every failed condition. This
screen may reject promising but sparse results; it is not statistical proof.
No validation/test/September evaluation regardless of result in this module.
No deployment, collection, PPO or automatic window optimization.

Save training membership, input/target alignment, models, predictions,
decisions and output hashes. Verify exact parent rows/labels before subsetting,
replay saved models without fits; both costs use unchanged actions. Existing
five-hour/20-minute cooling if due. Refuse overwrite; fullsuite and exactreplay.

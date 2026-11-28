# v4.42 delayed-target comparison — frozen before fitting

Implements the user-approved v4.41 next_comparison.md without production edits.
Original labels close[t]→close[t+h]; aligned labels close[t+1]→close[t+1+h].
All entries/exits remain delayed t+1/t+1+h. Two fixed estimators (current60
Ridge, combined301 Tree), real and paired shuffled controls, horizons4/16/48,
three existing TRAIN outer folds, two earlier inner fits and one outer fit:
216 fits total. Same numeric hyperparameters and shuffled seeds as ancestors.

Common stride5 training anchors start48; both targets require t+h+1<boundary.
Use original v4.27 inner-window boundaries without moving them after purging.
Reject any discontinuous15-minute TRAIN timeline/nonfinite price or funding
cash rather than silently changing the scoring population. Keep original
scoring indices and1/5bps cost arrays exactly equal to saved v4.27 arrays.
Historical funding conventions and5bps taker fee/leg unchanged. Hypothetical
crossing, fixed notional, no portfolio/leverage/actual-fill claim.

Fit each scaler/model only on earlier common rows. Write each threshold
decision before predicting that model's outer window. Inner selection uses
net at1bp crossing, threshold grid0/10/20/40/80, positive net and>=20 trades in
BOTH earlier windows; else HOLD. Ties choose the larger threshold. Stress
uses identical selected actions at5bps. No adaptive changes or best-horizon
selection. Shuffle paired two-direction labels with identical permutation
indices between target recipes. Save common membership and both labels.

Exact inherited outer screen per model/horizon/cost: each fold positive net
and>=20 trades; pooled net strictly greater than matched shuffled selected
net AND own threshold-zero net. Candidate passes only if both costs pass.
Record aligned-minus-original paired deltas separately; do not substitute
relative improvement for passing. TRAIN is repeatedly researched, so even a
pass only motivates a separate confirmation protocol. Protected test unused.

Forecast metrics use delayed truth for BOTH recipes: MSE, a common aligned
training-mean baseline, Pearson/Spearman correlation, mean prediction
and direction accuracy. Cost metrics include selected/zero net per opportunity,
net per trade, HOLD fraction and gross/fees/crossing/funding decomposition.
Labels remain gross directional targets; this isolates timing, not net-label
refitting. Current labels need not predict funding/cost variation directly.

Verify all216 saved models reload to exact predictions, membership/endpoint
purges, causal feature construction, threshold decisions and screens. Compare
old scoring/payoffs exactly, independently reconcile selected ledger costs,
record hashes of inputs/source/runtime/results. No pinned parent-source edits.
Single run lock and one CPU thread,5h/20m ActiveBreaks if needed. Failures kept;
no automatic retry with new seeds or larger budget. Collector continues.

If alignment fails the screen or only reduces loss, close this branch with a
negative result. Do not retune horizons/thresholds or start a2M PPO batch.

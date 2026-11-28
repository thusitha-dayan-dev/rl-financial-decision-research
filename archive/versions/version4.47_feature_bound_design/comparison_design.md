# Controlled post-standardization feature bound comparison

Status: design complete, not implemented, no fits. Motivated by prior outcomes
and feature-only range inspection; this is exploratory on repeatedly used TRAIN.

## Single question and intervention

Does a fixed bound on fold-standardized input features improve the delayed
current60 Ridge forecast and cost-aware entry decisions relative to its matched
unbounded baseline? It tests this one representation, not all normalization,
feature selection, architectures, or the original PPO optimizer.

Two pipelines:

1. StandardScaler fitted on that training fold -> Ridge(alpha=10).
2. The same training-only StandardScaler -> elementwise clip[-5,+5] ->
   Ridge(alpha=10).

Apply clipping to BOTH fitting and scoring inputs. No clipping of labels or
predictions, no restandardization after clipping, no bound tuning, and no changes
to production feature engineering or environment clipping. Clip5 is a fixed
engineering sensitivity level, not an estimated optimal cutoff. Identical
feature order, float64 inputs, target arrays and Ridge hyperparameters. Both
LONG/SHORT targets use the inherited two-output format to permit exact baseline
reproduction; scalar forecast remains (LONG prediction - SHORT prediction)/2.

## Data and budget

Reuse only historical TRAIN and exact v4.42 aligned Ridge rows: horizons4/16/48
bars (1/4/12h), three existing outer folds, each with its two original earlier
inner windows and one outer fit. Training anchors first48/stride5, endpoints
strictly t+1+h < fitting boundary. Use saved inner/outer indices, do not recompute
approximate55/70/85% boundaries from v4.46. Reject discontinuities/nonfinite
inputs; do not remove different rows in different arms.

Two representations x two controls(real/shuffled) x three horizons x three
outer folds x three fitting stages =108 fits total. Current60 Ridge only; no
combined Tree, L2, output calibration or extra seeds. Shuffles exactly match
v4.42: inner seed42+(fold-1)*2+j, outer seed42+fold-1. The same row permutation
is shared across representations. Scalers see the same feature matrix for both
label controls and never see scoring data during fitting.

Budget is one attempt, excluding repairs for verified implementation errors.
No new model fit after inspecting results to change thresholds, cutoffs or
horizons. One CPU thread; preserve5h/20m cooling for any unexpectedly long run.
Write unique outputs, refuse overwrite, pin source/runtime/TRAIN and parents.

## Targets, decisions and costs

Use aligned target close[t+1] to close[t+1+h], predict at completed t. Reuse
v4.42/v4.27 scoring membership and exact saved payoff arrays. Hypothetical
crossing1 and5bps/leg, taker5bps/leg, historical funding unchanged; no maker
assumption, leverage, compounding or actual-fill claim.

Each representation/control independently chooses from existing threshold
grid0/10/20/40/80 using ONLY its two earlier inner predictions. Both windows
must have positive net at1bp crossing and >=20 trades; otherwise HOLD. Choose
highest pooled inner net per opportunity; ties larger threshold. Freeze/save
threshold BEFORE outer model predictions/evaluation. Apply identical outer
actions at the5bps stress cost. Report zero-threshold diagnostics alongside
selected decisions, without using them to pick an alternative strategy.

Baseline must reproduce existing aligned Ridge real/shuffled predictions,
thresholds and ledgers for every stage/cost. Any mismatch is a run-integrity
problem to resolve before interpreting bounded-arm outcomes, not permission
to silently replace the parent. Scalers for both representations must match;
differences in bounded predictions should result only from clipping and refit.

## Required reporting and decision

Report every fold/horizon/control. Forecast MSE vs own earlier training mean,
Pearson/Spearman correlation, direction accuracy, forecast magnitude; feature
clip cell/row fractions in training and scoring; gross, fees, crossing, funding,
net/opportunity and trade, counts/directions/HOLD. Keep units fixed-notional bps
and report paired bounded-minus-baseline deltas. No averaging different holding
horizons into a portfolio. Report how many selected trades coincide with a
clipped scoring row as descriptive attribution, not a new trade filter.

Numerical improvement alone is not a profitable candidate. For each horizon,
an exploratory lead requires bounded real positive net and>=20 trades in ALL
three outer folds at BOTH costs, pooled selected net greater than its paired
bounded shuffle AND unbounded real selected net AND its own zero-threshold net,
and pooled MSE below the unbounded real baseline. Do not promote a single
positive fold or select a best horizon after failed screens. This conservative
screen is an engineering rule, not significance or proof of no possible edge.

If the screen fails or only reduces loss, close this bound test. Do not search
more clip levels or expand PPO training. A pass permits designing a separately
reserved confirmation, not deployment, protected-test access or profitability
claim. A rejected/constant/no-trade outcome is reported honestly.

## Implementation and verification checklist

Create an isolated new experiment module and tests; reuse pure inherited
index/target/payoff functions without editing pinned parent modules. Keep
serializable scaler/bound/Ridge components with stable import paths.

Tests before market fit: exact clipping limits and unchanged in-range inputs;
training/scoring symmetry; scaler training-only and constant feature handling;
strict endpoint purge and saved membership; same shuffle and paired rows;
no-bound baseline parity on synthetic data; no output overwrite; incomplete
run detection; future-feature/label prefix invariance; exact model reload and
tamper rejection; threshold decisions unaffected by future outer labels;
cost and funding boundary arithmetic.

Run full applicable suite, independent code review, then one market attempt.
Reload108 saved pipelines; reproduce every prediction, selection, membership,
label and metric; reconcile scalar cost ledgers independently and verify hashes.
Record no collector restart, production config changes or protected-data reads.

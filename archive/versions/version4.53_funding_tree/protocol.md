# v4.53 matched nonlinear funding-input comparison

Authorized question: do the two causal funding inputs add usable nonlinear
predictive value? The matched contrast is Tree60 versus Tree62, not Tree62
versus Ridge60 alone. Earlier Tree work used different representations or
targets; this study retains the exact v4.52 rows, G/F targets, decisions and
execution costs. Prior Ridge results are contextual, not the matched control.

Before any market fits, freeze these settings inherited from the existing
v4.15 tree factory: HistGradientBoostingRegressor, max_iter100, max_leaf_nodes7,
min_samples_leaf64, l2_regularization10, learning_rate0.05, early_stoppingFalse,
random_state42. MultiOutputRegressor fits G and F separately, n_jobs1. No
external scaler (as in existing Tree recipe); internal binning learns only
from training data. No sweeps or tree-setting changes after results.

Four arms: tree60, tree60_shuffled, tree62, tree62_shuffled. Each predicts
[gross delayed price return G, signed future funding cost F]. Shuffles jointly
permute both target columns with identical permutations across representations:
inner42+(fold-1)*2+j; outer42+fold-1. Same data/membership/targets across all arms.
Four arms x3 horizons(4/16/48 bars) x3 folds x3 stages =108 multi-output fits,
216 scalar-output estimators. This is not108 PPO training runs.

Features reuse v4.52 exact60/62 arrays; funding rate/age from known settlement
strictly earlier than decision candle, one15-minute publication delay assumed.
Missing/stale data fail closed. No future rates or marks are input features.
Reconstruct and verify all input arrays/source-event indices and G/F targets.
Training endpoints t+1+h strictly before each fitting boundary. Same outer
windows/scoring indices and inherited ledger including5bps taker/leg and
crossing1/5bps/leg. No new data, collector restart or protected holdout reads.

Net action values use v4.50 algebra at1bp crossing. This is an execution
value transformation of G/F predictions; unlike Ridge, direct nonlinear net
target fitting is NOT claimed equivalent. Keep both values; tie HOLD, maximum
must exceed margin0/10/20/40/80. Each arm independently selects only on both
earlier inner windows:>=20 trades, positive net in each, maximize pooled net
per opportunity, higher-margin tie break, otherwise HOLD. Persist all four
decisions before outer-stage arrays/models/outcomes. Same actions under stress
costs. Report selected and zero-margin results; no retrospective promotion.

For each horizon, Tree62 must have>=20 selected trades and positive net in
each of3 folds at BOTH costs; pooled selected net must strictly exceed Tree60,
both shuffled controls and its own zero-margin net at BOTH costs. Pooled
two-action net MSE at1bp must improve over Tree60. All horizons reported;
none selected after inspection. Tree60 results are also reported, but are not
automatically promoted if Tree62's incremental-feature screen fails.

Report pooled and per-fold G error vs training mean, F vs zero/training mean,
net error, directions/HOLD, thresholds, all signed costs, net per opportunity
and per trade. Fixed notional bps are not account returns. If all horizons
fail, close this exact nonlinear feature comparison; no retuning or PPO batch.
A pass only justifies separate confirmation design. Repeated TRAIN research,
one shuffle, correlated examples, historical proxies and unmeasured publication
latency limit inference. No claim of profitability or universal absence of edge.

Verification: tests first; independent code review and full tests before fits.
Synthetic real Tree recipe checks nonlinear signal learning and joint shuffles;
full orchestration tests enforce causal selection, inherited input parity,
saved reload, future-prefix invariance, no-overwrite and tamper rejection.
After fitting reload108 wrappers/216 estimators and reproduce every prediction,
decision and result; independently reconcile144 scalar ledgers and all funding
labels; check recursive pins and all artifacts; deterministic paired report
and independent result review. One CPU thread;5h/20m cooling when due.

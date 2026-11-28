# Historical settled-funding INPUT comparison

Status: selected design, not implemented or fitted. Follows v4.50 closure;
does not reopen its target-only hypothesis or change its failed result.

## Intent and evidence

User objective: seek a model with reproducible net trading value. Prefer a
small falsifiable historical comparison to another PPO batch or live wait.
Current60 has no funding input. Funding execution columns are deliberately
removed in CryptoTradingEnv, protecting against future settlement leakage.
This exclusion is correct for unrealized future settlement values; it does
not prevent a separate causal feature from a PAST published settlement.

v4.50 fitted future funding cost from current60 only. v4.30/32 tested a fixed
settled-funding contrarian entry rule, which was positive pooled but fragile
and failed its promotion gate. Neither is a learned current60-versus-current62
input comparison on identical fixed-horizon targets and net decision rules.

No-fit audit: 132938 TRAIN candles, 4155 settlements; all 27 existing stage
memberships support the proposed inputs. Training stages have 1369–3530
distinct source events and scoring stages 304–707. These counts are NOT
independent sample sizes or proof of statistical power. The audit scores no
new outcomes and fits no market model. Its saved source/runtime/data pins
and 300 parent output hashes verify.

Alternatives considered: more target-only/optimizer tuning lacks a new
mechanism in present evidence; short collected L2 has already failed its
quality/adequacy gate; a new exit/feature sweep would add many degrees of
freedom. Two causally observed funding columns form a smaller, available
information change. Availability is evidence for feasibility, not profitability.

## Single feature intervention

At completed decision candle t, let k be the most recent stored settlement
index STRICTLY LESS than t. Add:

1. last_settled_rate_bps_lag1 = 10000 * stored rate[k].
2. hours_since_known_settlement = (t-k)/4 for contiguous 15-minute candles.

This waits one full candle after the scheduled boundary. The source builder
only accepts actual funding timestamps within less than one minute after
that boundary, but historical API publication latency was not measured.
The 15-minute publication delay remains a simulation assumption, inherited
from v4.30, not a guaranteed exchange publication SLA. Age is measured from
the stored boundary, not the exact millisecond timestamp.

No future event time, future rate, future mark, backward fill, target or
outcome-derived statistic enters inputs. Before the first known event, input
is unavailable, not zero. All frozen fitting/scoring indices already have
valid history, so no membership changes are needed. Unexpected missing or
noncontiguous data must fail closed, not silently invent a rate or alter rows.
The rate is new observed information relative to current60. Event age also
encodes settlement phase; it is not asserted to be independent of existing
clock features. No other rates/lags/transforms are to be tried in this study.

The new columns pass through the train-only StandardScaler along with
current60, followed by Ridge(alpha=10, unpenalized fitted intercept). No extra
clipping or hyperparameter selection. Fit the scaler only to the stage's
training rows. Existing60 features and their preprocessing remain exact.

## Matched models and fixed fit budget

Reuse v4.50's learned_net current60 predictions (saved v4.42 G and v4.50 F)
as primary baseline. Reuse its cost_aware_gross F=0 arm as an additional
existing reference, so beating the weaker funding predictor alone is not
enough. Replay both baselines exactly; no baseline refit or changed threshold.

New arms:

- current62 REAL: one two-output Ridge predicting [gross G, funding F].
- current62 LABEL-SHUFFLED: same input matrix and recipe; jointly permute
  both G and F training labels using the same permutation. This is a full
  target-signal control, NOT the funding-only shuffle used in v4.50.

Two arms x three horizons(4/16/48 bars) x three folds x three stages(two inner
plus outer) = 54 new multi-output pipeline fits. Targets share input design
and Ridge alpha; outputs are mathematically separable. Synthetic verification
must show paired fitting agrees with separate G/F fits, without performing
extra market fits. Use exact v4.50 G/F target arrays and indices; both predict
the same delayed entry t+1 and exit t+1+h, with strict training t+1+h<boundary.

Inner shuffle seed42+(fold-1)*2+j, outer42+fold-1. No seed search. All score
rows, costs, folds and purge rules identical to v4.50. Save feature values,
their source-event indices, training targets/permutations, predictions,
scalers/models and actions. Keep all results, including failed or HOLD cases.

## Decision and preregistered interpretation

Convert G/F forecasts into both net action values using the v4.50 verified
formula at 1bp crossing. Reject nonfinite forecasts and implied nonpositive
price ratios. Choose the greater action value; equality means HOLD. Trade
only when it exceeds net margin0/10/20/40/80. Select each new arm's margin
using both earlier inner windows (>=20 trades and positive net in each),
maximize pooled inner net/opportunity with higher-margin tie break, else HOLD.
Persist both new decisions before accessing outer forecasts/outcomes.

Same outer actions scored at 1/5bps crossing per leg, 5bps taker per leg and
stored historical funding. No stress-cost retuning. Report selected and
zero-margin diagnostics. Fixed-notional accounting, not portfolio returns.

For each horizon separately, current62 REAL must have >=20 selected trades
and positive net in ALL three outer folds at BOTH costs; pooled selected net
must strictly exceed both current60 baselines, current62 shuffled and its
own zero-margin net at BOTH costs. Its pooled two-action net MSE at1bp must
also strictly improve over BOTH current60 baselines. No cross-horizon winner
selection. All horizon results remain visible.

Report G forecast error versus training mean, F error versus zero and training
mean, net errors, counts/directions/HOLD, thresholds, each cost component,
selected/zero net per opportunity and trade, and paired feature-arm deltas.
Do not interpret net-MSE improvement alone as better funding prediction.
Do not attribute stronger feature performance solely to funding carry:
price and funding cash contributions must be reported separately.

This is exploratory repeated TRAIN research. Positive all-fold screens are
conservative engineering rules, not significance or profitability tests.
One shuffle, correlated examples, old market regimes and proxy historical
marks limit inference. Even passing requires separate confirmation design;
no protected test access, deployment or automatic PPO retraining.

If all horizons fail, close this specific two-feature recipe. Do not tune
lags, horizons, thresholds or rates on these outputs to rescue it. Report
what was rejected without claiming all funding information is useless.

## Verification and scope

Before fitting: tests for known-event boundaries, availability delay, rate
sign/units, prefix/future mutation, missing history and invalid inputs;
common membership; train-only scaling; G/F multioutput equivalence; net-gate
and causal threshold order; exact baseline replay; no-overwrite/tamper/partial
run rejection. Full project tests and independent code review.

After fitting: reload54 models and the baseline models, reconstruct features
and source indices, compare every saved target/prediction/action, verify all
parent/current hashes and direct cash/price ledger accounting; report replay
and independent review. One CPU thread, five-hour/20-minute cooling if due.

Production and collectors remain unchanged/stopped. No download required.
Original protected validation/test data and earlier gated confirmation stay
unopened. This design is distinct from execution metadata being mistakenly
fed directly into observations; it never does that.

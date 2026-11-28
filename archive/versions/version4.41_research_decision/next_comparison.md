# Next implementation design: align forecast target and delayed execution

Status: selected for implementation, not implemented or run in v4.41.
No new live data needed. Existing TRAIN data and fixed chronological folds.

Question: does learning the actually simulated delayed price interval improve
the same supervised Trade/HOLD recipe relative to its original target, after
fees, funding and crossing? This resolves a disclosed diagnostic mismatch;
it is not a promised fix for the original PPO model.

## Single planned intervention

At decision index t, horizon h:

- Original target: 10,000*(close[t+h]/close[t]-1), and its negative.
- Aligned target: 10,000*(close[t+1+h]/close[t+1]-1), and its negative.
- Both execute at t+1 and exit at t+1+h using existing v4.27 payoff code.

The future prices are training targets, never input features. Both arms use
features available through completed decision candle t. The15-minute delay is
a defined conservative simulator choice, not a measured exchange latency.

Hold fixed: current60 Ridge and combined301 Tree, horizons4/16/48 bars,
phase-balanced stride5, same model hyperparameters, same outer scoring indices,
earlier inner selection windows, threshold grid0/10/20/40/80bps, HOLD fallback,
paired shuffled controls, fees5bps/leg, historical funding and crossing1/5bps
per leg. Do not add L2 features, change network architecture, tune thresholds
or change exit rules in this comparison.

## Purging and comparison integrity

Use COMMON training membership for both target arms: require t+1+h strictly
before each fitting boundary, plus valid complete underlying intervals.
The original-target baseline must therefore be refit; do not compare a new
aligned model with a cached baseline trained on a different row set and call
it a target-only comparison. Record excluded rows and every label endpoint.

Preserve exactly the old outer scoring observations and both-cost potential
payoff arrays. Inner training purges must use the delayed endpoint too. Select
each arm's threshold on its own two strictly earlier inner windows and write
the decision before outer scoring. Different predictions and selected
thresholds are downstream consequences of changing targets, not extra tuning.
Use identical permutation indices across paired target arms for their shuffled
controls. Fit normalizers/scalers only on that arm's training rows.

Two target recipes x two models x real/shuffled x three horizons x three folds
x (two inner fits + one outer fit) =216 bounded supervised fits. No PPO run.
Pin complete sources/runtime/data/protocol and required parent artifacts first.
Do not launch duplicate jobs; apply existing five-hour/20-minute cooling if due.

## Measurements and stopping decision

Record aligned-target MSE and training-mean baseline, rank/linear associations,
gross price payoff, fees, funding, crossing, net per opportunity/trade, counts
and HOLD fractions. Use the same delayed target for comparable forecast scoring
of both arms, while retaining their training-target definitions in metadata.
Keep fixed-notional metrics distinct from portfolio returns/drawdown.

Retain the conservative earlier operational screen: enough trades (at least20
per fold), positive net in each of three folds at both declared costs, and
comparison with matched shuffle/baseline. Document exact inherited screen
implementation before running; do not change criteria after seeing results.
Passing supports further reserved-data confirmation planning only, not promotion
to production or permission to consume the protected final test.

If aligned labels only reduce losses or fail the screen, stop this target-alignment
branch. Do not extend budgets, choose a favorable horizon/threshold afterwards,
or launch another2M PPO run. Return to a separately justified economic hypothesis
or properly powered feature study. Retain the separate frozen funding lead and
ongoing live-data quality work regardless of this result.

## Required verification before accepting results

Unit/regression checks: hand-calculated delayed labels; no input future leakage;
strict delayed endpoint purge; identical pair membership; complete candle/funding
intervals; immutable scoring windows; identical payoff arrays; thresholds using
only earlier windows; control permutations; fee/funding ledger reconciliation.
Use synthetic fixtures first, including boundaries where the extra delayed bar
changes eligibility. Reload saved models to reproduce predictions and metrics;
hash outputs and keep all cases, including failures. Record TRAIN reuse and
that validation/test were not read. Preserve collector and original artifacts.

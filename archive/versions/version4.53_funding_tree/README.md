# v4.53 — matched nonlinear funding-input comparison completed

Ran the authorized comparison once with the existing fixed Tree recipe:
60 versus62 features, real and jointly shuffled G/F targets.108 multi-output
wrappers contain216 scalar estimators. Same v4.52 historical TRAIN membership,
delayed entry/exit, fee/funding costs, inner-only decisions and stress actions.
No new data, collector restart, PPO training, protected test access or orders.

## Findings

All three prespecified incremental-feature screens fail. This is not uniformly
negative evidence: causal funding inputs materially improve the tested Tree
funding forecast, while trading benefits are inconsistent and sparse.

| Horizon | Tree60 trades | Tree60 net/op1bp | Tree60 net/op5bp | Tree62 trades | Tree62 net/op1bp | Tree62 net/op5bp |
|---|---:|---:|---:|---:|---:|---:|
| 1h | 48 | +0.111041 | +0.085328 | 39 | +0.090192 | +0.069287 |
| 4h | 63 | +0.554087 | +0.419271 | 41 | +0.035129 | -0.052510 |
| 12h | 0 | 0 | 0 | 9 | +0.847760 | +0.789510 |

Units: pooled fixed-notional bps per scoring opportunity (HOLD included), not
account return percentages. Taker5bps/leg, crossing1/5bps/leg and historical
signed funding. Simulation does not establish executable fills.

Tree62 funding MSE is approximately51.1%,52.1%,53.0% below zero-funding
prediction at1h/4h/12h, and below training-mean funding and Tree60 at all three.
This is an observed prediction improvement in repeatedly researched TRAIN,
not a confirmed out-of-sample profitability result. The gross price-return
MSE of both REAL Tree arms remains worse than the training-mean baseline at
all three horizons. Better funding prediction need not overcome price risk.

Tree62 fold evidence:

- 1h:39 trades, all in fold2; folds1/3 HOLD. Positive at both costs, but pooled
  performance is below Tree60. It does not demonstrate a funding-input benefit.
- 4h:fold1 HOLD;21 trades in fold2 lose at both costs;20 trades in fold3 gain.
  Pooled lower-cost positive turns negative at stress costs and trails Tree60.
- 12h:only9 trades in fold2, folds1/3 HOLD. Both costs positive, but well below
  the registered20-per-fold count requirement. The shuffled control also has
  positive results from16 trades, all in fold2. Neither is promoted.

Tree60 positive observations are retained:1h trades8/40/0 and4h trades0/41/22
across folds. They fail the conservative all-fold count requirement. These are
unconfirmed observations, not discarded merely because the primary feature
screen failed, but no Tree60 promotion or new strategy selection is authorized
by this experiment's screen. A later confirmation proposal would require a
separate protocol; protected data remain unopened.

The all-fold-positive rule is a conservative engineering screen, not proof
that a strategy failing it can never have positive expected return. Reused
TRAIN, correlated examples, one shuffle, proxy marks and unmeasured funding
publication latency limit inference. No claim of statistical significance.

Complete12 pooled rows,36 fold/arm rows, both cost cases, selected/zero-margin
diagnostics, G/F/net errors, HOLD fractions, per-trade results, all cost
components and54 paired deltas: [paired_results.md](paired_results.md) and
[paired_results.json](paired_results.json).

## Verification

- Four focused tests, including nonlinear-cue learnability and full synthetic
  108-wrapper orchestration, passed. Full278-test suite passed.
- Independent pre-run review found no fitting-method blocker; expanded report
  coverage as requested and reviewer tested it synthetically before fitting.
- Frozen parent arrays reconstructed exactly in all27 stages:60/62 inputs,
  source-event indices, G/F targets and truth. Shared shuffle permutations.
- Reloaded108 wrappers/216 estimators; all predictions/decisions/results exact.
- 144 independent execution ledgers and458771 direct funding-label checks.
- 354 run artifact hashes plus recursive source/data/runtime pins passed.
- Independent post-run review reconciled36 prediction/error cases,144 action-cost
  summaries,12 pooled groups,54 paired deltas and all three screens; no blockers.
- Paired report replay exact. Existing NumPy/joblib deprecation warnings are
  present; final tests pass.

Fit plus initial replay took117.16 seconds, excluding tests, hashing and final
reporting. No cooling break was due. Collector remains stopped and production
sources unchanged. Tree G/F-to-net transformation is not claimed equivalent
to fitting nonlinear net targets directly.

## Decision

Close this exact matched Tree60/62 feature comparison without tuning new tree
settings, lags, rates, thresholds or horizons on its results. Preserve the
improved funding-prediction finding and unconfirmed positive Tree observations.
Do not start a2M PPO batch or claim the original negative-performance cause
has been fixed. No user training command is needed.

Optional verification only (completed run refuses overwrite):

```powershell
python experiments/funding_tree.py verify
python scratch/v453_report.py --verify
```

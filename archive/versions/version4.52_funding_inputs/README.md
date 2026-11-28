# v4.52 — causal funding input comparison completed

Implemented and executed the approved v4.51 design once. Added only the last
known settled funding rate and age since that settlement to current60 inputs.
The rate is delayed a full15-minute candle. Trained54 paired-output Ridge
pipelines (real and joint-G/F-label shuffle); reused current60 baseline models.

## Outcome

All three registered exploratory screens failed. New inputs reduce prediction
errors relative to the fitted current60 models and reduce selected losses at
4h/12h, but do not produce a qualifying profitable candidate.

| Horizon | Current60 learned-net net/op at1bp | Current62 net/op at1bp | Current62 net/op at5bp | Current62 selected trades |
|---|---:|---:|---:|---:|
| 1h | 0 | 0 | 0 | 0 |
| 4h | -0.871687 | -0.126060 | -1.192345 | 498 |
| 12h | -5.340990 | -2.105130 | -2.965793 | 134 |

These are pooled constant-notional bps per opportunity, including HOLDs, not
portfolio return percentages. Costs:5bps taker fee per leg,1/5bps crossing per
leg and signed historical funding. Actual fills are not established.

The1h arm is HOLD in every fold. At4h and12h all selected trades occur in
fold1, which loses under both cost assumptions; folds2/3 HOLD. The pooled
figures average those losing trades with the HOLD opportunities, so the small
4h pooled loss must not be described as profitability across three folds.

Compared with current60 learned funding, funding MSE improves at every horizon,
but remains worse than forecasting ZERO funding in all three. Gross-return
MSE remains worse than the training-mean baseline at every horizon. Thus lower
errors relative to the prior model alone do not establish usable forecast skill.
The two-action net MSE improves over both current60 baselines but the economic
screen still fails.

The12h full-label shuffle has a positive pooled value from only15 trades in
fold3. It fails the minimum-count/all-fold requirements and is not a promoted
strategy. This control permutes BOTH G/F targets, unlike v4.50's funding-only
shuffle. No favorable arm, horizon or threshold was selected after outcomes.

Complete fold/cost/mode accounting, errors, directions and54 paired deltas:
[paired_results.md](paired_results.md), [paired_results.json](paired_results.json).

## Integrity and verification

- Full274-test suite and six focused tests passed after final changes.
- Independent pre-run review identified an ordering-compliance issue: parent
  results were loaded early for later parity, although they never fed threshold
  selection. A failing regression now enforces all decisions before those
  payloads are read. Pinned structural-only topology replaces early result
  reads. Reviewer verified the correction before any market fit.
- Synthetic full parent/new execution checks exact baseline parity, delayed
  feature causality, future-prefix invariance, joint target permutation,
  train-only scaling, saved reload and tamper/partial/no-overwrite guards.
- Final replay:54 new pipelines plus54 baseline pipeline loads;54 exact baseline
  prediction cases and18 exact baseline outer result rows.
- 144 independent scalar ledgers,54 affine coefficient checks and458771
  direct funding-label cash-slice checks passed.
- All354 completed-run artifact hashes and recursive source/data/runtime/design
  pins verified. Report replay exactly matches12 pooled arms,54 deltas and36
  fold/arm cases. Full62 inputs and known-event indices are saved per stage.
- Independent post-run review reconciled36 prediction-error cases,144 cost
  decompositions,12 pooled rows,54 deltas and all three screens; no blockers.
- Existing NumPy/joblib deprecation warnings remain; no failed final tests.

The run's fit plus initial replay took24.45 seconds, excluding development,
tests, preflight hashes and final reporting. No cooling break was due.
Production/PPO and the collector were unchanged; collector remains stopped.
No protected validation/test or gated confirmation data used. No downloads or
live orders. Historical publication delay and settlement/mark conventions
remain assumptions documented in the frozen design.

## Decision

Close this exact two-feature/Ridge recipe under its registered budget. Preserve
the measured improvements as findings, but do not add this recipe to PPO or
run another2M batch on this evidence. Do not tune new lags, rates, thresholds
or horizons to rescue these results. This does not prove every funding feature
or other algorithm useless; it also does not establish missing funding inputs
as the cause of the original PPO's negative returns.

No training command is required from the user. Optional verification only:

```powershell
python experiments/funding_inputs.py verify
python scratch/v452_report.py --verify
```

The completed registered run refuses overwrite.

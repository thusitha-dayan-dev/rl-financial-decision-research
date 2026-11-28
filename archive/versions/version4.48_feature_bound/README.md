# v4.48 — bounded standardized-feature comparison completed

Implemented and ran the user-approved v4.47 design:108 Ridge fits, original
versus clip[-5,+5] after fold-only StandardScaler, matched real/shuffled labels,
three horizons and three chronological TRAIN folds with two inner windows each.
Accepted immutable run: `registered_run`. No extra seeds, threshold grids,
feature subsets, collector restart or protected test evaluation were added.

## Result and decision

Bounding standardized features modestly improves pooled forecast MSE at all
three horizons, but fails the complete trading screen at ALL three horizons
and BOTH costs. No profitable candidate or production patch is justified.
Close this fixed-bound research branch per the agreed stopping rule; do not
search more clip levels on these folds or launch another2M PPO batch.

| Horizon | Unbounded MSE | Bounded MSE | MSE reduction | Unbounded / bounded trades | Net/op at1bp, unbounded / bounded | Net/op at5bps, unbounded / bounded |
|---|---:|---:|---:|---:|---:|---:|
| 1h | 3423.777 | 3416.088 | 0.225% | 3 / 3 | +0.00765 / -0.00266 | +0.00604 / -0.00427 |
| 4h | 12736.608 | 12732.369 | 0.033% | 578 / 559 | -1.09980 / -1.22235 | -2.33736 / -2.41910 |
| 12h | 39682.555 | 39475.318 | 0.522% | 415 / 359 | -7.51382 / -7.31605 | -10.17853 / -9.62053 |

MSE is bps squared. Net/op is fixed-initial-notional bps per scoring
opportunity, NOT account return percentage. Selected actions at both costs
are identical. Costs include taker5bps/leg, indicated crossing per leg and
historical funding. Horizons are separate studies and are not pooled into
a portfolio. Historical TRAIN has been repeatedly examined.

The1h unbounded positive totals come from only THREE trades in fold2; the
other folds HOLD. That was already insufficient before clipping. Bounded1h
still takes three trades and loses. The4h bounded fold2 case becomes positive
at low cost but has only eight trades; fold1 loses and fold3 HOLDs. The12h
bounded threshold in fold1 changes from0 to10 using its EARLIER inner windows,
reducing trades415 to359 and reducing loss. This is not post-outer retuning.

In six of nine real fold/horizon cases MSE decreases; three worsen. All three
pooled errors improve only slightly. The result establishes that this fixed
bound is not enough to restore stable cost-adjusted performance in these
recipes. It does not establish that every possible normalization is useless,
that L2 is useless, or that clipping was the original PPO failure mechanism.

Full18 real/control paired deltas are in [paired_results.md](paired_results.md)
and `paired_deltas.json`. They include bounded-minus-unbounded MSE/net, old/new
thresholds/trade counts, and selected trades coinciding with clipped scoring
rows. Full feature clipping rates, forecast correlations, direction accuracy,
gross/fees/crossing/funding, HOLD fractions and shuffles are in the saved
`registered_run/results.json`. A selected trade on a clipped row is attribution,
not a separately tested trading filter; refitting can also change unclipped rows.

## Verification

- Five new synthetic tests, full project suite261 tests passed before fitting.
- Independent read-only pre-run review found no blockers and independently
  reran all five tests. It checked the nine saved outer endpoint bounds.
- Exactly108 market fits; no failed attempt or additional tuning fits. The
  runner's fit plus first replay phase completed in24.17seconds; this excludes
  recursive preflight checks, later final replay, implementation and reporting.
- All108 saved pipelines reloaded with exact predictions, train/test membership,
  target arrays, permutations, clipping masks, threshold decisions and metrics.
- All54 unbounded inner/outer prediction cases exactly reproduce v4.42 aligned
  Ridge real/shuffled outputs. Original outer forecasts, thresholds and cost
  metrics also match. Scaler mean/scale/variance match parent scalers exactly
  for both representations and all stages.
- Matching scoring payoffs reproduced inherited arrays;144 selected/zero
  scalar ledger cases independently reconcile gross, fees, crossing, funding
  and net. Units and historical settlement convention were preserved.
- Post-completion verification checked255 artifact hashes plus recursive parent
  source/data/runtime contracts. `initial_verification.json` correctly reports
  zero artifact hashes because it precedes completion; use the separate
  `final_verification.log` for the final255-hash verification.

Upstream Joblib/NumPy shape deprecation warnings remain; exact reload passed.
No production environment/network/config, pinned parent or collector file was
edited. The collector and dashboard remain stopped as requested. Historical
protected validation/test datasets were not evaluated. No real orders.

Implementation: `experiments/feature_bound.py`; tests: `tests/test_feature_bound.py`.
Report generator: `scratch/v448_report.py`. The completed default output cannot
be overwritten. The user has no pending training command for this comparison.
Replay only, without fitting:

```powershell
python experiments/feature_bound.py verify
```

The bounded comparison is finished. Another normalization tweak is not supported
as an automatic next step by these results. Any further predictive experiment
needs a distinct economic/feature hypothesis and a separately specified
confirmation plan; do not use these repeated TRAIN trials as evidence of
future profitability or silently open the protected test to find a winner.

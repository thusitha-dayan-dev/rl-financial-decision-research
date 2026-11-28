# v4.50 — funding-target comparison completed; hypothesis closed

Implemented and ran the frozen v4.49 design once: 54 funding Ridge fits,
27 reused real gross pipelines, three horizons, three chronological folds,
two inner windows per fold. No new gross fits, PPO batch, collector restart,
protected validation/test access or real trades. Collector remains stopped.

## Result

All three predeclared exploratory screens failed. The learned funding component
does not justify promotion into PPO or further tuning of this same comparison.

| Holding horizon | Cost-aware baseline net/op, 1bp | Learned net/op, 1bp | Learned net/op, 5bp | Learned trades |
|---|---:|---:|---:|---:|
| 1h | 0 | 0 | 0 | 0 |
| 4h | -1.204584 | -0.871687 | -1.967948 | 512 |
| 12h | -5.479700 | -5.340990 | -6.335714 | 155 |

Units are bps per scoring opportunity at constant notional, including HOLD
opportunities; these are not percentage account returns. Crossing is per leg;
taker fees remain 5bps per leg and signed historical funding is included.

The 1h result is entirely HOLD, not demonstrated profitable trading. Learned
4h and 12h trade only in fold 1, which loses at both costs; folds 2 and 3 HOLD.
Pooled losses shrink versus the cost-aware baseline, but this fails the screen.
The 4h funding-label shuffle even has less loss than the real funding model.

Funding MSE is worse than BOTH zero funding and training-mean funding at all
three horizons. Versus zero it is approximately 44.8%, 153.0% and 273.7% worse.
The small 12h net-MSE improvement therefore does not demonstrate funding
predictability; funding corrections can partially offset gross forecast errors.

The gate and learning effects were separated. In 12h fold 1, changing from the
legacy gross gate to the cost-aware gate reduces loss by 6.102370bps/opportunity
at 1bp crossing; adding learned funding reduces it by only another 0.416129.
The final fold still loses. These effects must not all be attributed to new
predictive information.

Complete results, all folds, both costs, threshold-zero diagnostics, costs,
direction counts, prediction errors and paired attribution are in
[paired_results.md](paired_results.md) and [paired_results.json](paired_results.json).

## Verification

- 7 focused tests and full 268-test suite passed.
- Independent pre-run code review and post-run result review found no blockers.
- 54 funding pipelines and 27 saved gross pipelines reloaded and replayed.
- 108 independent scalar ledgers, 81 affine coefficient checks.
- 458,771 training/scoring funding labels checked against direct cash slices.
- 300 completed-run artifact hashes verified, plus recursive parent source,
  dataset, runtime and design fingerprints.
- Report replay exact: 9 pooled arms, 18 deltas, all 27 fold/arm results.

Synthetic integration tests also enforce decision persistence before outer
evaluation, invariance to later unused data and rejection of changed predictions.
Existing NumPy/joblib deprecation warnings remain; there were no failed tests.
The registered run's fit plus initial replay took 25.38 seconds; this excludes
development, preflight hashing, full tests and final verification/reporting.

## Decision and commands

Close this fixed-endpoint Ridge net-target/fee-only hypothesis under its
registered budget. Do not add thresholds, seeds or cost variants to rescue it,
and do not start another 2M PPO run from these results. This does not prove all
funding signals or other algorithms impossible, nor identify a profit-restoring
bug in the original PPO. A subsequent research proposal must change the actual
information available or the entry/exit economics and distinguish itself from
the already completed experiments before fitting again.

No user training command is needed. To reproduce verification only:

```powershell
python experiments/funding_target.py verify
python scratch/v450_report.py --verify
```

The registered `run` output is complete and intentionally refuses overwrite.

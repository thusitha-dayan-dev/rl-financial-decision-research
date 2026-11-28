# v4.99 — Tree-capacity result and terminal-status repair

2026-10-13. All twelve registered two-leaf scalar estimators finished. Scoring, saved-model replay and independent numerical verification completed. Fixed scientific decision: **NO_GO**. This exact capacity intervention is closed; do not repeat it with another leaf count, seed, threshold or longer budget.

## Result

| Model | Apparent fit skill | Outer pooled skill |
|---|---:|---:|
| New two-leaf tree | 2.0519% | -0.2062% |
| Frozen seven-leaf tree | 10.6871% | -0.1931% |
| Shuffled two-leaf control | -0.0158% | -0.1781% |
| Shuffled seven-leaf control | -0.4636% | -0.9353% |

These are squared-error skill percentages against the fixed fit-mean reference, not profit percentages. Reducing interaction capacity did not improve pooled forecast transfer. Two-leaf outer fold skills were -0.4637%, -0.0859%, +0.4644%; only the third fold was positive. The null veto did not trigger, but required absolute skill and real-minus-null/baseline improvements failed.

The fixed two-leaf entry rule produced187 trades:179 LONG and8 SHORT. Across the same actions, summed net was -753.70 reference-notional bps at1bp crossing/leg and -2250.47bps at5bp crossing/leg, including5bp taker fees/leg and funding. These summed constant-reference-notional units are not compounded account returns. Neither cost scenario passed the economic gate. Seven-leaf comparator net was -520.97 and -3201.19bps respectively: the stump traded less and lost less under stress, but that does not establish a usable lead.

| Fold | Candidate trades | Active weeks | Entry span days | Net at1bp crossing | Net at5bp crossing |
|---|---:|---:|---:|---:|---:|
| 1 |155|14|190.08|-807.09|-2047.67|
| 2 |13|3|43.25|-248.11|-352.06|
| 3 |19|4|180.17|301.50|149.26|

Folds2 and3 failed minimum activity support; fold1 and2 net were negative. The fixed comparator, winner-removal, week-removal and bootstrap economic gates failed. No rule was changed after seeing outcomes.

## Completion versus status error

The run wrote verified completion before a final display-status error: `dict()` received `active_seconds` twice. The exception handler then labeled status incomplete despite saved completion. It occurred after fitting, scoring and independent verification and cannot explain the negative forecasts or economic results.

The one-line fix uses dictionary unpack/override; a regression reproduced the exact failure and the combined66 targeted tests passed after correction. Exact original runner/test/root/status/budget bytes are preserved under baseline and mapped in [parent_integrity.json](parent_integrity.json). No model, prediction, result, original verification, completion or preflight receipt is rewritten. Old source/review receipts remain historical; current root runner/test hashes deliberately differ and are covered by this successor review, not silently substituted into the old preflight.

Training plus runtime verification used228.91 active seconds including preparation. The independent postrun reviewer additionally verified83 completion artifact hashes,143 historical source pins,21 parent entries and12cell identities; repeated the independent saved-array arithmetic for144 metrics,36prediction artifacts,3economic artifacts and2000paired bootstrap draws. It reproduced NO_GO. No new model was fitted or deserialized by that reviewer; functional model replay is inherited from the original verified runtime. See [independent review](independent_review.md) and its [receipt](independent_review.json).

## Current decision

Close the fixed capacity comparison at NO_GO. No new training command or automatic sweep follows. The next research action is a no-fit synthesis of the existing market/target/execution evidence to select a materially distinct, falsifiable hypothesis with its own stop rule, if one is justified. That selection is not completed by this report. Do not repeat the closed entropy/reward/optimizer/calibration/capacity work or open reserved outcomes by default.

This comparison rules out a useful joint lead for this exact7-to2 leaf intervention on reused TRAIN; it does not prove that all feature sets, strategies or RL algorithms are unprofitable. Previous neural NO_GO and PPO sampled-risk failure remain unchanged. No collector restart, protected-data release, live orders or deployment.

[Completed-work ledger](completed_work.md) records status-repair completion and the remaining decision. The [original result](../version4.98_tree_capacity/registered_run/results.json) remains unchanged.

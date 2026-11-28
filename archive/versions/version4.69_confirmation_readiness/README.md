# Confirmation readiness: no eligible run established

The metadata and saved-evidence audit is complete. Neither calibrated horizon
passes its existing development screen. No presently eligible independent
confirmation interval was established in the inspected local sources. Therefore
no model fitting, candidate evaluation, download, collector restart or long
training job was started. The positive 4-hour finding remains exploratory.

This corrects the implication that confirmation is automatically the next
runnable experiment. It is the next scientific objective, but its prerequisites
are not met. User authorization is present; missing permission is not the issue.

## Data use inventory

| Source | Recorded UTC coverage | Status for this candidate |
|---|---|---|
| v4.11 TRAIN, 132,938 rows | 2020-01-27 to 2023-11-11 | Repeated research; not fresh confirmation |
| v4.11 validation, 43,187 rows | 2023-12-13 to 2025-03-06 | Already consumed for development |
| v4.11 test, 49,140 rows | 2025-04-07 to 2026-09-01 | Reserved; development prerequisite not met |
| September reservation | 2026-09-02 to 2026-09-28 | Reserved by another failed-gate hypothesis; not repurposed |
| Prepared L2 capture | 2026-10-02 04:45 to 2026-10-04 07:45 | Already used for exploratory comparisons; original quality gate failed |

The current dataset manifest matches the previously recorded manifest hash,
dates, row counts and stored content hashes. Market parquet files were only
listed/stat'ed; their current content hashes were not recomputed and no rows
were opened. External archive filenames show BTCUSDT 15-minute candles and
funding through August 2026; bookDepth files span January 2023-March 2024. File
presence is not proof of clean, unexamined outcomes, and another feature archive
covering the same price periods does not create a new independent market sample.

The existing historical bookDepth path was also checked against
`versions/version4.9/orderbook_experiment/report.md`: it already compared 60
features with 60+11 depth features. Ridge improved but remained negative and
the tree worsened; neither passed its original screen. Its older execution and
zero-funding assumptions differ from the present candidate, so it is not an
exact test of calibrated 4-hour forecasts or proof that depth is useless.
It does establish that blindly adding the same archive again is not an
unexplored independent-data remedy. Those are percentage-band summaries, not
full historical L2 queues or observed fills. The local archive filenames/size
check found 454 ZIPs totaling 213,008,811 bytes; contents were not reopened.

This is not a complete forensic history of every file or every human access.
Older processed variants have no new verified independent interval established
here. Raw warmup data and embargo gaps are not reclassified as evaluation data.
No online source availability or later-market outcomes were queried.

## Candidate readiness

| Horizon | Fold trades | Stress net, summed constant-notional bps | v4.65 gate | v4.67 descriptive subset test |
|---|---|---:|---|---|
| 1 hour | 0 / 10 / 35 | -546.411 | Fail | Fail |
| 4 hours | 63 / 1 / 18 | +1,236.767 | Fail | Pass |

The audit independently recomputed the saved gate predicates and pooled net
identities. The 4-hour candidate fails the 20-trades-per-fold requirement in two
folds. Its 82 pooled trades do not repair uneven period coverage. Removing its
five largest winners also yields a loss (v4.66), but that sensitivity is not
silently substituted for the original gate. The 3.65% random-control exceedance
rank cannot overrule the failed gate or turn reused TRAIN into confirmation.

## Decision

Do not spend another training batch on this exact failed recipe now. Preserve
its artifacts and the promising 4-hour observation. Do not lower minimum counts,
combine the failed folds, pick a better threshold, select the best fold model,
or repeatedly evaluate consumed validation to manufacture a pass.

A new historical download would not by itself solve the failed development
screen. A genuinely later, adequately supported period could support a separately
declared prospective exploration, but the start/end dates, exact fit/calibration
recipe and evaluation budget must be frozen before its outcomes are inspected.
It would not retroactively pass v4.65 or unlock its reserved test automatically.
No claim that a few additional collection days will suffice is supported.

For continued research, choose a materially different, justified prediction or
execution mechanism and a bounded development experiment, or prepare a separate
prospective study with realistic data/support expectations. Neither alternative
has been demonstrated to work by this readiness audit. Rather than invent a new
model change without supporting evidence, this exact branch is now closed.
The main profitable-model objective remains unresolved.

The conditional design requirements in next_study_boundary.md are preparation,
not a complete registered experiment or a runnable job. No user command is
required and no new training or collection process is running from this work.

## Verification

32 registered artifact hashes from v4.65, v4.67 and v4.68 matched. Saved gate
predicates and pooled results were independently reconciled, and prior/current
dataset metadata agreed. The analysis script only loads saved JSON evidence and
file names/sizes for market data. All checks are recorded in inventory.json.

No production code changed; a new full-suite run was unnecessary for this
metadata/report-only step. The preceding reward audit passed 346 tests. Final
independent review status is in review.md; this document does not substitute
artifact integrity for unobserved-market evidence.

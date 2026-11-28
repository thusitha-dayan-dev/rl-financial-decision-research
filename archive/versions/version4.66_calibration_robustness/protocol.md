# Descriptive robustness of frozen v4.65 calibration

Question: is the exploratory4h gain concentrated in a few trades/time periods,
and did direction choice add value at the selected entry times? Explain the
calibration's action changes. Both1h and4h, original AND corrected included.
No new models, recalibration, action rules, cutoffs, shuffles or raw data pages.
The v4.65 failed progression gates remain failed, regardless of these results.

Use saved v4.65 indices/actions and frozen v4.27 component payoffs, verified
against v4.65 truth/net summaries. Infer UTC timestamps from pinned TRAIN start
and contiguous15m indices. Group by entry timestamp (decision index+1), not
exit. Study calendar spans all scoring entry months, including no-trade months.

For each original/corrected arm and both fixed costs, report full chronological
distribution/components, per-fold and leave-one-fold-out, per-month including
zeros and leave-one-month-out, LONG/SHORT splits, largest5winner records and
already defined top1/top5 sensitivities. Same-entry alwaysLONG/alwaysSHORT
controls hold the model's selected timestamps fixed: conditional descriptive
comparisons, NOT independently executable unconditional strategies. No pvalues
or confidence intervals, no choosing a favorable month/direction after results.

Decompose action changes over ALL opportunities: same active direction,
removed, added, switched, bothHOLD. At each cost reconcile:
corrected-original = -removed_original + added_corrected + switched_corrected
                    -switched_original.
Record counts and original/corrected PnL in every cohort. Retained decisions
must have identical cost components. Report all cohorts even when empty.

Save selected union ledger (each side/component/both costs), grouped results,
protocol/source/parent pins and immutable artifact manifest. Reconcile complete
arm metrics to parent, validate ordering/finite arrays and action domains.
Known synthetic transition and month/zero-month fixtures precede code; synthetic
end-to-end exact replay with overwrite protection. Full suite and independent
review. Pending reviews must be recorded and retried, never silently skipped.
No protected validation/test/September, collector changes, orders or promotion.

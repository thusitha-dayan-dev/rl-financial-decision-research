# v4.59: high score is not stable evidence of higher realized net

Completed frozen-bin audit of all saved Tree60 TRAIN outer opportunities:
14948 at1h and3736 at4h, all3folds and both cost cases. No model fits,
threshold changes, validation re-selection or protected outcomes.

At1h the pooled20-40bps forecast bin averages +27.77 predicted net but -1.49
actual net at1bp crossing and -9.49 at5bps. The40-80bin predicts +53.61 but
realizes -7.43/-15.43. The80+bin is positive (+70.33/+62.30) but has only8
opportunities, all in the first fold. It is not a stable rule to promote.

At4h the80+bin averages +145.76 predicted versus +6.30/-1.67 actual net.
Its53opportunities split38/6/9 acrossfolds, with stress means -3.80/-85.83/+63.42.
The20-40and40-80bins are positive pooled at stress, but their fold outcomes
vary and some are negative. No higher-score-means-better ordering holds
consistently. All bins, including losses and HOLD folds, are in the report.

This supports the diagnosis of unreliable net-score magnitudes and temporal
instability in this candidate recipe. It does not prove a numerical bug or
that threshold retuning would fix it. No 'best bin' is selected. Previously
failed development validation remains consumed; protected test remains unopened.

Three numeric tests and full305-test suite passed. Frozen net transform,
selected membership, parent/source hashes and exact report/results replay
(3artifact hashes) pass. Independent review remains unavailable after the
reviewer's service usage limit; these are deterministic/self-verification claims.

Next bounded hypothesis: stale training history may contribute to temporal
instability. Compare one fixed trailing365-day training window against the
already saved expanding-history Tree60 baseline on the SAME TRAIN outer folds,
keeping targets/features/settings/inner threshold rule unchanged. This is a
controlled hypothesis test, not a demonstrated fix. No window search, no reuse
of development validation for selecting it, and no reserved-data promotion.

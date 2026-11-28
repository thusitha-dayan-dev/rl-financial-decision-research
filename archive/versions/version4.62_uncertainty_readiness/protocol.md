# Outcome-blind readiness for conditional uncertainty filtering

User authorizes uncertainty/downside research after v4.61. First assess whether
the existing frozen Tree60 policy has sufficient distinct chronological support
to calibrate a proposed filter. No quantile fitting or performance gate is run
unless this readiness screen passes. No validation/test/September, fits, new
data collection, threshold changes or outcomes used to select membership.

Use v4.53 saved Tree60 outer indices, predictions, selected actions and existing
topology. Both h4/h16 and all3folds. Each fold has its own frozen model trained
only before outer start. Split the outer window at floor((start+end)/2).
Calibration decisions start at outer start and label exit t+1+h must be STRICTLY
before midpoint. Scoring decisions start at midpoint; exit strictly before end.
Drop boundary-crossing calibration labels and report their count. Keep parent
grid phase unchanged. Never pool residuals across different fitted models.

Primary sample universe is the original saved selected trades, because the
proposed filter can only HOLD or retain those decisions. Any future filter
calibration must correspond to this selected population. Separately count all
opportunities and all positive best-net predictions (ties excluded) to explain
sample availability; these are NOT fallback populations or new thresholds.

Before reading counts, fix engineering minimums per fold:100 selected calibration
trades (roughly10nominal observations in a10%tail),30distinctUTC decision days,
8distinctUTC epoch-anchored7day blocks, and20selected scoring trades. These are
necessary practical screen criteria, not calibrated coverage or effective
independent-sample guarantees. Report signs, calendar months, counts, duration
and zero cases. Serial dependence and sparse tails remain limitations even if
passed. A horizon proceeds only if all3folds pass, so comparisons remain common.
No relaxation, pooling or alternate midpoint after seeing counts.

If ready, next implement a separately frozen uncertainty/downside control using
calibration outcomes and same-model future scoring, with costs and original
policy/HOLD baselines. Otherwise do not fit an unreliable quantile/gate or claim
HOLD filtering improves profit. Report insufficient support and design options
without consuming more outcomes. Previously used TRAIN remains exploratory.

The readiness module may read saved target-bearing archives to access indices,
but must not compute/access outcome fields for decisions. Use existing complete
15min TRAIN timestamp metadata (start+index*15min), verified parent fingerprints;
never open another dataset. Verify causal training membership, source/action
hashes, masks/counts and exact saved replay. Tests cover purge boundaries,
calendar counts, zero samples, minimums and outcome-independent membership.

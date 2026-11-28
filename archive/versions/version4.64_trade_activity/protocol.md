# Frozen incremental trade-activity pilot

Objective: test whether already saved Futures trade counts and unsmoothed
quote-denominated taker flow add predictive information beyond current60.
Mechanism hypothesis, not fact: trading activity and typical trade size may
help distinguish otherwise similar price/volume states; immediate aggressive
flow may be lost in existing10bar-smoothed OFI and14bar CVD. This is a bundled
incremental-information test, not proof that any single field causes alpha.

Alternatives considered: more q10/threshold tuning (rejected after v4.63),
collect new L2 (short sample already inconclusive; no restart authorized now),
new premium/basis source (requires separate availability verification). Existing
trade fields have confirmed TRAIN coverage, so use them first. No download.

Four extra features on completed15m candles, available at close boundary:
1. log1p(trades) minus preceding96bar mean of log1p(trades).
2. log1p(quote_volume/trades) minus preceding96bar mean of that quantity.
3. 2*taker_buy_quote/quote_volume-1.
4. no_activity flag when trades==0 and quote_volume==0.
Zero-activity raw size (before centering) and imbalance are zero; centered size
can be negative on these rows. Explicit flag distinguishes this
from balanced active flow. Require count and quote activity agree; invalid
values fail. Ratios never divide by zero. Clip first two differences[-5,5].
No extra scaling or fitted transforms. Preceding96 excludes current bar;
warmup excluded. Existing pre-TRAIN archive history supplies warmup.
Use TRAIN archives through November2023 only, truncate at TRAIN final close;
November embargo rows may be parsed in the ZIP but never used in features.
Verify archive hashes and raw close/basevolume/takerbase alignment at float32.
No validation/test/later archive outcomes read.

Reuse immutable v4.63 TRAIN outer folds, fit memberships, stress net targets,
exact60feature baseline mean predictions, seed/capacity and costs. h4/h16 and
three folds. Baseline same fitted squared_error models; no refit needed.
New arms: current64 real, current64 paired-target shuffle(seed42+fold+h), HOLD.
24 new scalar fits:6cells*2arms*2directions. Baseline models reused:12.
Shuffle permutation applied to paired LONG/SHORT labels; one shuffle is a
sanity control, not a significance test. No calibrator or inner cutoff search;
calibration period remains excluded from fitting as in matched baseline.
Action for all prediction arms: positive max mean, argmax direction, tie HOLD.
Both crossing1/5bps scenarios reuse actions, taker5bps/leg, historical funding.

Predeclared exploratory gate each horizon: real64 at least20trades EVERYfold,
positive net EVERYfold BOTHcosts; pooled net > baseline60, shuffle64 and HOLD
BOTHcosts; pooled all-opportunity MSE lower than baseline60 BOTHdirections.
Report every fold and pooled counts/directions/cost components/DD/streak/top5,
selected predicted/realized mean and all-opportunity MSE for each side.
No learned/ex post risk gate, threshold/window/feature subset/seed searches.
If failure close this exact feature bundle; do not automatically remove fields.
Success only permits later predeclared confirmation, not trading or profit claim.

Verification: synthetic literal feature/zero activity/prefix invariance,
matched fit/replay without extra fitting, immutable artifacts and overwrite
protection, original predictions/actions and cost arrays, pre/post scoped
review, full tests. Record exact24fit budget. Five-hour/20minute cooling if due.
Keep production config, parent sources and stopped collector untouched.

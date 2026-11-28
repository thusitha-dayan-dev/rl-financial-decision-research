# TRAIN-only score reliability audit

After failed v4.57 development transfer and v4.58 attribution, use only saved
v4.53 Tree60 OUTER predictions and v4.27 matching payoff ledgers. No model fits,
new evaluation periods, prediction changes, threshold choice or strategy replay.
Both h4/h16, all3folds, both costs. This is reused TRAIN descriptive evidence.

Freeze predicted best1bp net bins before reading conditional outcomes:
[-inf,0),[0,10),[10,20),[20,40),[40,80),[80,+inf). Exact boundaries go into the
upper bin. Predicted direction is LONG if longnet>shortnet, SHORT if less,
otherwise HOLD with0economic payoff. Report tie counts; never break ties using
outcomes. Include every opportunity, including negative-score opportunities,
but do not interpret forced-direction conditional outcomes as a trading policy.
Saved threshold-selected action membership is separately counted in each bin.

For every bin/fold/horizon and pooled: count, selected count, long/short/ties,
mean predicted best net at1bp, realized mean net at1/5bp in predicted direction,
positive-net fraction, gross mean, signed funding mean, net mean error, and
same-opportunity alwaysLONG/SHORT means. Report all empty bins explicitly.
Both cost means use identical predicted directions. Pooled means weight actual
counts, not fold means. Source/action/ledger hashes and net prediction transform
must reconcile. No automatic 'best bin', fitted calibration, p-values or gate
changes. Lack of monotonicity may indicate unreliable scores; sparse bins and
few time windows cannot prove how a different model would perform.

Tests before code: literal exact bin edges, weighted pooling, negative-score
and tie handling, both-side cost lookup, no-trade groups and input rejection.
Verify all bins sum to parent opportunity counts and selected membership;
write immutable results and exact replay. No protected datasets loaded.

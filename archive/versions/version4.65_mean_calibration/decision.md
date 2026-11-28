# Decision: calibration helps forecasts; neither horizon clears the gate

The user-authorized earlier-period correction has been implemented, run and
replayed. No original model was retrained. Current60 forecasts were shrunk and
bias-corrected using only the SAME frozen model's earlier calibration segment.
Slopes are0.0787–0.3933; all are interior to[0,1], so no direction reversal or
boundary fallback caused the result. Twelve scalar calibrators are retained.

## Results

At1h, corrected45trades lose546.411bps under5bps crossing+5bps taker per leg.
The original644trades lose12,482.607bps. Much less trading reduces losses,
but HOLD and both earlier constant-forecast controls still do better.

At4h, corrected82trades earn1,236.767bps under the same stress costs, versus
original725trades losing10,528.315bps. At1bp crossing, corrected net is1,892.563bps.
These are constant-notional sum bps, not compounded account return percentages.
Each fold's corrected net is positive at both costs, and pooled side MSE beats
original and both constant controls. This is a useful exploratory finding.

Nevertheless, the predeclared screen FAILS: folds contain63/1/18trades, below
20 in two folds. Stress-net fold totals are327.800/0.138/908.828bps. A single
0.138bps trade cannot support a stable regime conclusion. Remove the largest
five winners and pooled stress net becomes-1,510.993bps; closed-trade drawdown
is1,153.178bps. Do not promote, relax minimum counts or call this confirmed edge.

All-opportunity MSE improves, but advantage over the stronger calibration-
constant control is small (roughly0.085% at1h and0.087% at4h). Compare against
these controls, not only the badly calibrated original. The forecasts may
contain limited information after scale correction; repeated TRAIN reuse,
sparse trades and tail concentration limit conclusions. No untouched validation
or protected test confirmation was obtained or attempted.

## What this says about the earlier failures

Forecast magnitude/bias is a demonstrated contributor for this frozen mean
recipe: a correction learned before scoring materially changes later error
and decisions. This is not evidence of a reward arithmetic bug, not proof that
all earlier PPO losses have this cause, and not a profitable production repair.
Fees remain relevant; the4h improvement cannot be described as merely deleting
costs because the corrected actions were evaluated with unchanged actual rules.

## Remaining work and stopping rule

Close this exact recipe under its frozen failure rule. Preserve the positive4h
observation as exploratory evidence; do not retune slopes, windows or thresholds
on these outer folds or open protected data just to obtain a pass. No next2M run,
new collection or production model replacement is justified now.

Independent post-run review is now complete: the first reviewer attempt hit a
service usage limit, and the user-requested retry succeeded. No blocking
correctness findings; review.md and pending_review.json record the completed
scope. Trade-count and winner-concentration limitations remain despite correct
arithmetic. No further strategy implementation is selected from this failed
screen; no immediate additional training batch is justified.

Automated evidence:5focused/330full tests,20 registered artifact hashes, exact
coefficient/result replay; separate least-squares reconstruction of12scalar
calibrators and93,420 literal policy decisions, also checked by the reviewer.
No actual tree fits, protected outcomes, collector operations or orders.

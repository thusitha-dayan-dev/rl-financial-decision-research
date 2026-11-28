# Decision: retain an exploratory 4-hour lead; no model promotion

The user-approved question was whether calibration chose a better subset than
randomly reducing the original trades. The frozen 2,000-draw comparison answers
that question conditionally on the original trades, month and direction counts.

The 4-hour calibrated selection beats the reference p95 at both costs, and each
active fold beats its reference median. The 1-hour selection does not. This
supports retaining the 4-hour mechanism as an exploratory lead, rather than
claiming that any equally small set of original trades would perform similarly.
It does not identify the complete source of that difference or confirm skill.

The parent strategy screen still fails: 63/1/18 trades do not satisfy 20 per
fold. A single near-zero winning trade is insufficient middle-fold evidence.
The five largest winners also account for enough PnL that their removal makes
the pooled result negative. There is no profitable production-model conclusion.

## Most useful next boundary

Further random seeds, threshold tweaks and repeated TRAIN diagnostics would not
provide independent confirmation. Close this experiment and retain its immutable
candidate and evidence. Before any further model evaluation, specify one bounded
confirmation protocol: exact candidate/training recipe, chronological information
available at each fit, eligible genuinely unexamined period, costs, minimum trade
support, uncertainty reporting and a failure/stopping rule.

Such a protocol must respect the existing requirement that development criteria
pass before the protected test can be opened. This failed candidate is not an
exception. Already inspected validation periods or the short collected L2 sample
must not be relabelled as untouched confirmation. If no eligible period with
adequate support exists, independent confirmation remains unavailable; another
training batch does not resolve that evidence gap.

This task does not start that separate experiment or any live collection. The
immediate runnable work is finished, and no user training command is needed.
No current result authorizes production use, automatic 2M PPO retraining, or
new live orders. A new mechanism would need a causal rationale and a bounded
predeclared experiment rather than an indefinite search for a positive backtest.

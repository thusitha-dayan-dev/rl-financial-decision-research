# Scoped independent review

Pre-run review of the experiment, tests and protocol found a missing pooled
reporting section. Chronological pooled trade metrics and weighted quantile
metrics were added, with a regression test for cross-fold losing streaks,
drawdown and top-winner removal. Two misplaced test assertions were moved back
to their original screen test. The corrected eight-test suite passes.

Reviewer found no other actionable causal/accounting issue in its scope:
training exits precede calibration, calibration exits precede outer scoring,
offsets are saved before outer predictions/payoffs, and both cost scenarios
reuse actions. This is not a comprehensive proof of correctness or a claim of
conditional quantile coverage. Real outcomes were not accessed by the reviewer.

Optional future regression coverage suggested: explicitly instrument ordering
of calibration writes versus outer prediction calls, and failed-support zero-fit
behavior. Current implementation order was reviewed and is correct; these
additional tests are not represented as completed.

The same reviewer completed the previously pending v4.62 scoped review:
four focused tests, exact results/report reconstruction from saved membership,
predictions/actions and TRAIN timestamp metadata, and three registered artifact
hashes. Both horizons remain unready. No actionable finding. It did not call
the full raw-data pins/verify workflow, inspect payoff fields, deserialize
models, or access raw/protected/collector data. This supersedes only v4.62's
review-pending note; old pinned reports remain unchanged.

Post-run independent review checked all44 registered hashes, three direct
source pins,12 parent payoff hashes, six calibration boundaries/offsets,
37,368 literal policy decisions, quantile metrics and both-cost fold/pooled
accounting, including chronological drawdown/streak ordering. No substantive
finding. The reported minimum calibration count typo913 was corrected to914.
Scope excludes raw data/feature causality, model deserialization/replay,
nested data/runtime pins, protected outcomes and collector/production state.
The separate runner verification covers exact saved-model replay.

# Review status and scope

An independent pre-run reviewer was dispatched with code/protocol/tests and a
read-only scope excluding raw/protected data and actual fitting. The reviewer
could not execute because its service usage limit was reached. The user asked
that unavailable reviews be retried, never silently omitted. The renewed attempt
SUCCEEDED after the actual run: this is completed independent POST-RUN review,
not a retroactively completed pre-run review. No blocking findings were reported.
The experiment still cannot be promoted because its frozen gates fail.

Reviewer independently reran all five focused synthetic tests; checked20
registered hashes, six causal memberships,12 constrained least-squares
coefficients,93,420 literal decisions, fold MSE/bias/selected means, both-cost
fold totals and chronological pooled mean/median/drawdown/top5 sensitivity.
It reconciled both failed gates, confirmed coefficient-save ordering and
opportunity/trade weighting, and inspected source-pin ancestry coverage.
It did not rerun the full330-test suite or full ancestry hashing, inspect
raw/protected data, deserialize models, fit trees or launch a new experiment.
Upstream feature/payoff correctness remains dependent on earlier audits.

Primary-agent code review confirms the two-phase structure: validate every
cell's exact parent memberships/support first, then save all six calibration
records, then access outer arrays. Synthetic orchestration asserts all six
NPZ/JSON records exist at the first outer read, and checks immutable replay,
tamper rejection, zero tree fitting and overwrite refusal. Literal affine
fixtures cover interior, zero/one constrained slopes and constant inputs.

Original predictions/actions and stress targets are compared with saved
parent artifacts. Both cost scenarios reuse actions. Pooled MSE/bias weight
opportunities; selected predicted/realized means weight selected trades.
Chronological pooling delegates to the tested parent helper. Constants use
earlier targets only. These primary checks are not proof that all upstream
features and payoffs are correct. Parent source/artifact pins and
the full tests provide additional integrity checks, recorded separately.

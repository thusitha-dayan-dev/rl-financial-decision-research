# Next task - isolated implementation, awaiting approval

Task: Implement the reviewed four-field risk observation ON/OFF comparison in a new version-local research workspace and verify it with synthetic fixtures.
Objective: Make the design executable without changing native execution/reward, first77 observations, production files or preserved artifacts. Both arms use81inputs with identical parameterization; only the four risk inputs differ.
Priority: High.
Thinking Level: High.
Reason: Observation timing, terminal auto-reset, separate risk/EMA flags, account routing, model-normalizer identity and numerical behavior can silently confound the comparison; these need precise integration and tests. The risk candidate has a narrow source-supported question and passed overlap review, not a claimed profit edge.
Training Required: No market training. Bounded synthetic lifecycle fits only, within an explicit implementation budget.
Code Changes: Yes, isolated version-local research code/tests only; production source stays unchanged.
Expected Evidence: Synthetic first77/transition/reward/RNG parity, correct four-field timing and rounding/invalid-state guards, paired81input initialization, normalization/routing/reload checks, fixed six-cell/matrix/economic-gate assertions, process/budget recovery safeguards, and independent source-bound implementation readiness. A concrete market-run command/time estimate is presented only after readiness; market launch still requires separate approval.
Approval: User approval required before implementation. This design-stage approval does not authorize the next task or any market run.

Use existing reviewed runner/evaluator/recovery components where possible. Do not rewrite or retest unrelated completed mechanisms. No new generic learning-speed study, architecture sweep, collection or protected-data access. Before a future fit, pin actual configured cooldown and all sources/runtime/data identities; stop if they differ from the reviewed contract.

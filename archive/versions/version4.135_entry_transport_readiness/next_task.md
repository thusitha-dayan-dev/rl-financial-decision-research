# Proposed registered execution — separate approval required

Task: Execute the six preregistered custom PPO entry-surrogate treatment fits under v134/v135.

Objective: Determine whether restricting only the actor-surrogate numerator to pre-action entry-eligible rows improves learning relative to the six immutable ordinary-PPO controls. Preserve all-valid denominator and advantage normalization, entropy, value loss, KL, architecture, observations, rewards and generated paths.

Priority: High within the currently approved research direction.

Thinking Level: High.

Reason: Readiness establishes mechanical equivalence and exact control reproduction, but does not answer the learning question. This single-variable paired comparison addresses entry-sparse credit assignment; it is not another entropy, reward or architecture sweep.

Training Required: Yes. Exactly six fresh generated-only fits: signal42, null42, null43, signal43, signal44, null44; each262144 transitions/16updates (1572864 total),4096 scheduled opportunities per fit. No market training or old-control refit. The first36 evaluation passes already completed are reused; only the remaining24 passes and48 registered unique action replays follow the fits.

Code Changes: No scientific or production changes. Only execution/approval receipts, logs, final evidence and continuity documentation.

Expected Evidence: Six exact endpoints; initial tensor/RMS and exogenous/sampler parity; final and reload evidence; all fixed absolute economic/support/drawdown/null gates and paired capture deltas; independent saved-result review. Classification strictly follows the unchanged v134 protocol, including partial, adverse, null-failure and no-consistent-benefit outcomes. Synthetic learning evidence cannot establish BTC profitability or its primary failure cause.

Resources:21600active seconds total including all preparation, test failures, reviews and final readiness-stop debt;1800seconds maximum per fit,5400seconds reserved for remaining nonfit work,2GiB uniquephysical artifacts including inherited inputs,5h/20min cooling. No automatic retry, partial resume, hidden debt reset or extension. Historical timing is a forecast, not a guarantee.

Approval: Separate explicit user approval is required for these six fits and fixed follow-through. Bind it to the final readiness_stop.json hash, reviewed pins.json (source/runtime), unchanged protocol and budget_origin identities. Final independent readiness must be READY and the post-review stop must pass before approval can be executable. No fit_approval.json is created by this proposal.

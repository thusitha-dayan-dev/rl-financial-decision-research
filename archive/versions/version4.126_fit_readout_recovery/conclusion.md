# Frozen PPO apparent-fit diagnostic and finalization repair

## Result
All36 preselected fitting-chronology streams have negative cost-inclusive net PnL. Every one of the12 policy/mode combinations receives the preregistered label **NO_POSITIVE_APPARENT_FIT_IN_TESTED_WINDOWS**. All fit streams finish their full horizons and have195–321 closed trades, above the30-trade descriptive support rule. The36 reused later-development base-cost streams are also negative.

Drawdown is also materially adverse: the worst fitting-window drawdown is **33.81%**, and the worst reused later-window drawdown is **23.69%**. These are maximum individual-stream drawdowns, not a pooled equity curve.

Sources: [saved result](run/result.json), [descriptive extraction](readout_evidence.json), [fixed protocol](../version4.124_policy_fit_design/protocol.md). Final independent review is a separate receipt and must be complete before claiming reviewed closure.

Three independently initialized10000 accounts are summed per row; these are not compounded returns. No checkpoint, arm, seed or window selected after scoring.

|Policy|Fit net deterministic|Later net deterministic|Fit net sampled|Later net sampled|
|---|---:|---:|---:|---:|
|OFF42|-3002.15|-3777.19|-5353.76|-4198.33|
|ON42|-6718.02|-3875.13|-3992.70|-3768.04|
|OFF43|-3877.84|-3471.90|-4427.46|-5310.35|
|ON43|-3687.65|-3416.74|-4086.37|-4045.68|
|OFF44|-3664.04|-3468.62|-4996.77|-4221.09|
|ON44|-4874.99|-2985.77|-5495.74|-4512.24|

Fees, signed funding, embedded slippage, trade counts and worst-block drawdowns remain in readout_evidence.json for every row. Slippage is already in execution prices/PnL; no double deduction or additive hypothetical profit claim. Accounting allowance is numerical tolerance, not confidence or economic significance. Required18deterministic reload repeats are runtime equality assertions with matching digests, not independently saved second trajectories.

## Meaning for the user's underfitting question
These frozen policies do not exhibit positive apparent economic performance on the tested fitting windows under the registered evaluation semantics. The observed failure is not confined to the later chronological periods. That weakens the specific explanation 'they learned a profitable strategy on these fitting windows and only lost it later.' It does not establish underfitting, insufficient network depth or absent signal as the sole root cause.

The final fit-wide normalizer is reused intentionally; it is not forward-only training-period validation. These three geometric windows omit some fitting rows. Long flat-account/recurrent-zero evaluation differs from random1024-step fitting episodes. The sampled policy has only one fixed trajectory per stream. Market conditions, economic information, learning design/optimization and representation remain overlapping explanations. No exact training-rollout profitability or independent-test claim.

Prior v77/v78 synthetic learning/readout evidence and v96 supervised apparent-fit/transfer evidence retain their own scopes; do not repeat them or convert them into proof of this policy's market capacity. v123's risk-state NO_CONSISTENT_IMPROVEMENT is unchanged. No extra steps/layers/entropy/critic tuning or confirmation access follows from this diagnostic.

## Error and repair
The reported error was **ValueError('Transform not configured')** in the parent controller's final saved-result verification. All36 unique inference streams and54passes had already completed successfully in child processes. Each child initialized its process-local transform; the parent did not. Pair verification requires that transform identity, so aggregation stopped before result/completion creation. This operational finalization error did not generate the negative evaluated PnLs.

Original readiness tests covered individual evaluation/reload and frozen RMS, but missed fresh-controller finalization. This was a real coverage gap; prior review passing did not mean the bug was absent. The regression test reproduces the uninitialized fresh-controller condition and checks setup before finish. New finalize.py calls inherited guarded configure_inputs(payload=False), then unchanged finish, with a new output directory containing immutable hardlinks to saved units. No policy inference, refitting, optimizer update or scientific-evaluator change was used in recovery. Original288v125files, error logs/status, source and budget remain unchanged against incident_inventory.json. [Repair review](repair_review.json) independently approved the scoped correction.

## Decision
Close this bounded diagnostic. It answered the apparent-fit-versus-later question for the registered windows; do not rerun it or expand its matrix after the negative result. Root cause remains unresolved; there is no evidence here justifying a deeper network, automatic2Mrun or profitable policy promotion. No new experiment is selected or launched by this error-repair turn. Any next intervention needs a distinct evidence-backed proposal and explicit approval, retaining the completed synthetic/optimizer/market evidence instead of restarting broad audits.

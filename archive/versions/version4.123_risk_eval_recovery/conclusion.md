# Risk-state comparison: completed evaluation readout

The fixed result is **NO_CONSISTENT_IMPROVEMENT**. All six fits reached 1,048,576 steps; evaluation completed 108 unique streams / 126 passes including 18 exact-reload repeat receipts. All 72 final streams have negative net PnL. Final deterministic trade support passes, but none of the three seeds passes the paired improvement gate. Four additional risk-state fields are therefore not supported as a repair for this recipe. This does not prove that all risk information is useless or identify the unique historical cause of losses.

Sources: [sealed result](run/result.json), [registered protocol](../version4.120_risk_state_design/protocol.md), [saved-output extraction](readout_evidence.json). Independent final verification is recorded separately in final_review.json/md when complete; source-bound readiness alone is not final review.

## Registered economic comparison

Deterministic base-cost net sums across three separately capitalized development blocks, each starting at 10,000. These are not compounded account returns or independent test results.

| Seed | OFF net | ON net | ON minus OFF | Paired gate |
|---|---:|---:|---:|---|
|42|-3777.19|-3875.13|-97.94|Fail: pooled gain and block-2 drawdown|
|43|-3471.90|-3416.74|+55.16|Fail: only one block improves; block-2/3 drawdown|
|44|-3468.62|-2985.77|+482.85|Fail: only one block improves; block-1 drawdown|

Small pooled improvements in seeds43/44 do not meet the unchanged across-block/risk requirement. No gate relaxed. Final deterministic trades per cell range663–777; worst-block drawdowns range13.30%–17.47%. Fees per cell sum1411.17–1623.89, reported slippage1960.56–2246.41, signed funding-66.84 to38.53. Slippage is already embedded in execution prices/PnL and must not be deducted twice or added back as a realized alternative policy. All final streams finish their full registered horizons.

## Training budget and learning scope

| Cell |262144 net|1048576 net|Trades early to final|
|---|---:|---:|---:|
|OFF42|-4128.42|-3777.19|782 to769|
|ON42|-3968.22|-3875.13|778 to777|
|OFF43|-15.42|-3471.90|1 to663|
|ON43|0.00|-3416.74|0 to748|
|OFF44|-35.46|-3468.62|4 to777|
|ON44|-367.15|-2985.77|68 to770|

Longer training improves pooled seed42 outcomes modestly but worsens seeds43/44 as activity rises. This is mixed budget response, not the all-block deterioration found in the previous EMA comparison. No claim that 1M is universally sufficient, or that all short historical pilots are conclusive. The 262k checkpoint is diagnostic only; no checkpoint selection.

Final sampled entry eligibility is1.815%–1.999%; deterministic eligibility ranges1.300%–15.215%. Blocked entry requests are not trades. These are endogenous visited trajectories, not matched recurrent/account states. Useful decision sparsity remains a learning-design limitation, but this readout does not repeat or overturn completed actor/mask studies.

All six saved training risk diagnostics show finite nonsaturating encodings with no raw-nonzero values rounded to zero. Float32 collisions remain reported; there is no claim of injectivity. OFF diagnostics record the underlying potential risk values, while the OFF policy receives zeros by the verified wrapper contract. The raw records are observation calls including resets/terminal calls, not independent market samples.

## Underfitting: what is and is not answered

Negative chronological development PnL alone does not distinguish weak apparent policy fit, poor temporal transfer, insufficient economic information or optimization limitations. This study scores later development blocks, not an equivalent frozen-policy replay of the fitting interval. Critic explained variance and changing-policy rollout rewards are not that missing comparison.

Do not select architecture changes using only v33. Later [v77](../version4.77_ppo_learning_gate/README.md) found simple recurrent immediate-cue success in3/3 seeds versus custom1/3; [v78](../version4.78_checkpoint_path/conclusion.md) found readable cues but weaker policy mapping, without a specific head/wiring repair. [v96](../version4.96_neural_transfer_readout/README.md) found apparent supervised neural fit but negative chronological forecast skill; it did not measure these PPO policies' in-sample economic fit. [v91](../version4.91_entropy_schedule/conclusion.md) retained synthetic sampled-risk failures. These scopes preclude a blanket 'network too small' diagnosis or repeating completed synthetic/optimizer work.

## Integrity and recovery scope

Original fits and completed evaluation0 were retained;107 remaining streams and6diagnostics ran in fresh processes. Original121source/run/log bytes must verify against incident_inventory.json. Recovery changes were operational, not scientific. Original pair contract remains attached to all384pairs. Coordinator readout verified2,140 immutable completion entries with exact file coverage, excluding only separately checked mutable status/budget and the completion file itself. Independent verification covers its stated scope separately.

Final runner active budget80,668.084seconds (22h24m28s), four carried cooling breaks; status was written3.666seconds before final budget flush. That difference is finalization overhead, not a new run. Post-run saved-artifact verification time is recorded separately in closure; no stopped idle time is charged as worker activity. Original cap remains24activehours/4GiBuniquephysical. No protected TEST/September outcomes, live orders or collector restart.

## Decision

Close this four-field risk-state comparison; do not promote ON, extend to2M, tune field subsets/scales or add layers automatically. The next proposed task is one design-only frozen-policy apparent-fit versus chronological-development diagnostic, subject to prior-artifact overlap review and explicit approval. See [next decision](next_decision.md). It aims to resolve whether the existing policies fail even on their fitting interval before choosing another learning intervention; it does not assume a profitable learnable strategy exists.

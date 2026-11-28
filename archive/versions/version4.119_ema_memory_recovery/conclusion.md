# Longer-budget EMA comparison: completed run readout

## Decision

The registered primary result is **NO_CONSISTENT_IMPROVEMENT**. Soft EMA has sufficient final deterministic trade support, but fails the all-seed paired-improvement gate. Seeds43 and44 pass the paired comparison; seed42 fails. The stronger profitability/risk gate fails. All72 final evaluation streams have negative net PnL, including both evaluation modes and both cost settings. This does not support promoting the soft transformation or extending this same comparison automatically to2M.

The separate training-budget result also fails in all six cells: every final deterministic base-cost block has lower net PnL than its own262144-step reference. More training changed policy behavior and increased activity; it did not improve the registered economic outcomes. This is evidence against insufficient262k training being the sufficient explanation for losses in this exact EMA comparison. It does not prove that no other recipe could benefit from longer training, that all earlier short pilots were conclusive, or that market patterns are universally unlearnable.

Sources: [sealed result](run/result.json), [original protocol](../version4.116_ema_budget_design/protocol.md), [descriptive extraction](readout_evidence.json). Independent completion review is required separately; see final_review.md/json when available.

## Net results across training budgets

All values below sum net PnL from three separate development blocks, each starting with10000. They are not one compounded account or unseen test performance. Costs/funding are included. Deterministic, base cost:

| Cell |262144 net|524288 net|1048576 net|Trades262k to1048k|Final worst block DD|
|---|---:|---:|---:|---:|---:|
|Control42|-1628.49|-4130.59|-3645.93|266 to786|15.09%|
|Soft42|-208.55|-3904.28|-4635.84|27 to775|21.52%|
|Control43|0.00|-2676.23|-2925.71|0 to771|14.38%|
|Soft43|0.00|-2803.27|-2250.86|0 to482|11.15%|
|Control44|-167.33|-4657.29|-4934.87|55 to749|22.59%|
|Soft44|26.94|-4227.18|-2724.08|61 to770|12.60%|

Some524k-to1048k improvements occur, but there is no monotone improvement across cells and no positive final stream. These intermediate scores were not used to select a model, seed or budget. Original v114 INSUFFICIENT_SUPPORT remains unchanged; sufficient support at1M makes the new economic comparison assessable, not successful.

## Learning, economics and representation

- Final deterministic eligible-entry behavior differs markedly: control42 enters at786of786 eligible states; soft43 enters at482of22853. Final sampled eligibility is1.84–2.01% across the six cells. Blocked entry requests are not trades. These are visited-policy/account trajectories, not matched-state causal comparisons or predictive-correctness labels.
- Four-update mean training explained variance increases for five cells, with control44 essentially unchanged near0.475; e.g.control42 rises0.289 to0.751. Better critic fit is not better out-of-period policy PnL. No universal optimizer or reward defect follows from this result.
- Final deterministic per-cell fees range1042.14–1636.34 across the three blocks; reported slippage ranges1438.78–2248.06 and is already embedded in execution prices/gross PnL. Do not subtract it again, or add it back and call the result a realized cost-free policy. Changed prices/account paths can change decisions and trades. Funding remains included.
- Final normalizer diagnostics preserve reconstructed daily EMA variation for soft cells. For example, fit data has762 distinct target values; old positive saturation group retains427 distinct values and the negative group17. This confirms the representation intervention survives normalization; it does not make it the primary economic failure cause.
- All72 final streams run their full registered horizons. The failed economic result is not a disguised missing-evaluation or premature-termination result.

Sources: [readout_evidence.json](readout_evidence.json), each cell's run/*/evaluation_1048576/telemetry_*.json, run/*/feature_diagnostics.json and run/*/updates.jsonl. Earlier probability/entropy work remains scoped and complete; this readout uses already captured telemetry and launches no replay.

## Integrity and recovery scope

Original v117 host-memory failure occurred before fifth-cell training. Four completed fits were preserved, two unstarted seed44 fits were run fresh in isolated processes under unchanged settings. No partial checkpoint was continued. All six saved endpoints are1048576;384 model/normalizer pairs,108 unique evaluation streams,126 passes,18 required repeat receipts and six feature diagnostics are present. The first262144 scientific states are required to match their v114 references, including optimizer/RMS and reset schedules. Reused pairs retain117 provenance; seed44 pairs bind119 provenance.

The coordinator freshly verified2146 completion-manifest entries with exact coverage except explicitly mutable budget/status,34 recovery-source entries and1055 original incident files. Final active budget is48692.682seconds (13h31m32.7s), including carried failure/preparation; two cooling breaks are recorded across attempts. The final verification scope and independently rechecked saved-state evidence belong in [final_review.md](final_review.md), not inferred merely from the runner's success flag. Reload-repeat equality is a guarded runtime assertion with bound receipts, not separately retained second-run arrays.

## Next decision

Close this specific longer-budget EMA comparison. Do not promote soft EMA, automatically launch2M, repeat all short pilots, or begin a generic entropy/optimizer/layer sweep. Existing code/accounting checks are not invalidated by this training result. The profit objective remains unmet.

Recommend one **design-only** task: resolve overlap with the failed v4.16 ATR-context probe and decide whether the deferred v4.106 causal execution-risk-state hypothesis merits one narrowly scoped PPO comparison. v4.107 explicitly deferred that work for daily-input studies; it was not completed. Missing instantaneous stop/target/execution-risk state is an existing observation limitation, not a newly proven cause. Recurrent memory may already infer it, and occupied-position actions cannot manage the trade. Do not rerun old collision demonstrations or assume adding fields helps.

The deliverable is a documented proceed/reject decision with exact earlier-probe overlap, candidate field timing/routing, unchanged comparison settings, fixed future budget and measurable gates if justified. Do not stack a next-open execution change with a state intervention. No production code change, new market training, inference, raw-data collection or protected outcomes in this proposed design-only scope. Explicit approval is required before starting it. Thinking recommendation: **High**, for causal scope and prior-evidence reconciliation. See [next_decision.md](next_decision.md).

# Daily ON/OFF PPO result readout

2026-10-14. Coordinator analysis; independent final review recorded separately.

## Decision

Preregistered disposition: **INSUFFICIENT_SUPPORT**. Paired improvement and stronger development gates both false. Keep daily inputs in the baseline; do not promote OFF or launch a full 2M batch. This bounded comparison does not support removing daily information as the repair for negative results. It does not prove daily inputs beneficial at all budgets or absolve their clipping/representation.

## Primary deterministic base-cost results

Each cell trained exactly262144 transitions. Net dollars below sum three independent score blocks, each starting with10000; these are not compounded returns. Drawdown is the maximum of the three block drawdowns.

|Seed|Daily ON net|Daily OFF net|OFF minus ON|ON trades by block|OFF trades by block|ON / OFF max DD|
|---|---:|---:|---:|---|---|---|
|42|-1628.49|-4051.30|-2422.80|[119, 72, 75]|[294, 249, 232]|7.84% / 19.70%|
|43|0.00|0.00|0.00|[0, 0, 0]|[0, 0, 0]|0.00% / 0.00%|
|44|-167.33|-659.53|-492.20|[21, 17, 17]|[58, 35, 42]|3.29% / 4.27%|

OFF seed43 has zero trades in all three blocks, failing the prospective minimum30/block. Seed42/44 OFF losses are larger, so the result is not merely hidden by one support failure. Both ON and OFF seed43 always request HOLD. All deterministic policies request no LONG actions; requested action frequencies include ineligible steps and must not be equated with executed-entry probabilities.

## Secondary results and interpretation

|Seed|ON sampled base net|OFF sampled base net|ON sampled stress net|OFF sampled stress net|
|---|---:|---:|---:|---:|
|42|-4461.53|-4160.94|-6587.85|-6595.80|
|43|-4781.70|-4655.48|-7393.11|-6662.69|
|44|-4530.09|-4489.57|-7271.44|-7452.05|

All sampled pooled results are negative. Small OFF sampled differences cannot override the failed deterministic primary gate. HOLD net0 is inactivity, not demonstrated profitable signal. Fees and crossing costs are material, but saved native gross already includes execution crossing; adding slippage back is not a valid new zero-cost counterfactual. Different cost/mode trajectories are not pure cost attribution.

## Integrity and scope

Coordinator verified all466 completion-manifest file hashes,16 source/runtime-file pins, six final model/normalizer pair contracts and digests,16 completed-update checkpoints per cell, exact262144 endpoints, paired initial metadata and identical eight-environment reset schedules (33 ordinals per env). All72 saved traces match net, maxDD, action length and trade count; all reached data_end with full horizons. Independent review must separately verify actual initial tensors/model metadata and relevant remaining bindings.

Status active_seconds11881.919 =3h18m01.9s. No five-hour cooling break was due. Training process exited; stdout records all six completed and stderr is empty. No duplicate run or collector started. Reload replay assertions occurred during the runner; this analysis verifies saved evidence rather than claiming another72 inference replays.

## What remains uncertain / single next decision

The comparison removes all15 daily channels, not just saturation. v4.108 measured61.7431% current daily EMA clipping and large pre-normalizer scale differences, but did not measure saved-policy-normalized daily input distributions or recover preclip values. Current feature_engineering.py divides ema_cross and dist_EMA_50 by rolling std without centering, then hard-clips; MarketVecNormalize cannot recover erased magnitudes. That is a concrete representation question, not yet a confirmed market-loss bug.

Next is a bounded zero-fit representation/reconstruction feasibility audit: retain daily inputs, inspect saved normalizer behavior and exact causal source lineage for the two trend fields, determine whether preclip daily values can be reconstructed on the unchanged consumed TRAIN calendar and prefix-verified without reading reserved dates. No feature rewrite, arbitrary clipping limit, new PPO fit, entropy retuning, added layers or production promotion is justified by this result alone. Establish a source-access contract before any new raw payload read; source metadata alone is insufficient. If reconstruction or causal alignment cannot be verified, document that limit instead of inventing missing preclip values.

Existing v4.107 merge timing fixtures and v4.108 stored clipping/grid audit are complete and must not be repeated as the next study. The new uncertainty is recoverability and actual saved-normalizer representation, not whether the stored column is clipped. All scoring here is consumed TRAIN development and native same-close execution; no independent profitability confirmation or live execution claim.

## Prior-work reuse and changed hypothesis

The [2026-09-29 data audit](../project_audit_20260929/data_audit.md) already recovered legacy raw daily EMA gaps behind clipped+5 (reported+3.6% to+32.58%). Its [forensic investigation](../project_audit_20260929/forensic_investigation.md) and [feature catalog](../project_audit_20260929/forensic/feature_catalog_market.md) already assessed480 records across transformation stages including exact saved final normalization. Recoverability and post-normalizer auditing are not generally new research ideas here.

The justified new scope is transfer verification to **current v4.11 Futures source lineage and the six v4.109 prefix-trained normalizers**, unlike legacy train/validation and the older60market/16account policy. Reuse the formulas and bounded statistics in tests/forensic_feature_catalog.py and tests/full_audit_data.py as references only; do not execute their legacy loaders. First verify frozen-normalizer representations on authorized current TRAIN without outcomes, then establish source/timing/warmup/access feasibility before reconstructing any raw payload. That audit does not choose scaling by observed PnL or claim a profitable repair. No new raw read/fit has occurred in this readout.

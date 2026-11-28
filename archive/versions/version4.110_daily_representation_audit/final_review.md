# Independent final result review

**Review complete: accept MATCHED_RECONSTRUCTION and the scoped representation-loss conclusion.** No unresolved blocking finding remains. The authorized zero-fit audit is complete. No profitability, causal explanation of PPO losses, new feature formula, model promotion or fit is approved by this result.

Reviewer: independent `daily_ppo_review` agent, 2026-10-14. Read current status, registry, ledger, approved source/protocol context, execution receipt, audit log, results and coordinator conclusion. Checked saved artifacts only; did not reopen TRAIN or raw archives or rerun reconstruction. Actual pinned saved normalizers were loaded for direct transformation checks on synthetic min/max values, without policy inference or fit.

## Exact reviewed bindings

- conclusion.md: `f65b0b0689d9a82a9ad8c64842deec366449944af5aef7dfbfcd52fdf1bda1b7`
- pins.json: `012c47d32fd8fddc0a42bb91838e74c64f719609d43de25f97b23c143f8d9ac1`
- results.json: `ce75c44e0a4c6fe3ccd2dc5065c9b4971601c68ce7d71d0abdae8748dd1eb2c0`
- execution_receipt.json: `4318c2cdf1e6161f1494fa8d5bf15fe8e75497ba21add68a86bea1182974d1e9`

Reproducible saved-artifact checks are in final_review_verify.py, with output final_review_verification.json. All 31 source/checkpoint/metadata pins remain unchanged. All 519 parent artifacts verify through the preserved root-file mapping. Execution/readiness/source-contract/results/log hashes agree; the JSON audit log equals the non-normalizer result fields exactly. The execution receipt records exit 0, 5.6907995 seconds and 424870 output bytes, within the registered limits. This review accepts the coordinator's process-exit receipt rather than claiming direct observation of the earlier process exit.

## Result checks

The result records exact zero maximum error for both ema_cross and dist_EMA_50 against current TRAIN, and both actual-prefix checks passed. The raw endpoint/grid arithmetic yields 135456 permitted 15-minute closes; the declared TRAIN daily references span 1385 dates. Positive/negative plateau counts, row fractions, daily counts and raw/preclip summary relationships are internally consistent. The audited code and successful execution establish the recorded reconstruction/prefix checks; the reviewer did not perform a second raw-data reconstruction or independently recompute plateau runs from raw rows.

All **360 daily-field/partition/cell combinations** (six cells, four partitions, fifteen fields; two statistic stages each) have the expected row counts and finite observations, coherent quantiles/extrema, valid unique counts and boundary fractions. Pre-normalizer summaries are identical across cells. All OFF policy-input summaries are exactly zero after masking.

Using each of the six actual pinned normalizers, the reviewer independently reproduced reported min/max transformations for every ON field/partition. Where no clipping occurs, the reported mean and standard deviation also match the affine transform within 1e-6 for float32 output rounding. The audited trend fields have zero final-normalizer boundary occupancy in every ON partition. Across all daily fields, the maximum is 0.004156810195123952 (0.415681%) for on_44/fit/1-d_high, as reported.

Direct synthetic -5/+5 values passed through the actual saved EMA normalizers yield:

| Seed | -5 maps to | +5 maps to |
|---|---:|---:|
|42|-2.78285885|0.75484008|
|43|-2.86524343|0.63766944|
|44|-3.15965223|0.63055289|

Paired OFF normalizers give the same pre-mask values, consistent with v4.109's completed paired-market-statistics finding; OFF's final channel is then zero by design. Thus raw magnitudes already collapsed to a single upstream plateau cannot become distinguishable on that channel through the frozen normalizer.

The conclusion's numerical readout is supported by the saved evidence: EMA positive plateau 52512 rows/547 days and negative plateau 29568 rows/308 days, totaling 61.7430682% of current TRAIN rows; both longest recorded daily runs are 232 days. Dist saturation is 1056 rows/11 days, or 0.7943553%. The EMA positive raw range approximately +4.5710% to +60.5204% and negative range -30.5764% to -3.3033% are trend gaps, not forward returns. The conclusion correctly distinguishes repeated 15-minute decisions from daily observations and does not claim that whole observations or recurrent states are identical.

## Interpretation and next boundary

Accept the transfer finding to current v4.11 Futures lineage and v4.109 frozen prefix-trained normalizers. The general clipping phenomenon and legacy reconstruction were previously established; this is the registered current-data/checkpoint verification, not a new general discovery. The builder hash mismatch remains a real provenance limitation even though the two fields match exactly. These checks do not establish full original-pipeline byte identity or validate unrelated indicator recipes.

The evidence supports **designing one narrow daily ema_cross representation comparison**, retaining all other inputs and the original control. It does not support bundling dist_EMA_50, whole-pipeline rescaling or family removal. Candidate mathematics, causal initialization/warmup, access/source contracts, control, any fitted statistics, budget/economics/seeds and prospective gates require a separate independently reviewed design/readiness stage. No formula was selected by this audit, and empirical learning benefit remains unknown. No automatic 2M extension or promotion follows.

The v4.109 INSUFFICIENT_SUPPORT result and failed improvement/profitability gates remain unchanged. The appropriate status is completed representation audit, with a future controlled comparison design pending; not a repaired trading model.

## Scope exclusions and completion

No independent second raw/TRAIN payload read, archive rehash, raw prefix rerun or full-statistic recomputation from rows occurred. The source-bound executed assertions and saved receipts support those portions of the conclusion. The exact saved-normalizer transformations and saved-result arithmetic were independently checked. Frozen final normalizer statistics remain retrospective on fit rows and are not the unavailable online training trajectory. No outcome association, prediction, reward analysis, network request, fit, collector action or order occurred in this review.

**Unresolved blocking findings: none.** This scoped final review is complete; explicit exclusions do not reopen it. Coordinator continuity and final sealing can now record the completed stage while leaving the next design/readiness gates pending.

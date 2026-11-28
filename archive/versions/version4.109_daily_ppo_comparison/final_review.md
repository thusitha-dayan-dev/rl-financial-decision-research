# Independent final review

**Review complete; saved result accepted as INSUFFICIENT_SUPPORT.** Artifact integrity passed within the scope below. Paired improvement and stronger development gates failed. No candidate, daily-removal change, extended fit, confirmation access or deployment is approved by this result.

Reviewer: independent `daily_ppo_review` agent, 2026-10-14. The current status, protocol, completed/pending ledger and data-use registry were read before artifact inspection. The initially read root/ledger were launch snapshots; completion receipts and absence of original PID 10000 established the completed state. The coordinator subsequently updated continuity to completed/review-pending. Unrelated processes were untouched.

## Bindings and verification

- Reviewed conclusion.md SHA256: `804c691b71449a25eaad004a56c7ff5a57ec05fc8968b3cd3fab8bf726a5407a`
- pins.json SHA256: `1f9b4d445fa56d154755bf73f5b7c2acb13450b463a9011eb23e019953ef6f5d`
- run/completion.json SHA256: `1617a7fb845b536844d286e3a485a720dbbade6e30251eb58ba021103b0097e4`
- final_review_verification.json SHA256: `8fe9911e8fba90cc351a693edc3074441be6a63fa6b4dcbebc31090f7e44c8d7`
- Reproducible independent verifier: final_review_verify.py, SHA256 `98dc117b10efff87a371b29d3b575131eafbc912c139bc186237f5f12affaa12`.

Verified all 466 completion-manifest hashes and complete run-file coverage, all 16 source/runtime/metadata pins, all 10 launch-manifest entries, the original design/readiness bindings, and equality of the run's stored source/readiness copies. All 96 checkpoint model/normalizer pairs matched metadata and bytes: exactly 16 completed-update checkpoints per cell, ending at 262144 transitions.

Actual saved initial tensors match their recorded hashes and are exactly equal within each seed pair. Actual final policy tensors match their recorded hashes, preserve the initial parameter keys/shapes, and differ from initialization. Serialized final model metadata confirms 262144 transitions, 8 environments, 2048 rollout steps, batch 2048 and 10 configured epochs. The six final normalizers retain the registered configuration and the expected training-only observation/return update counts.

All eight workers have 33 saved reset ordinals per cell. Each start/trading seed was independently regenerated from the prescribed SeedSequence; all remain within the training prefix. Paired schedules are exactly equal. **The first 60 market-feature running means and variances are also exactly equal between ON and OFF for every seed.** There is no paired market-normalizer mismatch in these artifacts; separate reward/account statistics may legitimately differ with policy behavior. This does not inspect actual post-normalization feature distributions or reconstruct online normalization history.

All 72 saved evaluation traces have finite values, valid actions, the declared block-specific lengths, initial equity 10000 and full-horizon data-end settlement. Net PnL, peak-based drawdown, trade counts, signed/absolute ledger discrepancies, requested evaluation seeds and saved pre-predict torch RNG digests were independently recomputed. All ledger discrepancies satisfy the already registered allowance; the largest is $0.0016975402759271674. Cost aggregates agree within ordinary float32 sequential-summation bounds; maximum float64 reaggregation differences are $0.0000008345 fees and $0.0000033379 slippage, with funding differing only at approximately 3e-14. No result gate was altered.

The independent verifier initially imposed an unnecessarily strict 1e-7 cost-aggregation equality and assumed three equal-length score blocks. Those were reviewer-script assumptions, not preregistered study tests. The verifier now uses the standard float32 gamma_n summation bound and the exact registered block boundaries (the third block has 20 more rows). Only the new reviewer script changed; all pinned study artifacts and economic gates remained unchanged.

Recorded active time is 11881.919 seconds (3h18m01.9s), below both the five-hour cooling threshold and 36-hour limit; zero breaks were due. The run occupies 599054752 bytes, below 4 GiB. Original training PID 10000 was absent at independent inspection.

## Result and interpretation

| Seed | ON deterministic base pooled net | OFF pooled net | OFF minus ON | OFF block wins |
|---|---:|---:|---:|---:|
|42|-$1,628.49|-$4,051.30|-$2,422.80|0/3|
|43|$0.00|$0.00|$0.00|0/3|
|44|-$167.33|-$659.53|-$492.20|0/3|

Pooled dollars sum independent flat-start blocks and are not a compounded return. OFF seed 43 makes zero trades in every deterministic block, failing the required minimum 30 per block. Independently of that support failure, OFF loses more than ON in all six active-seed base blocks and fails the drawdown-comparison condition for seeds 42 and 44. The exact independently recomputed screen equals the saved screen: support false, paired improvement false, stronger development false, and all three seed-improvement flags false.

All 36 sampled streams are negative, not merely their pooled totals. Every deterministic requested LONG count is zero; both seed-43 arms request only HOLD. Requested-action counts include ineligible steps, so they do not measure executed-entry opportunity probabilities or prove an implementation cause. Small sampled-mode OFF advantages cannot replace the deterministic primary gate. HOLD's zero net establishes inactivity rather than profitable signal.

The reviewed coordinator conclusion is supported: retain the existing daily-input baseline for continuity, do not promote OFF, and do not extend to 2M on this evidence. This finite-budget family-removal experiment does not identify clipping as the cause of losses, certify the baseline as useful, or prove daily inputs beneficial at every budget.

## Next decision and prior-work reuse

The narrowed zero-fit feasibility audit is defensible only as **transfer verification to the current v4.11 Futures lineage and these six prefix-trained v4.109 normalizers**. The 2026-09-29 data audit already reconstructed legacy daily raw EMA gaps behind clipping; its forensic investigation/catalog already examined four transformation stages, including exact-final normalization. Recoverability and saved-normalizer inspection are therefore not generally new work. Existing v4.107 merge fixtures and v4.108 stored clipping/grid evidence also remain complete.

Reuse the prior formulas and bounded statistics from versions/project_audit_20260929/data_audit.md, forensic_investigation.md and forensic/feature_catalog_* plus tests/forensic_feature_catalog.py and tests/full_audit_data.py as references. Do not execute legacy loaders. New work must first establish current source/timing/warmup/access feasibility, and distinguish frozen-checkpoint normalization from the unavailable historical online-normalization trajectory. The exact paired market-RMS equality verified here should be reused, not retested as a missing gate. No scaling choice should be selected using these observed PnLs, and no new fit follows automatically from feasibility.

That successor audit is pending and needs its own bounded design, data-access contract and applicable readiness review before new payload work. This result receipt does not satisfy those future execution gates.

## Scope limits and remaining work

No market parquet, protected TEST/September data or raw-source payload was read by this reviewer; no model fit or policy/environment replay was performed. Saved policy tensors and normalizers were loaded only for artifact inspection. The pinned input digest matches the dataset manifest; the coordinator separately records a fresh guarded TRAIN rehash in coordinator_verification.json. Exact funding-event counts behind each allowance were checked for internal formula consistency but not independently reconstructed from market rows.

The verified runner's deterministic final-pair replay assertions are covered by successful completion; this review does not claim a second inference replay. HOLD assertions ran in the original first-cell block/cost paths, with no separate saved HOLD trace. Native same-close execution, optimistic TP/barrier semantics, consumed-development scoring and the conservative non-proven numerical allowance retain their protocol limitations.

**Unresolved blocking findings: none for accepting this scoped failed result.** This final review is complete; its explicit exclusions do not make it pending. Coordinator continuity/sealing may now record the completed review. Profitability, independent confirmation and deployment remain unestablished.

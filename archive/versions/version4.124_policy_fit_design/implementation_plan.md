# Frozen-policy fit diagnostic Implementation Plan

> **For agentic workers:** Use superpowers:executing-plans for an approved implementation; no execution is authorized by this design document.

**Goal:** Evaluate fixed fitting-chronology windows with existing final policies and reuse saved later scores.
**Architecture:** A small version-local adapter around v121 study.evaluate; fresh child per stream with original model contracts, a separate diagnostic contract and unchanged native evaluator.
**Tech Stack:** Existing Python/PyTorch/SB3 runtime, NumPy, JSON/NPZ, PowerShell read-only monitor.
**Design:** [protocol.md](protocol.md). Project convention places this plan beside the version ledger.

## Global Constraints
- No production/pinned source writes, training/optimizer updates, protecteddata, collector ororders.
- Exactly36new streams/54passes,36reused later streams;7200active seconds/1GiBnew artifacts.
- Native flat-account/recurrent resets, economics, final normalizer and six final policies unchanged.

## Review Focus
- Valid-looking slice from the wrong period: exact index membership/length and source hash required before inference.
- Reusing later result with wrong pair or settings: fail provenance equality, never treat as comparable.
- Loaded normalizer changing in inference: assert settings and content before/after every pass.
- Sparse/all-HOLD or real insolvency: retain outcome; no favorable exclusion or zero-PnL fit-success label.
- Interrupted worker with partial output: preserve and stop; never silently retry or count it complete.

### Task1: Implement one bounded adapter and its readiness tests
Files in a NEW successor version (v124 design remains immutable): diagnostic.py, test_diagnostic.py, readiness_review.json, pins.json, watch.ps1.
Interfaces: fixed_matrix()->list[dict]; classify(fit:list[dict],later:list[dict])->str; evaluate_item(index:int)->saved receipt. Reuse original evaluator signature and inherited hash/worker/budget helpers without their training entrypoints.
- Write failing tests for the exact protocol ranges/order/counts, classification boundaries and all five Review Focus cases. Run them and establish specific assertion failures before implementation.
- Implement minimum adapter, no .learn path. Constructor rejects unknown/partial output, verifies approval and pins before payload access. Each unique item uses a new child; required repeat reloads model/env and uses same seed.
- Run focused tests and a tiny synthetic frozen-policy fixture (random initialized policy permitted, no optimizer/fitting) to verify same action/reward/ledger/RNG behavior as reused evaluator. Verify guard failures do not touch protected data or original files.
- Independent readiness review binds protocol, code/runtime/source pins, saved originals and proposed job matrix. No market execution if any blocker.

### Task2: Execute only after explicit replay authorization, then close the decision
- Verify actual process state, pairs and registry; guard TRAIN before hash/read; create exclusive output. Launch one controller/visible read-only monitor if requested.
- Run fixed36unique streams/54passes within cap. Hash/freeze pairs/RMS before/after; save arrays, summaries, ledgers, telemetry, repeat digests and provenance. Reuse later36streams by immutable reference and verify their completion/review hashes.
- Independently reconstruct accounting/DD/support/classification and exact matrix from saved outputs; verify original manifests unchanged. No new inference for final review.
- Record all6policies and bothmodes, explicit unresolved limitations and single next decision. Update ledger/root continuity via preserved predecessor mapping; no automatic followup run. A failed/inconclusive result closes this exact diagnostic without expanding it.

Self-review: intervals, data guards, frozen identity, matrix, budget, repeats and labels align with protocol. This plan is prospective; no tests, adapter or replay implemented in v124.

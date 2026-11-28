# Independent design, access and implementation readiness

Decision: **APPROVED for the registered zero-fit audit**, 2026-10-14. No unresolved blocking finding remains. Approval binds the exact pins below and permits only the already user-authorized bounded work. Actual reconstruction and interpretation still require the registered match gates and independent final review.

Reviewer: independent `daily_ppo_review` agent. Read current root status, default data-use registry, v4.109 completed ledger/final result, v4.110 protocol/plan/access contract, implementation/tests/pins, relevant feature/builder source and lineage metadata. Independently checked all 31 current pins, the runtime version equality, all 519 parent-manifest entries using v4.110's preserved README/status mapping, and all 48 source-contract records against historical download-manifest hashes/sizes. No TRAIN/raw archive payload, saved market normalizer contents or policy was read during this readiness review; no inference, fit, network or production edit occurred.

## Exact binding

- pins.json: `012c47d32fd8fddc0a42bb91838e74c64f719609d43de25f97b23c143f8d9ac1`
- protocol.md: `6a091657c7a50a5c3d720511f0546d67a1433e8e2322b8dd59d3546520b3ed57`
- implementation_plan.md: `a55191029587f876ffe7c64fd7d6d9e32b2cca17ac62dc98ff9ed2b1968a08db`
- source_access_contract.json: `89e1c82946f6e01ec5af1b1d683a8ffd851e26b9e3ff5b520999fc50582de5e6`
- audit.py: `550cd4043d81e65d227b134b090b263260fbf8641041c353a0516a5d98901609`
- Supplemental independent tests, test_readiness_review.py: `20300dfee6d3ee1ccd255f19f4a29f9a17d25e36195a83f4da154a634cfa4b32`.

Runtime matched: Python 3.14.6, NumPy 2.5.1, pandas 3.0.5, PyTorch 2.9.0+cu129, SB3/contrib 2.9.0. The reviewer test file is supplemental evidence bound here; the coordinator's 31 implementation/input pins remain unchanged by the reviewer.

## Assessment

The novelty is transfer of completed legacy clipping/normalizer analysis to current Futures lineage and v4.109 prefix-trained normalizers. Generic clipping, legacy preclip recovery, current grid integrity and the failed daily-removal result are already answered within their recorded scopes. No new outcome association, formula selection, training or profitability claim is part of this audit.

The separate, pinned access contract is sufficiently narrow: 48 distinct historical containers, 6712376 compressed bytes, from the original 2019-12-31 initializer through November 2023. Full-container byte hashing is explicitly authorized for integrity. The decompressed reader parses each timestamp first and stops at the first open after 2023-11-10 23:45 before converting or retaining that row's numeric close/close-time fields. Text decoding/buffering may encounter the future line; this is not a claim that future bytes never enter a buffer. The boundary test supplies poison future numeric fields and passes. Default registry access still precedes every current TRAIN hash/read; its reserved entries are unchanged. No broad legacy loader, raw parquet or network is invoked.

The allowlist is enforced by the hash-bound orchestration contract passed to the reader. The reader is a generic helper taking a record, not an independently exposed authorization service. Unknown path substitution would change the pinned contract and be rejected by the run preflight. Path escape and wrong hash cases fail before ZIP parsing; actual archive size/hash are checked before parsing and rehashed afterward. No claim is made to have freshly verified archive bytes during this review.

The pure reconstruction matches the documented two-field EMA/span/initialization, sample-standard-deviation window/minimum, epsilon, clipping and next-day availability recipe. Complete-day filtering, unique/contiguous raw grid and close-time validation, backward alignment, missing-value rejection and two actual-prefix checks address the relevant causal boundaries. Absolute tolerance 1e-8 with zero relative tolerance is prospective and unchanged. A mismatch is written as UNVERIFIED_RECONSTRUCTION, not silently promoted; its diagnostic plateau fields must not be interpreted as recovered current lineage unless both match checks pass.

Current feature source identity is compatible with the original manifest, while the builder byte mismatch remains an explicit provenance limitation. Successful two-field reproduction would establish only that narrow recipe/current-value correspondence, not a reproduction of the full original builder or all daily indicators.

The six normalizers are individually hash-pinned. Actual normalize_obs is called directly, with no environment stepping, model prediction or running-statistics update; mean/variance/count nonmutation is asserted. OFF masking happens afterward. Frozen statistics on fit rows are retrospective and cannot be reported as the historical online inputs. v4.109's verified paired market-RMS equality is reused rather than reopened.

## Tests and resolved finding

Independently reran **13 distinct synthetic tests**, all passing, in reviewer_tests_final.log. These include the nine implementation tests and four reviewer checks for hash rejection before opening ZIP members, malformed permitted closes/timestamps, suffix-change prefix invariance and finite-count reporting. Actual MarketVecNormalize.normalize_obs is exercised using synthetic state, including account preservation and nonmutation.

The initial implementation did not enforce the output-size limit and lacked time checks after the archive loop; it also did not bind package versions. The coordinator added pre-write serialized output-size rejection, cooperative checks through reconstruction/prefix/final integrity/pre- and post-output stages, and runtime equality against refreshed pins. The regression test and full suite pass. The original pins are preserved at baseline/pins_before_readiness_fix.json. No implementation or source pins were edited by this reviewer.

The wall limit is cooperative: an individual blocked file/OS/library call cannot be forcibly interrupted by these checks. A process that writes results and then fails the final time check must still be treated as interrupted/budget-failed; file existence alone is not a completion receipt. The coordinator should inspect the exit status/log before final result review. The 25 MiB cap is applied to serialized results before file creation, with exclusive no-overwrite creation.

## Execution and interpretation boundaries

Run once under the existing authorization, preserving logs and all source/data/checkpoint bytes. A successful process exit and independent result review are still required. This readiness does not certify raw completeness, successful reconstruction, predictive value, clipping as a loss cause, or profitability. It does not authorize reserved payloads, a scaling rewrite, another PPO fit, a 2M extension, collector restart or orders. Earlier failed gates remain failed.

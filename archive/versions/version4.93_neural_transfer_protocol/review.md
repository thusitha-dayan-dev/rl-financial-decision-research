# Independent protocol review

2026-10-13. Reviewer: `next_step_review`, separate read-only agent. Scope: protocol, implementation plan, relevant source/metadata and inherited decision. No fits, inference, model loading, market-row access or edits by the reviewer.

## Verified design evidence

- Independently recomputed all three membership counts/endpoints and fit-transform window unions.
- Matched delayed target math and funding interval to the existing payoff implementation; confirmed historical reference arrays are recorded.
- Checked 28 neural fits / 57,344 updates and 12 scalar history-tree fits.
- Checked the extractor's 2D frame adapter, shared 32-frame model information and implementation-plan consistency.
- Matched all 21 source/provenance hashes, including the actual `dataset_manifest.json` path.

## Findings resolved before freeze

1. Removed undefined “collapse” rejection; a null model approaching a constant fit mean is expected. Only specified control thresholds/nonfinite failures stop the adapter stage.
2. Added decision precedence and apparent-fit prerequisite for a forecast lead; undefined skill is based on zero reference SSE, not simply zero target variance. Shuffled stage metrics explicitly use true labels.
3. Specified shared-template/frontend/dropout training seeds and enforced deterministic algorithms.
4. Restricted the new prefix-causality claim to preprocessing of existing parquet. Upstream availability is inherited evidence with pinned provenance, not newly proved raw-to-feature causality.
5. Made the final classifier details explicit: every real seed compares to the same family's single seed-42 shuffled pooled score; the tree-null veto is pooled two-side outer skill >=0.01. These follow the reviewer's final recommended clarification.

Final reviewer disposition after main corrections: **GO isolated implementation; NOT READY market fitting**. No remaining implementation blocker. Numerical/runtime feasibility is unproven; six hours is a ceiling that may produce an incomplete study. Future runner/source tests, no-fit preflight and prelaunch review remain pending and are not claimed complete by this document.

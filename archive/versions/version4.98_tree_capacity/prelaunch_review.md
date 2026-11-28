# Independent implementation review

2026-10-13. Reviewer: tree_capacity_runner_review. COMPLETE within source and synthetic-test scope; GO for guarded no-fit preparation only. Candidate fitting and market-result validity are not established by this review.

Reviewed the v4.97 protocol and design receipt, current continuity/data registry, v4.98 plan and all four tree-capacity modules and their tests. This is the new fixed seven-leaf versus two-leaf comparison. Prior neural, reward, optimizer and entropy conclusions are unchanged.

The runner preserves twelve saved baseline scalar estimators, permits only twelve candidate scalar endpoints, checks expanded parameters for a leaf-only change, persists attempts before fitting and rejects unfinished attempts. Persistent one-hour total and ten-minute scalar caps, the launch lock/process check, fitting-disabled verification, and preserved completion verification receipts were reviewed. Access guards precede original-data reads, derived paths require allowlisting and hashes, source/runtime bindings are checked, and preflight must replay all frozen baseline stages and literal cash calculations before readiness.

The numerical rules match the reviewed F/E thresholds and precedence, including null veto, opportunity-weighted fold pooling, tie-HOLD, support failure, both crossing costs with identical actions, top-five removal, all observed UTC epoch weeks, and 2,000 paired draws with seed 49701. The separate verifier reconstructs all forecast metrics and optimization losses, economics including directions and stress outcomes, support and robustness diagnostics, saved bootstrap indices/quantiles and the final decision. It does not invoke primary report, action or classifier helpers. The inherited scalar metric routine was separately checked; exact constants receive explicit zero-variance/null-correlation semantics.

Resolved review findings:

- Added separate real versus paired-shuffle optimization-target losses and descriptive baseline margins.
- Added directional cashflow/forecast/stress-outcome summaries.
- Added a cap check immediately before worker start, after expensive preparation.
- Preserved the bound verification receipt on completed-run hash checks.
- Corrected exact decimal constants that floating-point reduction had misreported as having nonzero variance/correlation.
- Guarded nonfinite economic aggregates.
- Strengthened independent linkage between earlier means, fit-only target scales, common truths, forecast arrays, actions and stress economic labels.

Reviewer validation: `python -m unittest tests.test_tree_capacity_metrics tests.test_tree_capacity_data tests.test_tree_capacity_runner tests.test_tree_capacity_verify` passed 35 tests (7.956 seconds). Tests use synthetic arrays and temporary artifacts only. Verifier tests reject altered results, draw sequences, target scales and stress truths; exercise all-HOLD, undefined correlation, null-veto and budget exhaustion; and forbid primary reporting helpers during independent replay. Parent additionally reports its combined 64-test targeted suite passed, including 29 inherited dependency/access tests; this is attributed parent evidence, not a second reviewer execution.

No remaining blocking implementation finding. The JSON receipt pins the reviewed source closure. A source change invalidates this receipt until reviewed again.

Pending: actual no-fit preflight, actual saved baseline/model/array byte verification, current runtime/source binding at preparation, guarded TRAIN reconstruction, all-stage baseline functional replay, literal two-cost checks, and an independent review of the resulting readiness receipt. No original market arrays or models were opened by this review; no candidate fitting or inference was executed by the reviewer. No protected outcomes, collector restart, orders or profitability conclusion.

# Independent implementation readiness review

Reviewed 2026-10-13. Decision: **APPROVED FOR THE ONE BOUNDED ZERO-FIT QUALITY RUN**. This is implementation readiness, not a quality pass, predictive evidence, or permission to fit a model.

The independent reviewer read AGENTS.md, the registry, current v4.101 root status/ledger, v4.101 quality_protocol.md, and v4.102 plan, sources, implementation and fixtures. Prior metadata evidence established archive-key availability only. This review newly assesses whether the frozen implementation can safely test archive integrity, TRAIN coverage and delayed premium construction. Actual archive schema, coverage, values and feature usefulness remain unassessed here.

## Findings resolved before approval

1. A changed ETag/size stopped the reader but dropped the returned response headers. An independent fixture reproduced the missing receipt. The transport now records structural response headers before comparison and also compares normalized Last-Modified with the pinned source metadata.
2. Reader failures lacked the protocol's safe structural diagnosis. Row errors now identify filename and row number; coverage errors identify expected/observed boundaries or row counts. These messages do not contain OHLC values.
3. The source manifest now carries explicit per-object close masks and expected row counts. Preflight derives them independently from month ownership and global TRAIN bounds; the runner applies and checks each archive's coverage before fetching the next archive.

No unresolved blocking findings remain in this scope.

## Checks and evidence

- Independently ran `python -m unittest -v test_quality test_transport test_readiness_review`: all 25 tests passed; exact output is in readiness_tests.log. Eight fixtures were added by this reviewer. Source hashes were stable across this test run.
- Matched all 47 exact archive keys and storage metadata records to v4.101 metadata_summary.json; all four input hashes match and all three previously sampled advertised checksum bindings match.
- Independently recalculated all monthly masks: they form a contiguous 132,938-decision TRAIN grid, agreeing with v4.11 manifest metadata. The last January bar belongs to January by open timestamp even when its completed-close boundary is February midnight.
- Inspected timestamp/schema parsing before numeric OHLC conversion; exact optional headers, ignored fields, negative/zero premium, epoch milliseconds, source-month membership, ordering, duplicates, gap rejection, strict expected CSV member and decompression limits.
- Fixtures verify both TRAIN ends, unknown header rejection, multiple ZIP members, compressed-size rejection before unzip, checksum refusal, delayed eligibility, no implicit gap fill, one/two-row level/change burn-in and prefix/future-append invariance.
- Inspected checksum-first fetching, payload digest before unzip, exact URL membership, no redirects/retries, shared 120-request/1,800-second/20-MiB limits, 1-MiB ZIP and 16-KiB checksum caps, 2-MiB member and 80-MiB cumulative decompression caps, failed request receipts, existing-run refusal and completion fingerprints.
- readiness_review.json binds exactly the eight runner.CODE paths and their SHA256 hashes. The actual preflight is checked after writing that receipt without invoking run().

## Scope and limitations

No network requests, saved market row access, protected outcome access, model loading, training, collector actions or production changes were performed by this review. Synthetic ZIP/HTTP fixtures and metadata documents are the only data inspected. The run directory did not exist at review time. This is a scoped utility review, not a fresh whole-project or production PPO review.

The 15-minute availability delay is a conservative research assumption, not authenticated publication latency. urllib cannot forcibly cancel every DNS/OS operation; late responses are rejected and socket timeouts use the remaining deadline. Source changes, unknown schemas or incomplete coverage must stop execution and retain diagnostics. Quality success only permits designing a separately reviewed paired information comparison. It does not establish profitability or reopen failed historical gates.

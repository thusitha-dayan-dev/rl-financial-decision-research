# Bounded premium metadata audit

Authority: v4.100 next_decision.md, user continue. This is a read-only network metadata audit with zero fits/market payloads. Isolate new audit utilities and receipts here; no production code modifications or historical pin refresh. Root byte copies are preserved first.

1. Implement/test a strict metadata-only client: exact official documentation URLs, exact TRAIN-year listing prefixes, archive HEAD/checksum GET only, no redirects or retries, 60 total attempts, 900 seconds, 1 MiB per response/10 MiB total, checksum16 KiB. No automatic retries. Fail closed on budget/route errors; save receipts even on transport failure.
2. Resolve archive naming from official downloader source, then list four TRAIN calendar-year prefixes; inspect only object keys, sizes and checksum availability. Expect47 monthly keys January2020-November2023, counting boundary months as metadata only. No row-coverage assertion. If source unavailable/inadequate, close without substitute feature family or fit.
3. Cross-check fixed boundary/middle archive HEAD and checksum text if listings support them. Listing retrieval within budget, no future/protected calendar prefix; object GET denied.
4. Record findings, independent review, parent/evidence integrity, root continuity and stop/next decision. No quality payload access in this stage.

Ruling: keep a version-local read-only audit helper in the existing codex/research-recovery checkout, since the research evidence is untracked and copying it into a new Git worktree would omit the required receipts. No root implementation changes. This uses the version directory as artifact isolation, not a claim of an independent Git worktree.

Novelty: historical premium source availability remains unverified; settled funding/activity are completed comparisons. Documentation existence does not establish any predictive edge. Tests cover access and budget invariants, not a profitable strategy. No whole-suite claim is necessary for a version-local stdlib utility that does not import production/data readers.

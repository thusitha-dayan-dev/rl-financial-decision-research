# One-day premium recovery: SOURCE_INCOMPLETE

2026-10-13. The single reviewed daily archive probe completed. It does not recover the missing monthly bars. Both official representations contain the same 91 December 1 bars and omit the same five. The 364 shared OHLC values agree exactly under Decimal comparison. No candidate patch exists; the complete-coverage premium route remains closed.

## Result and scope

The fixed four requests (HEAD ZIP, HEAD checksum, GET checksum, GET ZIP) completed in 2.392 seconds, with 2,116 downloaded body bytes. Daily SHA256: `6975115662f58f0a6c7215a58ba0b8dc70d233868f1d08ff8a3f26dab0967e7b`. Storage metadata stayed consistent and the official checksum matched.

Daily file: 91 of 96 expected rows. The saved monthly file has 2,971 rows; only its 91 December 1 rows had OHLC converted, while the other 2,880 rows were excluded before numeric conversion. The shared bars produce 364 exact OHLC matches. Missing completed closes: December 1 at 23:00, 23:15, 23:30, 23:45 and December 2 at 00:00 UTC. All five opens belong to December 1.

This supports a gap shared by the two current official archive representations, rather than a local corrupted download or a monthly-file-only omission. It does not establish why the provider omitted the bars, independent exchange truth or historical real-time availability. Premium was absent from older training, so this gap does not explain older negative results.

## Verification

Protocol design independently approved; implementation independently reviewed and pinned before access. Twenty-one scoped synthetic tests passed, including seven reviewer fixtures and end-to-end candidate/failure receipt cases. One review finding (missing counts inside candidate patch provenance) was fixed before access. Real preflight verified 11 code/protocol/test hashes and seven input hashes. Original v4.102 artifacts remain unchanged, including STOP_COVERAGE_GAP; parent 58-entry verification uses exact root originals preserved in baseline.

The actual result is SOURCE_INCOMPLETE. A completed probe is not a passed quality gate. [Final independent saved-evidence review](postrun_review.md) completed and confirmed the same gap and all 364 overlapping OHLC comparisons. No full-project or profitability verification is claimed.

## Current decision and next boundary

Close this exact daily recovery route. No repeat run, interpolation, date removal, REST/1m fallback, remaining 35 monthly downloads, feature integration or training is selected. No command is required from the user.

Before any further market fit, a substantively different information or strategy hypothesis needs a fixed, defensible protocol tied to the [existing synthesis](../version4.100_research_synthesis/evidence_matrix.md). There is no evidence-supported new training command from this result. Historical checks of reward arithmetic, entropy, optimizer, costs, flow, settled funding and neural/tree capacity stay completed within their recorded scopes. Premium information's predictive usefulness remains untested because its full-coverage prerequisite failed; this is not a finding that premium has no predictive information.

Collector stays stopped; TRAIN is development-only and reserved outcomes remain gated. No live orders or deployment.

## Evidence

- [Protocol](protocol.md), [design review](protocol_review.md), [implementation plan](plan.md)
- [Readiness review](readiness_review.md), [tests](green_tests.log)
- [Result](run/result.json), [request receipts](run/downloads/requests.json), [completion hashes](run/completion.json)
- [Ledger](progress.md), [saved evidence verification](saved_evidence_verification.json)

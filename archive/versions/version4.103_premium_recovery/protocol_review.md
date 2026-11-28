# Independent recovery protocol design review

Decision: APPROVED_DESIGN_ONLY. No design blockers found. This is not implementation readiness or permission to issue requests before the separately required readiness review.

Scope: protocol.md and protocol.json against AGENTS.md, the registry, current root status, v4.102 completed-work ledger, plan, gap diagnostic, readiness and postrun receipts, pinned reader, and v4.101 original quality protocol. No network, archive-payload inspection, OHLC conversion, model, fit, collector action or protected-data access occurred in this review. The existing monthly ZIP digest is supported by the pinned postrun receipt; its payload was not independently rehashed or parsed here.

The genuinely new uncertainty is whether the exact official daily 15m representation exists and can supply the five missing bars with an exact overlap reconciliation. The prior checksum-valid monthly result already establishes the declared source-content coverage failure; it neither establishes archive-producer cause nor explains earlier model losses. Daily metadata availability remains unverified.

The protocol correctly owns bars by open date: all five missing completed closes map to December 1 opens 22:45 through 23:45 UTC. The frozen daily grid contains exactly 96 aligned opens, leaving 91 overlaps and 364 OHLC comparisons. Every overlap requires exact numeric equality of all four Decimal OHLC values and exact timestamps, with no float tolerance or chosen rounding. The timestamp-first monthly mask excludes other days before numeric OHLC conversion. A second representation from the same provider is properly distinguished from independent exchange truth and contemporaneous historical availability.

The two exact HTTPS URLs, fixed HEAD ZIP / HEAD checksum / GET checksum / GET ZIP sequence, metadata freeze and change rejection, checksum-before-decompression, member/schema rules, no redirects/retries, four-request / 180-second limits and byte/decompression limits form a narrow bounded probe. No alternate date, family, REST endpoint, interval, automatic retry or fallback is selected. Failures close this probe.

A successful candidate patch is separately saved evidence of five recovered rows only. It does not modify the monthly archive, relabel v4.102 STOP_COVERAGE_GAP, establish later-month coverage, integrate a feature, approve training, or establish profitability. The other 35 archives remain outside this probe.

## Requirements still pending before execution

- Implement and test every declared safety and comparison rule, including exact request order/methods, failed-attempt accounting, metadata comparison, no-overwrite, and readiness/source-pin enforcement.
- Define deterministic numeric grammar/length bounds in code; use finite Decimal comparisons without arithmetic normalization, context rounding or float serialization. Preserve patch values exactly. Cover positive, negative and zero values, alternative equivalent text, malformed/nonfinite/overlong values and any-OHLC conflicts.
- Prove daily exact-grid and monthly exact-91-subset checks from saved payloads during the reviewed probe; this design review verifies only the frozen arithmetic and previous receipts.
- Obtain a separate independent implementation/readiness receipt binding protocol, implementation, tests and all inputs before any requests or numeric monthly comparison. Code details are not approved by this report.
- Reconcile final request/body/provenance receipts and comparison arithmetic independently without new network; keep failures and historical receipts immutable.

These are implementation/readiness obligations already required by the design, not missing design blockers or a claim that tests passed. No additional research criterion is needed before coding this bounded probe.

Seven protocol input hashes match current bytes. Protocol hashes are recorded in protocol_review.json. No root or protocol file was changed by this reviewer.

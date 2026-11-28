# One-day reconciliation implementation plan

Goal: execute the reviewed protocol once, without modifying the failed parent result.
Spec: protocol.md and protocol.json. Execute inline; independent reviewer handles readiness and final evidence review.

Architecture: stdlib-only reader.py for bounded Decimal CSV parsing/reconciliation; transport.py for the two exact URLs and four requests; runner.py for pinned preflight and receipts. Tests use synthetic ZIPs and fake network responses, never live data. No training modules imported.

- [ ] Write synthetic reader/transport/preflight tests and observe missing implementation failures.
- [ ] Implement reader, fixed transport and runner; run focused tests.
- [ ] Independent readiness review binds code, protocol, tests and plan before payload access.
- [ ] Check processes; execute exactly one bounded run; independently reconcile saved evidence.
- [ ] Update root status, README and ledger; verify parent preservation and seal final manifest.

Constraints: one December 1 2020 daily archive; at most 4 requests,180 seconds,512KiB total body; no retries/redirects. Monthly source immutable. Numeric grammar is ASCII signed decimal with optional exponent, <=64 characters and exponent magnitude <=1000; preserve Decimal exact value with str() serialization, no quantization/float conversion. All timestamps validated before outside-day OHLC exclusion. Numeric bounds are parser resource restrictions fixed before access, not market thresholds.

Review focus: midnight open-day ownership; poisoned outside-day fields; exact four-field comparisons; partial/late or changed-metadata HTTP receipts; readiness and no-overwrite failures. Tests must cover these. Full project training tests are outside this version-local stdlib diagnostic; report only scoped verification.

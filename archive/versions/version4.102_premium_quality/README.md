# v4.102 — Premium reader implemented; quality run stopped on an archive gap

2026-10-13. **The strict full-coverage quality gate did not pass.** Reader implementation and independent pre-access review completed; one bounded run stopped at December2020, with artifacts preserved. There is no model training or feature promotion.

## Verified result

- The first11 monthly archives (January–November2020) pass the declared in-range calendar checks, contributing29,665 TRAIN rows in memory.
- The twelfth file, BTCUSDT-15m-2020-12.zip, matches its official checksum but has2,971 rows instead of2,976. Five completed-close timestamps are missing:2020-12-01 23:00,23:15,23:30,23:45 and2020-12-02 00:00 UTC. These correspond to open times22:45–23:45 UTC, not an invented execution period.
- SHA256: `920ba7cffac4b3b78bd85feed8c1ca8e8225dbfb088b4292d8465360507fdd52`. The saved bytes match the downloaded official checksum and the prior metadata ETag/size. This supports a source-content gap rather than local download corruption; it does not identify why Binance's archive lacks the rows or establish that another endpoint would contain them.
- 24 requests downloaded757,119 body bytes, with no retries/redirects; the run stopped after12.91seconds. The remaining35 archives were not requested. January's boundary-month bytes include earlier candles, but numeric OHLC conversion only occurred after the TRAIN mask. No processed price/return outcomes, VAL/TEST/September or models were opened.
- No final feature dataset or completion receipt was produced. The partial run has status `stopped`, not complete/success. No gaps filled, rows dropped, dates moved, source family substituted or gate relaxed.

[Gap diagnosis](gap_diagnostic.json), [original run status](run/status.json), [source/request receipts](run/downloads/requests.json) and the offline [timestamp-only verifier](verify_stopped.py) preserve the evidence. The source files are from the exact official Binance URLs recorded in the frozen [source manifest](allowed_sources.json), not a new live collector.

## Implementation and verification

The version-local reader enforces epoch-ms/15m boundaries, one expected CSV member, compressed/decompressed size caps, an exact known12-column schema, finite negative/zero premium OHLC, ordering and duplicates. It masks by completed close before converting OHLC. Every monthly source has an explicit allowed close interval and expected row count. Future features use a fixed15m observation delay, with no pre-TRAIN fill and initial missing counts1/2 for level/change. This is an assumed conservative availability contract, not authenticated exchange publication latency.

The no-overwrite runner requires an independent hash-bound readiness receipt before download; checksums precede ZIP reading. Twenty-five synthetic tests pass, including8 reviewer fixtures. Review corrections added changed-header preservation, Last-Modified checks, safe structural row diagnostics and explicit monthly masks. [Readiness review](readiness_review.md) approved this exact one-run implementation; it did not promise actual quality. That scope remains complete even though the real quality gate failed.

The postrun verification checks the saved12ZIP/checksum pairs and timestamp coverage without numeric OHLC conversion. Historical parent sources/models/results remain unchanged. Tests are scoped to these isolated stdlib helpers; no fresh full project training suite or scientific performance rerun is claimed.

## Current decision and next boundary

Close this exact complete-coverage route at **STOP_COVERAGE_GAP**. Do not rerun runner.py, continue the other35downloads, interpolate, forward-fill missing bars, silently shorten history, or train a model on this partial result. The gap is not an explanation for previous model losses: these premium features were not used by those models.

The remaining actionable question is narrowly whether the same historical premium bars can be recovered from another official representation with independently reconciled provenance. That would require a separate source-recovery protocol fixed before fetching it, restricted to the exact affected dates and overlapping timestamps, with explicit acceptance/rejection criteria. No such alternate-source recovery is executed or approved by this quality receipt; it cannot retroactively turn this failed run into a pass. This is a possible integrity investigation, not an automatic feature/model search. If a defensible recovery design cannot be established, this feature route stays closed.

The profitable-model objective remains unresolved. Collector stays stopped; reserved outcomes remain gated; no live orders or deployment. [Ledger](progress.md) and final review/verification receipts record completed versus unperformed work. No training command is required from the user.

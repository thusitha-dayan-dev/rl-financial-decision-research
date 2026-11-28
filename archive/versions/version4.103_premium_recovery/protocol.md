# One-day premium archive reconciliation protocol

2026-10-13. User requested the narrowly bounded recovery investigation after v4.102. Objective: determine whether the official daily representation supplies the five missing premium bars with consistent overlapping evidence. This is source-integrity work; no prediction, trading decision, return analysis, fitting or integration into production.

## Prior result and novelty

v4.102 remains STOP_COVERAGE_GAP: the checksum-valid December2020 monthly premium archive lacks five15m closes from2020-12-01 23:00 through2020-12-02 00:00 UTC. Its first11monthlyarchives passed declared coverage; the other35 were never requested. This study changes exactly one source representation for the affected date, not the instrument, feature family, interval, missingness gate or old result. It cannot establish the cause of older model losses.

Three approaches were considered: daily15m of the same premium family; aggregate another1m representation; query historical REST. Select only daily15m, because its overlapping bars can be compared directly without introducing aggregation/endpoint semantics. Other approaches are excluded from this fixed probe, including automatic fallback when the daily file is unavailable. A matching daily file would be a second representation from the same provider, not independent exchange truth.

## Exact scope and request order

Machine authority: [protocol.json](protocol.json). Candidate key (existence not yet verified): `data/futures/um/daily/premiumIndexKlines/BTCUSDT/15m/BTCUSDT-15m-2020-12-01.zip`, with adjacent `.CHECKSUM`. Expected sole member: `BTCUSDT-15m-2020-12-01.csv`.

The fixed date follows **open time**. All five missing bars open on December1,22:45–23:45 UTC, even though the last completed close is December2 midnight. No December2 file or neighboring date is needed. Allowed daily opens are December1 00:00 through23:45 UTC,96slots; completed closes are00:15 throughDecember2 00:00 UTC. All are inside existing TRAIN. No new warmup, VAL, TEST or September access.

After independent readiness review, use at most4requests in180wall seconds: HEAD daily ZIP, HEAD checksum, GET checksum, GET ZIP. No retries/redirects or other hosts/routes. Metadata nonavailability, ambiguous Content-Length, missing ETag/Last-Modified, or non200 stops the probe. Freeze HEAD metadata before the two GETs; compare normalized metadata at GET and stop on changes. Every attempt, received metadata, bytes and completion time is recorded, including failures. Cap ZIP256KiB, checksum16KiB, total body512KiB and daily decompression256KiB. Network limits are enforced before requests/per-read/acceptance; no claim of hard OS/DNS cancellation. A current probe can establish present archive availability, not historical real-time publication.

The checksum must name the exact ZIP and contain one SHA256. Verify ZIP digest before decompression. Require one exact unencrypted regular CSV member, no extra members/path traversal, bounded advertised and actual decompression, maximum4096bytes/CSVline. No executable source downloads.

## Reader and comparison

Pin and reuse the previously downloaded monthly ZIP SHA256 and original source/protocol/review receipts. No re-download or mutation of it. Read registry before payload access. Timestamp/schema parsing may inspect its December rows; only rows whose **open date is December1** have OHLC converted. Other monthly rows are excluded before numeric conversion and not logged/exported. Report skipped counts. Unlike v4.102's close-only quality output, this probe compares four premium OHLC fields, not traded-price returns.

Accept only the two exact known12-column header conventions from pinned v4.102 quality.py or a headerless12-column file. Validate epoch milliseconds,15m alignment, close=open+899999ms, correct source date/month, monotone unique timestamps, finite negative/zero premium and OHLC ordering. Decimal numeric equality handles `0.1` and `0.100` as equal without binary float tolerance. Parse and compare all four OHLC values; ignored columns are not volume or flow features. Reject nonfinite/malformed/overlong numbers without displaying raw field values.

First independently confirm the saved monthly date subset has exactly91timestamps, missing exactly the five frozen timestamps and no extras. The daily file must have exactly96rows with all expected timestamps. Every one of the91overlapping bars must match all four monthly OHLC values exactly under Decimal numeric equality (364comparisons), plus matching open/close timestamps. No mismatch allowance, chosen rounding or post-result tolerance. A complete daily file that disagrees is CONFLICT, not a usable correction.

If and only if all conditions pass, save a **separate candidate patch** containing the five new OHLC rows, timestamps, source hashes, request/source identifiers and reconciliation counts. It is research evidence only. Do not edit original monthly data, previously saved features, registry, models or failed receipts. No feature dataset or economic result is generated by this probe.

## Fixed outcomes and next boundaries

- `CANDIDATE_PATCH_RECONCILED`: daily complete and all91overlaps exact, all integrity/schema rules pass. Supports designing a new successor quality protocol that would explicitly combine immutable sources. Does not pass v4.102, approve a fit, prove authentic historical availability or establish that remaining35months are complete.
- `SOURCE_UNAVAILABLE`: a required daily object/metadata cannot be obtained. Close this probe without REST/1m/other-day fallback.
- `SOURCE_INCOMPLETE`: daily rows still missing or monthly date subset differs from frozen evidence. No gap filling or dates removed.
- `SOURCE_CONFLICT`: any overlapping OHLC/timestamp inconsistency. Preserve evidence; no source picked according to favorable prices.
- `INTEGRITY_OR_BUDGET_STOP`: checksum/schema/metadata/size/deadline violation. Stop with exact structural diagnosis; no automatic retry/resume.

No result launches the remaining35monthlydownloads or any training. A future source-composition quality protocol requires its own fixed merge/conflict/coverage rules and implementation review before execution. Any repair preserves the historical failure as failure. If the daily probe fails, this selected recovery route closes; do not invent an alternative study merely to continue.

## Required checks before access

Synthetic tests must cover open-day versus close-midnight ownership; exact91overlap/5patch; equal Decimal text with differing formatting; any-OHLC conflict; missing/duplicate/extra timestamps; negative/zero/NaN fields; outside-day nonnumeric OHLC sentinel never parsed; corrupted checksum; unexpected member/decompression cap; exact URL policy, request/byte/deadline/redirect limits; changed HEAD-to-GET metadata; no-overwrite and readiness/source-pin failures. Review binds protocol, code and tests before requests. Final independent review reconciles saved requests, hashes and comparison arithmetic without extra network.

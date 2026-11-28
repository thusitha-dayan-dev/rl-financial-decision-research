# Proposed next implementation — premium input quality, zero fits

This protocol follows v4.100's bounded decision and v4.101 metadata availability. It is a quality/causality study, not a predictive experiment. Implementation and independent readiness review are required before row access. No model, outcome correlation, selected-trade scoring, feature ranking, parameter search or model loading occurs.

## Fixed source and access

- Instrument BTCUSDT USDT-M; family `premiumIndexKlines`, interval15m. Read research/data_use_registry.json before access. Existing TRAIN close-decision interval only:2020-01-27 00:00:00 through2023-11-11 18:15:00 UTC inclusive, verified against the v4.11 dataset manifest metadata. No processed price/return outcome rows, VAL, TEST or September, no unspecified warmup extension.
- Before execution, freeze an allowed-source manifest from the47 exact keys in metadata_summary.json with archive/checksum URLs and bound calendar masks. No dynamic source discovery, alternate family substitution or later-month files.
- Fixed request budget120 total including failed attempts, deadline30minutes wall, no redirects, at most one retry per failed request only within that shared budget. Prefer zero retries for integrity/schema failures. Exact allowlisted archive/checksum URLs only. No live API/collector.
- Per ZIP maximum1MiB, combined downloaded ZIP/checksum bodies20MiB, checksum text16KiB. Record actual byte counts and failed requests. Each archive must have one expected CSV member, no encrypted members/directories/path traversal, advertised uncompressed size at most2MiB and actual streaming decompression total at most80MiB across all files. Stop on budget, compression or integrity failure, preserving receipts.
- Download checksum first; require one exact filename and SHA256, then verify ZIP bytes before decompression. Record source URLs, fetch time, SHA, archive storage metadata and allowed bounds. A changed archive since v4.101 is recorded and requires source-integrity review, not silent replacement of the metadata snapshot.

## Boundary reader and schema

Monthly January2020 and November2023 include rows outside TRAIN. Downloaded compressed bytes necessarily contain them; report that fact. For every row, parse only timestamp/schema structure until its open/close boundary is established. Do not convert, summarize, log or export outside-range OHLC values. Record counts of skipped timestamp rows. The source archives span no reserved TEST/September interval; outside-TRAIN rows remain excluded even though they are earlier than reserved TEST.

Accept only an explicitly validated12-column premium kline schema, with optional exact known header. If the observed schema differs, stop and preserve a structural diagnosis; do not infer a new interpretation and continue. Ignore columns documented as ignored: they are not trade volume/count/flow. Premium values may be negative or zero; do not use positive-price validators or log-price transforms.

Normalize integer epoch timestamps under one documented unit; require15-minute aligned opens and close=open+900000-1ms. Map the completed-close boundary to close+1ms. Verify source-month membership, ascending times, unique timestamps and OHLC ordering/finite values on in-range rows. Reject duplicates/conflicts, gaps and nonfinite values; do not interpolate, backfill, slide the scoring dates or remove bad periods to obtain a pass. Report the exact offending timestamp/structural count without unrequested out-of-scope values.

## Fixed prospective feature construction

At decision time t, use only a premium bar whose completed-close boundary is <=t-15minutes. This full-bar availability delay is a conservative research assumption, not authenticated real-time latency. Candidate quality outputs are (1) delayed premium close in bps and (2) difference from the immediately preceding completed premium close in bps. No fitted transforms, optimized windows or threshold selection.

Do not substitute mark/index basis or last-settled funding for premium. Do not fill the initial delayed-feature burn-in using pre-TRAIN data. The first one/two TRAIN timestamps will lack level/difference respectively under this scope; report them explicitly. Verify all later required timestamps are covered. This audit cannot assert unchanged matched model memberships before a later comparison specifies them. Any later readiness check must either show that existing required memberships already exclude this declared burn-in, or stop and predeclare a new paired-membership protocol before predictive outcomes; no silent dropping of rows from an existing baseline.

Run fixtures for negative/zero premium, first/last boundary, epoch units, wrong market/month, duplicate and missing row, future append invariance, availability just before/at eligibility, and invalid checksums/ZIP size guards. Compare prefix-only construction against the same prefix of the full allowed sequence. Quality output may include in-scope feature missingness, ranges and nonfinite/constant counts; it may not correlate inputs with returns or choose another feature based on those ranges.

## Outcome and stopping decision

Report archive integrity, calendar coverage, skipped rows, initial burn-in, schema/causality checks, output/source fingerprints and assumptions. Fully verified quality permits **designing** one incremental-information comparison; it does not authorize that fit. An unresolved source/schema/coverage/causal issue stops this path for diagnosis without an automatic model, source, interval or collector substitution. No quality result can retroactively pass any failed historical gate.

Before a later fit: explicit delayed target/execution contract, one paired baseline/augmented recipe and shuffled control, fixed chronological memberships/fit budget, both fee/crossing scenarios, forecast/economic/support criteria, and independent review. Production PPO sampled-risk and independent confirmation requirements remain separate. This document is not evidence that those conditions have passed.

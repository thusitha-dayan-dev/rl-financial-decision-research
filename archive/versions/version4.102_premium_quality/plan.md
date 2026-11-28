# v4.102 premium quality implementation plan

Authority: user-approved v4.101 quality_protocol.md. Use isolated version-local stdlib helpers; preserve untracked historical evidence and root bytes. No production change/worktree migration, no model/dataframe imports, no outcome reads or fitting.

1. Freeze47exact sources and TRAIN close masks, pin parent metadata/registry/protocol. Implement timestamp-first reader, strict ZIP/schema/integrity, delayed level/change features; red/green synthetic tests.
2. Implement fixed-budget no-redirect/no-retry checksum-first client and no-overwrite runner. Code/input/source review before first payload. Stop on first unresolved integrity/schema/coverage issue. Pre-run approval binds sources/test/manifest hashes.
3. One quality run, maximum120requests/30min/20MiB, bounded decompression80MiB. Save requests, checksums,source receipts, skipped timestamp counts; no outsideTRAINOHLC conversions. No retries/resume/overwrite without separate diagnosis.
4. Verify output timing/coverage from allowed saved premium inputs, independent readout, update root and ledger and seal.

Implementation rulings: epoch milliseconds only; reject unknown units. Optional exact Binance12-column header only (two fixed naming conventions documented in reader). Ignore non-OHLC payload fields; zero/negative premium valid. Monthly boundaries use open-month membership; exposure before/after TRAIN is compressed bytes/CSV field strings only, never numeric OHLC. The timestamp-first mask precedes four numeric conversions. Feature availability is a research15m lag assumption. First level row and first2change rows are missing with no pre-TRAIN fill. No same-row market targets or predictions.

Runtime readiness review required before rows; current NOT_READY. The utility-only changes require focused safety/causality/transport tests, not a new full model-training suite. Preserve failed and partial artifacts if stopped.

# Current Futures daily representation audit

2026-10-14. User approved this zero-fit audit. Reuse the 2026-09-29 legacy forensic formulas/catalog and v107/v108 evidence. New hypothesis: existing clipping compresses distinct daily trend magnitudes in current v4.11 Futures data even after the prefix-trained v109 frozen normalizers; whole-family removal in109 did not isolate this. No outcomes, correlations, policy predictions, fitting or scaling selection.

## Scope and access contract

Only current v4.11 consumed TRAIN (132938 rows, pinned digest), exact six109 final normalizers, lineage manifests and source code. Default registry remains unchanged. require_access is mandatory before TRAIN hash/read. Feature-only daily raw reconstruction uses exactly48 prelisted local containers in source_access_contract.json:2019-12-31 initialization day and2020-01 through2023-11 months. No network or broad raw parquet. These are historical inputs and warmup for consumed TRAIN, not released TEST/September. Exact container bytes may be hashed; only timestamps are examined at the end boundary before numeric OHLC parsing. Stop at first timestamp beyond2023-11-10 23:45 UTC; no future numeric fields retained. This is the final complete daily bar available at TRAIN end2023-11-11 18:15. Warmup starts at original source initialization2019-12-31. Validate path, allowlist, size and hash before each open. Max48 archives,10MiB compressed,60MiB per decompressed member,60min wall audit, outputs below25MiB. No unknown raw path, new data or test interval.

## Computation

For the current prepared60market inputs, report all15 daily columns plus two trend fields per seed/arm over the exact109 fit prefix and three score blocks. Use actual frozen saved normalize_obs then daily OFF mask, never update RMS or call model.predict. Record finite counts, min/max/mean/std, quantiles, unique values and boundary saturation. Frozen-prefix statistics are retrospective on fit rows, not original online training observations. Reuse109 exactpaired marketRMS equality as completed evidence.

From allowlisted raw15m close, require exact unique contiguous15m timestamps and finite positive closes, correct close timestamps. Construct only complete96-bar daily close, shift index+1day to availability. EMA50/200 adjust=False starting2019-12-31; raw ema_cross=(EMA50-EMA200)/(EMA200+1e-10), dist=(close-EMA50)/EMA50. Divide each by rolling30 sample std(min_periods4)+1e-8; clip[-5,5]. Backward-asof with2day tolerance to TRAIN decisiontimestamps; refuse missing output. Compare both reconstructed clipped fields with stored currentTRAIN with absolute tolerance1e-8, zero relative tolerance. Report exact/max errors; do not alter tolerance post-result. If mismatch, stop reconstruction claims and diagnose source identity rather than proposing scaling.

Verify actual-prefix invariance at2021-01-01 and2023-01-01, and daily source availability<=decision. Summarize raw/preclip distributions mapped to each +/-5 plateau, daily unique-source counts, total clipped rows and longest consecutive clipped daily run with sign. Distinguish repeated15m observations from distinctdaily bars. No reconstruction of unrelated daily indicators or original online RMS.

## Provenance limitation and decision

Current feature_engineering.py matches original v4.10 feature-code digest; current build_futures_dataset.py DOES NOT match original builder digest. Preserve both digests; don't assert full original builder byte identity. Independent two-field reconstruction must match actual storedTRAIN, archive hashes and availability to support narrowly verified recipe behavior despite this provenance limitation. No regeneration of production files or change to historical manifest.

If values/prefix fail: reconstruction unverified, audit cannot justify a feature intervention. If exact matched magnitudes collapse upstream and remain indistinguishable after saved normalization: representation loss established for these channels; this does NOT establish predictive information, cause of PPO loss or profit. It can justify designing one separately preregistered sign-preserving representation comparison, without selecting a formula or running it here. If little additional distortion, document it and avoid another generic scaling search. Retain daily baseline/no2M.

## Readiness and final review

Before market reads: synthetic tests cover timestamp-first boundary rejection with poison future numeric fields, headers, wrong hashes/unknown paths, missing/duplicate candles, incomplete day, sign/scaler identity, daily availability/prefix invariance and saturation collisions; independent design/implementation readiness binds exact sources/contract. Afterwards verify immutable sources/data/model receipts, independent result review and coherent root/ledger. Collector remains stopped and protected outcomes untouched.

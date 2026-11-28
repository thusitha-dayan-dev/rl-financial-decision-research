# Paired Spot/perpetual data readiness — complete

29 October 2026, Asia/Colombo. User-approved data preparation and quality assessment only. **Decision: PROCEED to a fixed exploratory carry-screen design, with explicit missing-data and settlement-mark limitations. Not ready for unrestricted backtesting, live execution, model training or a profitability claim.**

The genuinely new evidence is verified paired Spot/perpetual prices over the consumed TRAIN calendar, funding-time/rate reconciliation, and measured data defects. The completed PPO/CLOSE and finite-class decision-value failures are unchanged. This task does not explain the original PPO's losses; it establishes inputs for a distinct economic hypothesis.

## Results

UTC decision grid: **2020-01-27 00:00:00 through 2023-11-11 18:15:00**, inclusive, 132,938 quarter-hour slots. Source candle-open times are 15 minutes earlier than these decision times. No VAL, TEST, reserved September, model inference or strategy replay was used.

| Input/check | Verified result | Meaning |
|---|---:|---|
| Monthly archives | 188 / 188 checksum verified | 47 Spot, 47 perpetual candles, 47 mark candles, 47 funding |
| Additional daily mark archives | 9 / 9 checksum verified | Recover monthly omissions without interpolating |
| Legacy Spot reuse | 47 / 47 files match official Spot checksum | Existing names alone were not trusted; no Spot payload download needed |
| Perpetual candles | 132,938 / 132,938 | All OHLC values exactly match the original hashed TRAIN dataset |
| Spot raw coverage | 132,786 / 132,938 | 152 missing archive slots |
| Nonstandard Spot close timestamps | 8 rows excluded | No timestamp repair or price imputation |
| Usable Spot/perpetual pairs | **132,778 / 132,938 (99.8796%)** | 160 slots unavailable after exclusions |
| Mark candles after daily recovery | 132,937 / 132,938 | One unresolved bar |
| All three price series usable | **132,777 / 132,938 (99.8789%)** | Full clock retained with validity masks |
| Funding events | **4,155** | API/archive exact times match; API/archive/TRAIN rates match exactly |
| Funding intervals / processing delay | All 8 hours; maximum 47 ms delay | These are observed historical records, not a permanent interval assumption |
| Current API exact settlement marks | **35 / 4,155** | Exact marks also match TRAIN |
| Other historical TRAIN marks | **4,120** | Proxy/unverified at event level; not promoted to exact settlement marks |
| Funding events with associated mark bar | **4,155 / 4,155** | All saved exact/proxy marks lie inside the associated 15m high/low; this does not certify exact proxies |
| Network response bytes | 4,593,636 bytes, about 4.38 MiB | Including checksums/API; excludes transport overhead and reused local files |

Sources: [initial acquisition result](work/result.json), [source identities](work/sources.json), [row audit](row_audit/result.json), [final result](final_data/result.json), [daily source identities](final_data/daily_sources.json), [verification](verification.json).

## Defects and limits that must survive into the next protocol

1. **Spot gaps and malformed timestamps are real in the inspected official archives.** Fifteen missing-time spans total 152 bars; eight additional bars have nonstandard close times. One close timestamp even precedes its candle open. All eight are conservatively excluded; this is not proof that every corresponding price is wrong. The cause of the gaps was not established, so do not label them maintenance without evidence. Full timestamps are in [row audit](row_audit/result.json) and [anomalies](row_audit/anomalies.json).
2. **Monthly mark archives omitted 768 bars recoverable from official daily archives.** The remaining missing mark bar has open time **2023-11-10 03:45 UTC**, decision/close boundary **04:00 UTC**. It is absent from both inspected monthly and daily sources; the other 95 bars that day agree exactly. This is an unresolved source gap, not proof that Binance had no underlying price. No wider fetch is needed before choosing a screening policy for that uncertainty.
3. **Funding rates are much better established than historical settlement marks.** All 4,155 event timestamps/rates reconcile. Only 35 current API marks are provided and usable. The original [funding builder](../../experiments/build_funding_dataset.py) fills absent marks with archived 1m mark opens; this task preserves TRAIN's remaining 4,120 marks and labels their exact per-event provenance unverified. We did not open old mixed-calendar API pages or independently recertify all historical 1m inputs. Being inside a 15m range is a consistency check, not proof of the settlement price.
4. **Mark timing has a distinct alignment rule.** A settlement at boundary `t + a few milliseconds` belongs to the mark bar opening at `t`, whose saved decision index is `t+15m`. Using the candle ending at `t` would select the preceding bar. All 4,155 events have that associated following bar after daily recovery. Its high/low are ex-post cash-flow/risk sensitivity inputs, never available entry features at `t`.
5. **Candle values are not fills.** There is no verified paired bid/ask/queue execution, historical account-specific margin schedule, fee discount or maker-fill entitlement here. OHLC can support disclosed exploratory cost and risk scenarios. It cannot certify simultaneous fills, liquidation survival, intrabar ordering or live feasibility.

The initial strict parser excluded entire Spot months after encountering a malformed row. That overstated missing coverage: its 109,664 paired rows are **superseded** by the row-level result, not a market finding. The original scan is preserved unchanged. A separate audit retained unaffected rows, excluded exactly the eight anomalous rows, and retained all missing clock slots as NaNs. No gap compression or forward fill occurred.

## Data products and causal interpretation

- [Final paired candles](final_data/paired_15m.parquet): full 132,938-slot grid, Spot/perpetual/mark OHLC and volume, explicit validity flags, and a separate next-row Spot/perpetual availability flag. Mark volume is an archive placeholder, not traded volume.
- [Final funding records](final_data/funding_paired.parquet): exact API times/rates, floored matching slots, original TRAIN marks, current API marks/status and associated mark-bar bounds. These are settlement outcomes, not predicted funding features.
- [Access scope](scope.json), [same-task daily-source amendment](scope_amendment.json) and [registry](../data_use_registry.json): exact instrument/date/path scope and the nine added daily mark files. Monthly edge rows were admitted only for transport/checksum/time filtering; no out-of-TRAIN price outcome was analyzed or included in derived outputs.

At decision boundary `t`, completed bar data are known; the next row's open corresponds to time `t`, not to time `t+15m`. Any later screen must define realistic execution delay rather than silently assuming a decision and guaranteed fill at the identical instant. Near-boundary funding capture must not depend on millisecond precision the candle data cannot establish.

All dates are already consumed development. New Spot pairing does not turn this calendar into independent confirmation. Missing-data exclusion based on future window completeness is an ex-post sample restriction: it must be reported with lost support and does not establish a deployable causal exit rule. In particular, never drop missing bars while a hedge is open and then report uninterrupted margin survival.

## Documentary basis

Official [Binance public-data documentation](https://github.com/binance/binance-public-data) describes Spot/Futures candle archives and companion checksums. Existing Spot files matched fresh official checksums; reused Futures/funding files matched saved official checksum companions, not a fresh upstream revision check. The nine daily sources and 47 monthly mark sources were downloaded with checksums. Archive agreement is data provenance, not evidence of executable historical fills.

The [Binance funding-history API](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data) supplies timestamp/rate/mark fields with bounded time queries. Five new pages were requested strictly inside the approved TRAIN interval; old mixed-range pages were not read. Missing API marks stayed explicitly missing. The actual source receipts and hashes are saved, so this assessment does not depend solely on documentation.

## Next decision: one task

**Task:** Fixed carry cash-flow screen, including its prospective specification and research-only implementation.

**Objective:** Determine whether this distinct Spot-long/perpetual-short mechanism has any development-sample net economic support after four-fill costs, signed funding, basis changes and total-capital accounting. Separate calculable cash flow from unresolved margin/execution risk.

**Priority:** High. **Thinking Level:** High. **Training Required:** No. **Code Changes:** Yes, isolated research only.

**Reason:** Data coverage is now measured. Another PPO fit or broad data collection cannot answer whether this mechanism pays its costs. The meaningful next evidence is the economic screen itself, with its rules fixed before computing returns.

**Expected evidence:** A predeclared, bounded calendar/holding rule and missing-data policy; complete gross/basis/funding/fee/friction reconciliation; fee/proxy/capital sensitivities; support lost to gaps; and a strict proceed/reject conclusion. No policy search, best-period selection, borrowed Spot, live execution or profitability promise. Spot fees remain scenario inputs until supplied (previous scenarios 5/10/15 bps per fill; user-reported Futures taker 5 bps). The exact holding schedule and capital assumptions must be stated prospectively, not chosen from favorable outcomes.

**Approval:** New strategy replay was expressly outside the approved data task. Obtain user approval for this single economic-screen task before implementing/running it. Do not create another administration-only version or repeat the completed readiness scan. If future protocol integrity requires numerical tightening, perform it within that approved screen task rather than a chain of new preparatory studies.

## Verification and continuity

Six generated parser checks passed before acquisition. Final primary verification checks all 197 archive identities, 5 API page identities/ranges, completion hashes, paired arrays and missingness, original TRAIN parity, funding counts/time/rate reconciliation, and preserved predecessors. No independent reviewer claim. No model fitting, return computation, strategy replay or protected payload access. Original models, production source and earlier reports remain untouched. Root status and README point to this completed stage; predecessor bytes are preserved under baseline/ and the scope amendment records its prior bytes.

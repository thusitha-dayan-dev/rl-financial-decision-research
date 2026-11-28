# Single next decision — historical premium/index feasibility, zero fits

## Selection rationale

**Selected next action: a finite source/timing audit for historical BTCUSDT USDT-M premium-index inputs on existing TRAIN dates.** No model implementation or fit is selected yet. The final disposition may be infeasible; do not substitute a different feature search automatically.

Hypothesis worth designing, not demonstrated: a causally known premium-index level/change may distinguish relative Futures pressure not represented by candle volume and last-settled funding. This could add information; the present evidence does not show its sign, stability or profitability. Premium index, mark/index basis and traded-price/index basis are different quantities and must not be silently substituted for one another. A basis signal is not a spot–futures arbitrage portfolio; directional futures still carries price risk.

Why prioritize feasibility: v4.64 explicitly deferred a separate premium/basis availability check. The current source/report search found basis in microstructure recording and quote-delay descriptive statistics, not a matched historical premium-feature market fit. Local file-name inventory found mark-price archives but no premium/index-price/open-interest named files under data. That is an inventory result, not proof no such information exists in any generic file. Last-settled funding already has a completed test. This next action resolves **whether a distinct input can be constructed with adequate historical support and defensible timing**, not whether it predicts returns.

Alternatives considered:

| Alternative | Why not selected now |
|---|---|
| More PPO steps/layers, leaf counts, entropy, shrinkage | Exact recent comparisons and calibration work failed; no new causal observation justifies another tuning round. |
| Classification/event-gating or another quantile | Logically distinct, but no evidence here picks a specific label/decision contract. q10 already failed its exact rule. Merely replacing loss functions would start another search. |
| Passive orders / netting / slower exits | Netting and continuation have already been tested; passive-fill/adverse-selection evidence is inadequate. Lower maker fees cannot be assumed for all fills. |
| New L2 collection / open interest | L2 support and quality unresolved; user stopped collection. Historical OI coverage would need separate provenance; do not bundle several new families into this question. |
| Stop this branch entirely | A reasonable fallback. If historical premium feasibility fails, stop without replacing it with a new arbitrary fit or automatic live collection. |

## Documentary check completed in v4.100

Official Binance documentation describes `/fapi/v1/premiumIndexKlines`, with OHLC, open/close times, explicit start/end parameters and up to 1500 rows/request. OI statistics documents a latest-one-month limit; the separate basis endpoint documents 30 days. Those endpoints alone do not establish multi-year OI/basis support. [Official USD-M market-data reference](https://developers.binance.com/en/docs/catalog/core-trading-derivatives-trading-usd-s-m-futures/api/rest-api/market-data).

The official public-data repository documents Futures index/mark/premium archive download tooling with dates and checksums. Its README calls the premium family `premiumPriceKlines`; REST calls it `premiumIndexKlines`. Exact archive keys/semantics must be verified, not guessed from either name. Generic download documentation is not proof that every BTCUSDT month exists or was available in real time. [Official archive tooling](https://github.com/binance/binance-public-data/blob/master/python/README.md). Documentation inspected 2026-10-13; no archive/API market payload requested here.

## Bounded next-stage audit and stopping rules

1. **Freeze scope before market payload access:** BTCUSDT USDT-M; existing v4.11 TRAIN calendar only (2020-01-27 00:00 through 2023-11-11 18:15 UTC, endpoint convention checked against its manifest). No VAL/TEST/September, embargo or unspecified warmup expansion. Read the data-use registry and use a separately recorded allowed-feature-source manifest. This is development, never fresh confirmation.
2. **First pass metadata only:** exact archive keys and checksum availability, calendar coverage, schema documentation and provider provenance. A maximum of 60 requests including retries/redirects and 15 minutes wall time; at most 1 MiB per response and 10 MiB total. Allow only official documentation/archive listings, HEAD for archive objects and checksum text (16 KiB maximum). Deny candle/market-data API requests and archive-body GETs; validate redirects before following them. Record inaccessible/missing results honestly. No downloads on the assumption that the entire catalog is eligible. This is the immediate next implementation scope, not an existing runnable audit or already completed work.
3. **Only if metadata supports the fixed dates**, prepare and review a zero-fit feature-quality protocol before downloading any rows. Freeze payload limits, calendar masks, checksum verification, exact premium definition, causal alignment and missing-data rules. No outcome correlation, predictive scoring, feature ranking or model fitting in this quality phase. Monthly files extending past the TRAIN endpoint require an explicit constrained reader and audit of parsed-versus-used rows; metadata success alone does not authorize opening them.
4. **Timing condition:** bars become eligible only after their completed close plus a conservative full 15-minute observation delay in the proposed research contract. This is a modeling assumption, not authenticated publication latency. Never backfill gaps from future bars or use future funding settlements as inputs. Prefix-invariance and boundary fixtures must pass; exact timestamp units and negative premium values must be handled correctly.
5. **Readiness before a market-fit proposal:** verified coverage for the unchanged matched fit/calibration/outer calendars; fixed feature definitions and observed missingness; no post-result interval selection; a reviewed model/target/execution contract, paired feature ablation and control, fixed fit/time budget, both cost scenarios and forecast/economic/support gates. Do not choose these thresholds after seeing predictive results. A missing coverage/timing condition closes the feasibility route, not a reason to relax it.

This is a sequential decision boundary, not permission to execute all future stages regardless of results. Metadata preparation can continue under existing authorization; subsequent readiness checks still apply. No renewed human permission is required merely to carry out already authorized research within these boundaries.

## What would change the decision

Verified historical support and causal construction would justify designing **one** controlled incremental-information comparison. Source failure would justify stopping this route. A later fit that only predicts a constant, cuts trade count, improves funding but not net outcomes, or wins in one unsupported period would not establish a tradable edge. Positive development evidence would still require independently eligible confirmation and separate execution/risk readiness. No guaranteed profitability or promised probability of success follows.

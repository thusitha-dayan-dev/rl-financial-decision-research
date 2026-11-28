# LLM/news source feasibility â€” completed initial assessment

1 November 2026. **Decision: proceed with a bounded text-extraction feasibility pilot; do not promote historical vendor scores to verified trading signals.** This opens a distinct input question, while baseline PPO tuning stays paused. The user approved trying the LLM route. This stage checked actual source availability and timing, not returns or model accuracy.

## What is new and why it matters

Prior [random-reference](../post_gamma_priorities/final_readout/report.md), [gamma](../reward_alignment_execution/final_readout/report.md) and [closure](../post_gamma_priorities/closure.md) evidence did not test timestamped news content. A language model can extract announced events and their status from text absent from the current numerical observation set. Whether those events add information beyond price history **after receipt and costs** remains unknown. This is a testable input hypothesis, not a claim that replacing PPO with an LLM fixes the strategy.

The narrow candidate is **BTC-specific regulatory decision events, distinguishing a completed official decision from a proposal, rumor or retrospective price commentary**. Economic motivation: access restrictions or approvals can alter participation constraints. This motivates extraction of event facts; it does not establish a universal BUY/SELL direction, profitable delay, or fixed holding period. Those must be selected before any outcome test, supported by actual event definitions and availability. No event-return analysis is authorized by this source check.

## Source comparison

| Source | What is established | Limitation / choice |
|---|---|---|
| [Katelabs public archive](https://huggingface.co/datasets/katelabs/crypto-news-scored) | Public headline-only file downloaded at immutable repository revision `e0e0eeaaf39fff2d9d6f8f0c2097e47da4cfb626`; raw bytes and hashes retained. | Selected for offline extraction engineering only. No model identity or separate score-completion field in the file; point-in-time scoring remains a provider claim. Research/noncommercial licence; commercial permission would be separate. |
| [CryptoVision v2](https://data.mendeley.com/datasets/wvjjxr8bxx/2) | Published description lists dated historical text and FinBERT-derived labels. | Description does not establish receipt/scoring timestamps or historical revision snapshots. Not downloaded; publication date alone cannot certify an executable backtest. |
| [GDELT Global Frontpage Graph](https://blog.gdeltproject.org/announcing-gdelt-global-frontpage-graph-gfg/amp/) | Original documentation describes hourly snapshots with saved link text, truncated to 100 characters, and files normally available after the snapshot hour. | Historical text evidence is stronger than fetching today's revised article; snapshot time is not file availability time. Broad large archives and truncated text are inefficient for this first narrow pilot. Current BTC coverage not measured. |

## Measured archive quality

See [machine-readable audit](source_audit.json), [audit script](source_audit.py), [admitted scope](scope.json) and [timestamp anomaly](timestamp_anomalies.json). These are locally computed findings, not copied marketing statistics.

| Metric | All headlines | BTC-tagged |
|---|---:|---:|
| Rows | 25,407 | 10,964 |
| Distinct source labels | 50 | 47 |
| Publication days, Februaryâ€“April 2026 | 89 | 89 |
| Duplicate IDs / URLs / exact text | 0 / 0 / 0 | 0 / 0 / 0 |
| Empty text / missing ingestion time | 0 / 0 | 0 / 0 |
| Median ingestion delay, minutes | 11.80 | 11.88 |
| 90th-percentile delay, minutes | 15.27 | 15.60 |
| Negative ingestion delay rows | 1 | 1 |

The anomalous row has ingestion 36.22 minutes before stated publication. Preserve it as an anomaly; do not silently repair, backdate or use it in a timing-sensitive pilot. Exact text uniqueness does not establish unique economic events: syndicated/reworded stories need event-level deduplication.

Documentation discrepancies: the public card describes ingestion as score-write time, whereas the [provider documentation](https://katelabs.io/docs) separately names ingestion and scoring times. The latter field is absent here. The card's source count and statement about removal of negative-delay rows also do not match our saved-file counts. These are specific provenance questions, not proof of fabrication. Raw data availability has been established; contemporaneous scoring, original unedited text and model vintage have not.

## What the papers support

- [Lopez-Lira and Tang](https://arxiv.org/abs/2304.07619) report stock-headline evidence. It motivates investigating language information; it does not validate BTC futures costs or our event rule. Reported initial-reaction accuracy must not be presented as an executable BTC strategy.
- [Alizadeh et al.](https://arxiv.org/abs/2411.05577) report mixed temporal associations between LLM-extracted crypto-post signals and prices. Their Granger tests are not causal identification or an after-cost replication here. We do not adopt their lag as our trading horizon.
- [Glasserman and Lin](https://arxiv.org/abs/2309.17322) directly examine look-ahead and distraction in retrospective LLM headline scoring. Current models scoring old events can know subsequent history; a prompt to ignore future knowledge does not certify its removal.

This is a primary documentary/source-quality review, not an independent replication. No independent result review is claimed or newly mandated for this small input audit.

## The useful next task and its limits

**Next: a fixed 100-headline offline extraction pilot, not a trading fit.** Select headlines mechanically by chronological order within the admitted BTC material, excluding the recorded invalid-timestamp row. Keep vendor `score` and `news_type` hidden from the extractor. Include ordinary BTC news as negative examples rather than searching for only favorable-looking events. Save the selection before any LLM output.

Selection is saved in [pilot_selection.json](pilot_selection.json), with 100 news-only records and an input hash. No LLM output exists yet. This short chronological slice tests extraction plumbing, not broad event coverage.

Use a fixed JSON schema: BTC relevance; event family; `announced/enacted/proposed/rumor/unclear`; decision restriction/permission/unclear; exact supporting text spans; explicit UNKNOWN. No requested price prediction. The pilot asks whether an extractor produces grounded, reproducible event facts and whether enough relevant events exist to justify a later study. Report unsupported fields, omissions, duplicate events, latency and cost. No arbitrary market promotion threshold follows from 100 examples.

The next implementation needs an available, fixed model backend. No local Ollama/LLM worker was identified in the inspected process inventory; no model weights were downloaded and no paid endpoint used. Model selection and acquisition are pending, not implied by calling this source ready. A small local extractor or separately authorized API could perform this task; choosing by retrospective PnL is forbidden.

For any subsequent economic test, compare market-only, simple text baseline and market-plus-event information chronologically, with full costs and overlap-aware uncertainty. Freeze event/direction/exit and model/prompt beforehand. Two distinct validity routes exist:

1. Historical pilot: engineering/exploratory only until contemporaneous scoring/model provenance and text versions are established. Do not claim contamination-free out-of-sample profit using today's model on these headlines.
2. Prospective frozen extraction: save received text and completed outputs before subsequent outcomes exist. Earliest action is after both receipt and scoring completion, plus decision/execution latency; publication time is not the action time. This avoids future-outcome access for those decisions, but still does not establish edge. No background collector is started by this report.

## Completed ledger

- Completed: current-project continuity review; three-source comparison; bounded pinned README/news download; schema/timing/duplicate audit; anomaly recording; paper-to-project limitations; next-task selection.
- Not done: LLM inference, event labelling/quality pilot, forecasts, news-to-price joining, market replay, new fits or profitability assessment.
- Protected TEST and reserved September outcomes untouched. The Hugging Face page incidentally displayed February headline preview/score rows; this is admitted development material, never a pristine holdout. No price file downloaded. No vendor contacted or paid service used.
- Original MIXED and negative gates unchanged. No old collector or automated follow-up restarted. Previous root bytes and data-use registry preserved in [baseline mapping](baseline/mapping.json).

This finding keeps a concrete new research route open. It does not require discarding the project, and it does not promise that LLMs will make it profitable.

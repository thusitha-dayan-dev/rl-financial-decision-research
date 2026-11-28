# Historical OI feasibility — completed, registered coverage gate rejected

29 October 2026. **Decision: REJECT_COVERAGE for the registered full-source OI comparison route. No model trained and no OI feature integrated into production.** The user's standing authorization remains recorded; stopping here follows the scientific result, not a missing human approval.

## What was genuinely new

The recent REST API limit did not describe all available history. Four complete official archive listings found BTCUSDT USD-M metrics starting 2020-09-01. We downloaded or reused and checksum-verified all **1,166 days through 2023-11-10**, strictly inside the consumed TRAIN period. Eleven predetermined sample days preceded the full audit. The original TRAIN begins earlier, so these are not full original-calendar inputs. No live collection is needed to obtain this particular history.

Existing volume, OFI/CVD, trade activity, settled funding, premium and PPO/CLOSE conclusions remain separate. The new OI source was previously deferred; this task did not rerun their learners. See [source assessment](source_assessment.md), [scope](full_scope.json), [fixed rules](quality_protocol.md).

## Measured quality

| Quantity | Result |
|---|---:|
| Daily ZIP/checksum pairs verified | 1,166 |
| CSV rows | 410,559 |
| Numerically identical OI duplicate rows collapsed | 75,255 |
| Missing five-minute slots | 504 |
| Nonpositive/nonfinite OI slots excluded | 144 |
| Days with at least one missing/invalid slot | 74 |
| Potential 15-minute decisions after initial warmup | 111,919 |
| Decisions eligible for the specified two features | 110,132 |
| Overall eligible fraction | 98.4033% |
| Lowest calendar-quarter fraction, 2021Q4 | 93.8859% |

The fixed gate required at least 97% overall **and 95% in every calendar quarter**. Overall passes; 2021Q4 fails. The gate is an engineering criterion chosen for this study, not an exchange rule, statistical significance test or proof that all remaining observations are unusable. We do not lower it after seeing the result.

Feature eligibility requires exact source points at t-15, t-75 and t-255 minutes **and all 49 intervening five-minute samples**. This conservative continuity rule expands isolated missing slots into multiple unavailable decisions. Thus 1,787 unavailable decisions are not 1,787 missing raw records. No gap was filled, no quarter removed, and no price outcome used to choose the mask. The zero/invalid/source gaps did not come from the local duplicate-removal procedure.

All source objects had valid checksums; there were no conflicting OI duplicates or wrong-symbol/timestamp/schema exceptions under the parser. Checksums establish agreement with current publisher objects, not accurate first-publication times or perfect underlying measurements. The fifteen-minute availability delay remains a research assumption. This audit cannot certify archival point-in-time correctness.

## Work and verification

Eight generated tests passed: numeric duplicates/conflicts, schema, dates/grid/symbol, invalid slots, literal feature values, future-prefix invariance and missing-data masking. Initial test assertion handling of mixed boolean/NaN frames was corrected before the full run; its log is retained. No gate/source treatment was changed during the run.

Full audit elapsed approximately **326.44 seconds**. It issued 2,310 new requests for the remaining 1,155 days, with no retries; the earlier 22 sample requests and four listing requests are separate retained stages. Full-stage body bytes: 13,787,485. No five-hour cooling interval was reached. Work is finished, not a waiting collector.

Saved-result verification uses a separate pandas/NumPy implementation of raw parsing and explicit source-window indices. It verifies all archive/checksum/receipt identities, every saved eligibility/feature row, source counts, quarter totals and the unchanged decision. See [verification receipt](saved_verification.json) and [gap inventory](gap_inventory.json). This is a separate implementation run by the primary agent, **not an independent human/subagent review**. Completion is claimed only alongside a passed receipt.

Original models, research results and production sources are unchanged in this task. [Baseline mapping](baseline_mapping.json) preserves prior root/registry bytes. Protected TEST, VAL payload and reserved September outcomes were not used. No training, price/outcome scoring, live collector, paid source purchase or live orders.

## Research consequence and next decision

**Do not run the conditional comparison from [the outline](conditional_next_design.md), or add these features to PPO, under this failed route.** No profitable or unprofitable OI strategy has been tested. OI was absent from earlier PPO training, so these archive defects cannot explain those old negative results.

Preserve the downloaded history: 110,132 mechanically eligible feature rows still exist. Their existence is not an alpha finding, and this failed quality gate is not an economic impossibility result. Any future use would need an explicitly distinct, justified treatment of outages and timing, with matched controls and new criteria fixed before outcome inspection; it must retain this original rejection rather than relabel it as a pass. A quality failure alone is not evidence selecting such a new strategy or a larger PPO run.

No further fit is currently justified by this task. No approval question is pending. Standing autonomy permits evidence-supported subsequent work; it does not require an endless sequence of weaker gates, new data families or compute runs when the selected route fails.

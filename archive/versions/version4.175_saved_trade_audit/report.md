# v175 saved-trade exit, cost and eligibility audit

Status: saved-only analysis and independent final review complete, with no actionable findings. [Independent review](final_review/review.json) checked all72streams/18184trades/1421400decision rows, six pure tests and the source/narrative scope. The originally reviewed report bytes remain in [publication baseline mapping](publication/baseline_mapping.json). User approved this audit after v174 completion. No training, model loading, policy inference, environment replay, raw market payload or production edit was performed.

## Decision

**PROCEED with one isolated false-gap stop-surcharge correctness repair and generated regression checks as the next task; do not start it without approval.** This is a correctness recommendation, not a claim that it will make the policy profitable. **REJECT immediate TP/SL, cooldown or trailing-freeze parameter changes on these records alone.** The audit exposes where current outcomes occur, but does not identify the counterfactual benefit or a defensible replacement value.

The known extra gap-label surcharge is still present in source, and saved `gap_sl` outcomes are concentrated at the first candle where a trailing stop can be active. However, the exact false-gap condition is not recorded. Even an optimistic direct-component envelope applied to every recorded gap stop is only 0.31â€“4.78% of each stream's loss. The remaining negative result is economically much larger than that known local surcharge. This is new policy-specific scope beyond the old v4.7 estimate; it does not rule out changed learning/account trajectories after a repair.

## Evidence and scope

- All **72 unique streams / 18,184 trades** from the completed matched frontend comparison were included. Repeats/HOLD were not counted as extra policy observations. Routes cover both families, three seeds, three blocks, two cost settings and deterministic/sampled actions. Every consumed summary/trade/trace hash matches its completion receipt and the independently reviewed v174 hash inventory. Source: [input manifest](input_manifest.json), [completion](completion.json), [prior result review](../version4.174_evaluation_only_recovery/final_review/review.json).
- Six hand-computed saved-row tests passed after the analyzer was initially absent; they cover signed funding, no double slippage charge, age48/49, cooldown endpoints, tail censoring, one-bar trades, invalid chronology, and requests versus entries. All72 saved ledgers then matched reconstructed occupancy/cooldown/capital eligibility exactly. This is saved-array arithmetic, not another market replay. [Analyzer](analyze.py), [tests](test_analyze.py).
- Each stream resets with 10,000 USDT. The pools below sum correlated seed/block trajectories for description; they are neither a compounded portfolio nor independent market trials. Full per-stream fields and all cost/mode strata are in [result.json](result.json) and [stream table](stream_table.md).

## 1. Most recorded losses arise before trailing can affect an exit

Protective SL/TP is active from the first next candle. At age48, the environment checks exits before computing a new trailing stop; a newly computed level can first affect candle49. Thus an exit through age48 cannot be caused by that trade's newly trailed stop. Conversely, age49+ only shows that trailing could have updated; it does not prove the stop actually moved or caused the exit. [Source mapping](source_mapping.md), [prior generated timing audit](../version4.81_production_timing/README.md).

Across all fixed streams, **14,241 / 18,184 trades (78.32%) exit through age48**. In the deterministic base-cost pools:

| Family | Trades | Net sum | Ordinary SL count / net sum | TP count / net sum | Gap SL count / net sum | Median age |
|---|---:|---:|---:|---:|---:|---:|
| Custom | 2,082 | -10,425.23 | 1,452 / -28,128.78 | 518 / +18,285.74 | 111 / -574.17 | 21 bars |
| Simple | 2,273 | -9,752.56 | 1,552 / -30,806.57 | 603 / +21,618.85 | 114 / -552.58 | 20 bars |

The remaining data-end trades account for the small difference between the displayed exit categories and total. These identities show ordinary stop losses outweigh TP gains on these trajectories. They do not establish that widening stops, shrinking targets or holding longer improves returns: survivors reaching later ages are a selected group. No alternative barrier was applied and no predictive correctness labels were inferred.

**Implication:** a trailing-freeze explanation alone has limited coverage of the observed loss paths. Initial barriers, entry quality and execution friction remain intertwined; this audit does not isolate their causal contributions.

## 2. Cooldown restricts opportunities, but there is no timing/counting bug here

The saved reason is pre-action and uses precedence **occupied â†’ cooldown â†’ capital**, then eligible. Occupancy can hide another restriction, so these are mutually exclusive reported states rather than additive independent causes. Closed-ledger entry/exit steps independently reproduced all72 recorded reason sequences. Exit at step e blocks decisions e through e+47; e+48 is eligible if other conditions permit. A one-bar trade need not appear in an occupied pre-action row.

| Family, cost, mode | Eligible | Occupied | Cooldown | Capital |
|---|---:|---:|---:|---:|
| Custom, base, deterministic | 11.75% | 32.13% | 56.12% | 0% |
| Simple, base, deterministic | 4.26% | 34.52% | 61.22% | 0% |
| Custom, base, sampled | 1.90% | 35.28% | 62.82% | 0% |
| Simple, base, sampled | 1.94% | 35.12% | 62.94% | 0% |

Across individual streams, cooldown occupies **44.88â€“75.53%** of pre-action rows. Capital-blocked rows are zero. Under the guarded one-position, 8% allocation contract, a valid positive flat account has balance=equity and required cash only 0.08172 times equity; ordinary capital blocking is therefore not expected. Source deduction and observed zero count are distinct evidence.

More eligible decisions could mean more losing trades and fees. Blocked LONG/SHORT requests are not known missed profitable trades, and policy probabilities on blocked states are not tested executable entry decisions. These observations do not justify choosing a shorter cooldown or calling the existing 48 bars the primary cause. v115's trajectory-dependent eligibility finding and the failed v142 entry-actor transport comparison remain relevant; they are not repeated or reversed here.

## 3. False-gap defect: concrete correctness concern, small direct local envelope

Current source labels an opening equality with the stop as `gap_sl`; `_close_position` applies an extra1.5 slippage multiplier for that label. The known zero-open-gap equality example remains a defect. It is separate from a real adverse opening discontinuity and from other modeled spread/slippage. [Source audit](source_mapping.md), [v156 ENV-01](../version4.156_project_audit/environment_review.md).

There are **925 gap_sl trades**, of which **852 (92.11%) exit at age49**. This concentration is consistent with the source mechanism and supports a focused correctness regression. It is not an identified false-gap count: prior close, current open and active stop are all absent from the saved schema. The exact affected subset could not be recovered.

For each gap_sl trade the saved exit slippage already contains the1.5 label multiplier. Removing only that multiplier changes the direct slippage component by `saved_exit_slippage_per_unit * quantity / 3`. Multiplying by1.0005 conservatively allows the adverse direction of the exit-fee effect. Summing over **all** gap_sl trades, including genuine gaps, yields **6.56â€“46.68 USDT per stream**. This is an algebraic direct-component envelope at fixed quantity/paths, not a replayed balance curve. It excludes future sizing, entries, rewards and learning changes; floating-point replay outcomes were not computed.

That envelope is **0.31â€“4.78% of the original net loss**. Adding it descriptively to each saved final net still leaves every stream negative, ranging from approximately -3,220.05 to -376.29 USDT. This does not refund a real cost, relax a failed gate, or prove a corrected retrained policy would behave the same. The old v4.7 17-event/$17.78 estimate is not reused.

## 4. Economics and unresolved information

The v174 finding remains: all72 streams are net-negative, and executed-price gross is negative in71/72. Executed gross already includes modeled crossing friction. Fees and signed funding reconcile to net; subtracting reported slippage again would double-count it. The result is not explained by commissions alone, but it does not isolate a frictionless market-prediction edge.

Unavailable: exact false-gap count; actual trailing-stop movement/binding; active SL/TP path; within-trade maximum favorable/adverse excursion; calendar execution latency; alternative-exit/cooldown returns; missed profitable entries. No raw market data was fetched or replayed to fill these gaps. No source change was made.

## Why the next task is narrow

| Candidate | Decision | Evidence/limit |
|---|---|---|
| Isolated false-gap surcharge repair + generated regression | PROCEED, approval required | Known source defect remains; current saved paths exercise gap_sl, often at age49. Validate equality/no-discontinuity versus genuine-gap behavior, preserve genuine-stop rules. This is correctness work with modest direct economic scope. |
| Shorter cooldown PPO run | REJECT for now | High blocked fraction is verified, but no profitable opportunity counterfactual or defensible replacement duration. More opportunities may amplify losses. |
| TP/SL or trailing-freeze sweep | REJECT for now | Initial-stop losses dominate and late-age survivors differ, but saved associations do not choose barrier direction/value. v17 already found two frozen-signal full-cost exit alternatives negative; that is not proof about retrained PPO. |
| More layers/steps, entropy/critic/risk repetition | POSTPONE | v174 closes the exact frontend contrast; no changed optimization hypothesis follows from this audit. |

The proposed repair should live in an isolated research implementation with generated, hand-computed long/short cases. Existing pinned environment/model/result bytes remain intact. No market training or claim of recovered profitability belongs to that next task. The larger economic question remains after the known correctness issue is removed.

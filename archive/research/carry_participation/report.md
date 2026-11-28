# Causal carry participation — completed

29 October 2026, Asia/Colombo. **Registered result: INSUFFICIENT_PARTICIPATION_SUPPORT.** The fixed rule improved hypothetical economic surplus by avoiding low-carry periods, but selected too few months, especially later, to meet its prespecified support requirements. It is not a validated profitable model. Do not lower thresholds or change the lookback to manufacture more trades.

[Protocol](protocol.md) | [Frozen numeric rules](protocol.json) | [Decisions](work/decisions.json) | [Results](work/result.json) | [Verification](verification.json).

## What is new

The previous [unconditional carry screen](../carry_cashflow_screen/report.md) found funding income concentrated early, with its primary last chronological group losing cash after costs. This task tests whether a fixed pre-entry funding estimator could distinguish opportunities, without retraining PPO or replaying market prices. It is a new hypothesis motivated by that result, on the same consumed development calendar; it is not independent confirmation. The earlier unconditional NO_CONSISTENT_ECONOMIC_SUPPORT remains unchanged.

At each monthly 00:45 UTC decision, use only completed Spot/Futures/mark closes and the preceding seven days' 21 realized funding payments, each delayed by 15 minutes for availability. Forecast the next calendar month's funding with that mean rate and current mark notional. Enter at 01:00 only when predicted funding exceeds forecast four-fill costs and a 5% annual hurdle on the full primary capital. No future settlement marks, future rates, entry fill, exit prices or saved PnL enter selection. No basis gain is forecast.

The first planned decision, February 2020, has only 16 admitted historical events, so it is unavailable, not a successful WAIT. The two strategies are compared on the same remaining **44 months**. The original 45-window benchmark is retained separately. Every fee sensitivity uses the same primary decision mask; no favorable scenario re-selection.

## Main result

All amounts are simulated USDT sums at the old $1,000 Spot-reference exposure, equal-BTC short, full primary capital about $2,102 per window, Spot fee 10 bps/fill, Futures fee 5 bps/fill and friction 5 bps/fill. Lower funding-price sensitivity shown. These are reset-window sums, not actual account profits or compounded wealth.

| Original chronological group | Information-eligible months | Enter / WAIT | Gated cash surplus | Gated excess over assumed capital hurdle | Matched unconditional excess |
|---|---:|---:|---:|---:|---:|
| First group, through Apr 2021 | 14 | 7 / 7 | +273.71 | +212.37 | +189.16 |
| Second group, May 2021–Jul 2022 | 15 | 2 / 13 | +24.60 | +7.32 | -73.47 |
| Third group, Aug 2022–Oct 2023 | 15 | **0 / 15** | **0.00** | **0.00** | -140.25 |
| Total | 44 | **9 / 35** | **+298.32** | **+219.69** | **-24.56** |

The declared gate requires at least 12 selections overall and at least three in every original group. Actual selections are 9 total, distributed 7/2/0. Information eligibility passes (44 total, 14/15/15); active participation support fails. The third group also supplies no positive active excess, so an unsupported claim of consistently profitable later trading would be wrong even if the support gate were ignored. Positive improvement from WAIT is not positive trading profit.

Among the nine selections, seven beat the assumed capital hurdle and two did not. The rule skipped four months that would have beaten it and 31 that would not. All 15 third-group months were below that hurdle under the primary saved outcomes; the rule skipped them using pre-entry inputs. This is a useful descriptive avoidance result, not proof of a generally accurate regime predictor. Mean absolute funding-income forecast error across 44 months is about $9.21, and the mean error is -$3.46 (forecast minus realized central funding). Error includes future mark-notional movement, not only rate prediction.

The mechanically derived break-even rate ranged about 1.496–1.555 bps per eight-hour payment. This threshold follows assumed costs, capital and calendar length; it was not chosen to maximize this result. Selected entries were March/August/December 2020, January–April 2021, September 2021 and November 2021. There were no later selections. Their concentration is precisely why support cannot be called sufficient.

## Cash profit and the capital benchmark must not be confused

The gated rule earned **less raw simulated cash** than matched unconditional carry: +298.32 versus +361.19. Its improvement is in excess relative to the assumed capital hurdle, +219.69 versus -24.56, because it avoids committing capital to weak months. An inactive month's zero excess presumes the hypothetical benchmark comparison; it does not mean an actual account receives 5% interest. If idle capital earns nothing, do not add hypothetical interest to the gated cash result.

On the full eligible calendar, including idle capital-days, descriptive simple annualized cash ratios are about **3.87% gated versus 4.68% unconditional**. These are neither CAGR nor forecasts. Reporting return only over selected invested months would overstate utilization. Capital can instead remain undeployed or be used elsewhere, but no real alternative investment yield has been verified here.

All six existing cost sensitivities, using the same frozen selection mask, give positive selected pooled excess (roughly $210.21–$244.33), but still the same 7/2/0 participation pattern. This does not establish that alternative fees would produce the same selection if the policy were redefined; that was not tested and no threshold was changed. The primary central/upper funding-mark sensitivities give selected pooled economic excess +221.16/+223.12, versus +219.69 lower. None creates evidence of active later trading where the rule stayed in cash.

## Timing and verification

Eight generated checks passed before the decision pass, including future-rate/price mutation, funding publication lag, required history, absence of future mark-bound policy inputs and negative-funding WAIT. For all 45 real decision times, full-file causal projection equaled prefix-only projection. Selection was saved and hashed **before** saved PnL outcomes were loaded.

Primary alternative verification reconstructed all 45 historical information sets directly from timestamps and independently recalculated 264 forecast quantities using decimal arithmetic. It verified exact reuse of all 270 prior cost-case outcomes, one mask across costs, 44-window matched comparisons, all-calendar capital denominators, protocol/input/completion hashes and unchanged protected data records. No external independent reviewer is claimed. [Receipt](verification.json).

The single decision pass took about 0.30 seconds and saved about 0.38 MiB. Zero model fits, new price replays, downloads, live orders or collector starts. Timing checks on currently available historical archives do not prove those records were identical to their originally published vintages.

## Scope of the conclusion and next decision

This rule supplies some evidence that a simple economic entry threshold can avoid weak realized carry. It supplies **insufficient evidence for repeatable profitable active trading**, especially in later periods. It neither repairs the original PPO nor proves carry or BTC trading impossible. The original execution, funding proxy, missing intermediate Spot valuation, hypothetical maintenance and capital assumptions remain intact. Selected windows have no breach of the prior primary hypothetical margin buffer; this is not an exact liquidation-survival certificate.

**Close this exact participation screen without promoting it or automatically extending the search.** Preserve it as an unconfirmed historical lead. Do not run PPO, change 7 days to another lookback, loosen the threshold, reduce collateral or fetch another calendar just to turn this gate into a pass. The requested comparison is complete, with positive avoidance evidence and its limitations recorded.

**No further experiment is selected or launched.** Before another carry-specific experiment is justified, actual account costs/capital constraints or a materially distinct, evidence-backed forecasting hypothesis should change the economic question. Spot fees are still unknown; a favorable fee assumption is not such evidence. This is a pause in expanding this particular carry rule, not a finding that the overall profitable-model objective is impossible. Current research status should reflect this decision, rather than an endless queue of minor variants.

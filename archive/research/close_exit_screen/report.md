# CLOSE information screen — completed negative result

**Decision: NOT_SUPPORTED_FOR_THIS_SCREEN.** Execution and primary-agent saved-result checks are complete. No independent reviewer verdict is claimed. [Completion](run_after_serialization_fix/completion.json), [results](run_after_serialization_fix/result.json), [saved verification](saved_verification.json).

The one small predictor did not turn the selected original PPO entries into profitable trades. It was worse than native continuation in both scored development periods. This closes the specified first-post-entry-candle, four-feature, depth2-tree hypothesis; it does not prove every discretionary exit policy or PPO trading is impossible.

## Fixed chronological result

Each trade independently starts with 10,000 account units. Net includes native entry/exit friction, fees and signed funding. Values below are **mean full-trade net per scheduled trade**, not summed portfolio return. These are repeatedly consumed development periods, not independent holdout evidence.

| Rule | Block2: 255 trades | Block3: 221 trades |
|---|---:|---:|
| Learned CLOSE/HOLD | -4.9415 | -5.3568 |
| Always close at eligible age1 | -5.0926 | -5.4438 |
| Never discretionary-close | -4.6360 | -5.1276 |
| Fixed frequency random control | -3.4753 | -5.3459 |

Learned minus never-close is -0.3055 and -0.2291 units/trade. The learned rule is slightly better than always-close, but that limited difference does not meet the positive full-net or all-comparator gates. No rule in this comparison has positive aggregate net in either scored block.

The predictor fitted 284 eligible trades from 294 block1 entries (205 long,79 short). Scored blocks contain 253 and219 eligible trades, including both directions; it chose141 and128 closes. All registered support floors pass. Two trades per scored block had no eligible decision and remain in the whole-trade results. This is not an insufficient-support classification, though the floors are engineering screens rather than statistical power estimates.

Maximum within-trade drawdown is1.0915% and0.3934% for the learned rule. Block2 also fails the fixed1% ceiling. Block3 meets that risk ceiling but still fails the net/comparator criteria. These independent trade curves do not measure sequential portfolio drawdown. Month/direction outputs, fees, funding and paired differences remain in the saved result; no favorable subgroup was selected.

## Interpretation and next decision

The prior v186 pass remains valid: the custom PPO learned a clean supplied synthetic management cue. Here the proposed observable first-candle management state did not produce a useful full-cost decision rule on this entry population. Synthetic learnability and a discoverable market advantage are different questions.

Do not train another PPO model from this screen, expand the action head, or search nearby ages/tree depths/thresholds. The current evidence does not select a profitable exit remedy. Preserve v174 and v96 negative findings. Nor does this small predictor establish absence of all possible information: alternative times, features or models were not tested and must not be silently swept next.

**Close this exact screen. No automatic follow-up experiment is selected.** Further investment should start only from a materially distinct, economically motivated strategy hypothesis with a clear adoption/stop decision, after checking the existing evidence map. Repeating direction/forecast tests or extending the same recipe without that change is not justified. This stopping decision applies to the tested approach, not to the general possibility of AI trading.

## Execution and validation

The original approved attempt processed block1 but failed before saving its outcomes because a native NumPy float32 was not JSON serializable. No predictor fit occurred. That failed output/approval/source inventory remains preserved under run/ and baseline/before_serialization_fix/. The serialization change converts NumPy scalar values to equal Python scalar values and continues to reject nonfinite numbers. A generated long/short JSON roundtrip regression passed; its first attempted temporary directory was denied by the sandbox and the repeated check used a project-local file. No economic parameters changed.

The user explicitly continued after the failure/fix. The one retry wrote to run_after_serialization_fix/, retained the5,658 failed native transitions and294 entry attempts, then used22,597 fresh native transitions and770 scheduled trade samples. Cumulative work is28,255 transitions/1,064entry attempts, below the original caps. One tree fit, zero PPO fits, zero historical model inference. The prior failure was not deleted or refunded.

The saved-only check verified completion/source/input identities, every scheduled entry and boundary, literal fill/quantity/fee/funding/net identities, equity curves/drawdown, exact saved tree traversal with float32 input semantics, fixed control choices, all support/economic gates and carried counts. It did not perform another market replay or predictor fit. Raw-feature causality and state restoration retain the source/generated-test scope; an independent reviewer is not claimed. A host process check after completion found no screen worker remaining.

Only the declared TRAIN dataset and fixed historic entry records were consumed. No protected TEST/September, live collection, live orders, production change or new framework was used. Generated implementation tests and the scoped serialization/count regression remain separate from market evidence.

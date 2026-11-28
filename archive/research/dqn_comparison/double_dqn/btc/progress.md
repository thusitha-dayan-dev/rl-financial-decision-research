# BTC Double DQN progress

10 November 2026. The user chose BTC for the next three-seed 1M study. The synthetic WAIT gate remains failed. The new question is whether the full replay and value-learning recipe improves BTC development economics against the saved PPO and cash HOLD. Use 1,000,000 steps per DQN seed as requested compared with 1,048,576 for PPO.

The fit and all three evaluation partition calendar identities matched the retained BTC controls. The original nine-PPO saved readout reproduced exactly. A generated optimizer check initially exposed a cuDNN backward/evaluation-mode conflict. Switching to the BTC reference's native CUDA LSTM backend resolved it before market training. The implementation passed recurrent reset, replay continuity, terminal bootstrap, native delay and accounting checks. This is internal readiness verification.

The single controller launched on CUDA and began seed 42. It saves each fit and evaluates all six streams for that seed before proceeding to the next. The launch receipt identifies the controller. Reuse the run status, evidence and final saved readout to determine its subsequent state. Only the final endpoint is used for classification.

[Protocol and budget](README.md) · [Live status](run/status.json) · [Log](training.log) · [Readiness](readiness.json) · [Launch](run/launch.json) · [Previous document identities](predecessors/mapping.json).

## Seed 42 verified

Final model and scaler hashes matched at exactly 1,000,000 steps and 3,875 updates. The saved traces verified for all six full streams (114 mandates). Base mean net USDT per mandate was -95.03 for DQN versus -48.96 for PPO, with 793 versus 465 trades. Stress was -162.31 versus -89.12, with 803 versus 470 trades. Only base block 1 improved over PPO. All six DQN streams lost against cash HOLD. This seed fails the preregistered relative criterion, which requires every seed. Other seeds are needed to measure repeatability and issue the final classification. [Evaluations](run/42/) · [Matched PPO](../../data/btc_hourly/ppo.json).

## Three-seed market result

All three GPU fits finished exactly 1,000,000 transitions and 3,875 updates each. All 18 deterministic evaluations completed. The original classification is NO_CONSISTENT_IMPROVEMENT. All 18 streams had negative realized net cash. Mean net USDT per separately reset mandate (base / stress) was -95.03 / -162.31 for seed 42, -29.19 / -51.39 for seed 43 and -55.80 / -83.30 for seed 44. The corresponding total trade counts were 793 / 803, 244 / 250, and 356 / 358. See the [full matched PPO and DQN result](run/result.json). [Prior documents](wait_audit/previous_documents/mapping.json).

## BTC native WAIT margin complete

All three final BTC models and 18 original streams passed action and ledger parity. Both counterfactual entries were valued on 2,547 of 2,804 executed entries. Of the 1,677 later eligible cases, the block-1 lower-third filter produced negative remaining cash in every seed/block/cost combination. High-margin trade mean was negative in 11/12. Close this Q-margin filter with mixed ranking and failed economics. Reused development, conditional branch payoffs and the difference from full-policy Q limit attribution. [Verified readout](wait_audit/report.md).

## One-bar WAIT continuation complete

On 182 selected BTC entries, the frozen policy opened the same side one bar later in 152 cases. The low Q-margin rule flagged 67 entries. It passed 4/12 later seed/block/cost cells, all in block 2. Final net after applying the rule stayed negative in 12/12. Close this rule. Results apply to one deferred late request per selected mandate on reused development periods. Native parity and saved arithmetic checks passed. [Result](wait_continuation/report.md) and [prior document bytes](wait_continuation/previous_documents/mapping.json).

## Whole-trade peer agreement complete

The retained-trade net beat a count-, side- and mandate-matched random reference in 8/12 cells. Only seed 43 in block 2 had positive retained net, on eight base trades and seven stress trades. All 12 cells failed the fixed screen. Close this rule. No new market fit is justified by these results. Ledger, trace and stream arithmetic checks passed. The sequential economics of a changed policy and the general source of BTC losses remain unresolved. [Result and scope](peer_wait/report.md) and [prior document bytes](peer_wait/previous_documents/mapping.json).

## Fit-data correlation review complete

User requested a correlation matrix. Computed Pearson and Spearman on all 45,581 fit rows for stored columns and native market features, with quality checks and chronological-thirds diagnostics. Nine market pairs reach absolute Pearson 0.90, none reach 0.95. No missing/nonfinite values or constant market columns. Two stored daily hour columns are constant and already excluded by the environment. Daily and four-hour EMA boundary occupancy remains visible. This descriptive review does not justify feature deletion or a new fit. Internal arithmetic/schema checks and visual inspection completed. [Report](feature_correlations/report.md) and [preserved prior documents](feature_correlations/previous_documents/mapping.json).

## Feature/outcome screen complete

16 November 2026. The user authorized checking feature usefulness for direction and WAIT. The 2,547 saved counterfactual rows joined to the native 60 market features at the original request bar, one bar before the executed fill. Selected feature/sign/cutoffs used base-cost block 1 only and were saved before later scoring. Daily-close log distance selected direction, weekday cosine selected WAIT. In 12 later cells direction rank had the expected sign in nine, WAIT AUC exceeded 0.5 in seven. Both frozen rules passed zero economic screens, with all selected/retained cash negative. The all-60 scan found four recurring associations documented as post-selection exploratory findings, not promoted rules. Saved rank-sum, correlation, cash, delayed-action and source-hash checks passed internally. No independent reviewer was invoked. Original WAIT states and the hourly tensor are excluded; interactions, network use and removal benefits remain open. [Report](feature_outcomes/report.md), [saved checks](feature_outcomes/saved_checks.json), [exploratory observations](feature_outcomes/exploratory_associations.md) and [prior document identities](feature_outcomes/previous_documents/mapping.json).

## Joint-feature cash screen complete — superseded next-step assessment

17 November 2026. User requested a solution to ongoing net losses. New scope: three fixed alpha=100 Ridge models predicting both isolated side cash outcomes from all 60 native features jointly; scaler and coefficients trained on base block 1 only and frozen before later scoring. This extends the single-feature evidence, not the prior optimizer or attribution studies. Later saved opportunities: 1,677 across 12 dependent cells. Positive cash and full screen each passed 1/12; all six stress cells lost. Close this exact additive predictor without alpha/threshold sweeps. No profitable model established and no new RL fit justified.

Source identity, request timing, frozen matrix/action equivalence and saved cash arithmetic checks passed internally. Initial verification stopped on a float32-versus-float64 tolerance mismatch (maximum observed difference 0.00000768 USDT on the first cell). Resumed from the unchanged saved coefficients, with no refitting or parameter changes; numerical tolerance 0.00002 plus exact action equality checked all later cells. Original source is preserved as run_initial.py. Independent review was not performed and remains pending before promotion.

Limitations: original WAIT states, hourly history and nonlinear interactions excluded; consumed development, overlapping horizons and original account sizes preclude a portfolio-profit claim. Remaining uncertainty: whether a distinct all-eligible-state opportunity design supplies an executable after-cost edge. Next decision is to assess and freeze that protocol against prior work; no such study has started. [Report](joint_cash_screen/report.md), [fixed protocol](joint_cash_screen/plan.md), [verification](joint_cash_screen/verification.json), [exact predecessor bytes](joint_cash_screen/previous_documents/mapping.json).

## Eligible-WAIT design and census complete — historical design stage

17 November 2026. User accepted protocol/readiness assessment. Original decision-value, CLOSE, range re-entry and reopening conclusions were inspected. All-opportunity direct-net learning is not generally new; the distinct current scope is the omitted eligible-WAIT population of these DQN paths. Saved-trace census: 134,959 eligible memberships with full horizon, 132,412 WAIT, 2,547 entries; 13,556 short-horizon eligible memberships excluded. No new branch outcomes, market fit or sequential strategy evaluation.

Outcome: DESIGN_COMPLETE / NOT_EXECUTION_READY. Fixed diagnostic protocol samples at most 32 WAIT per mandate before outcomes and retains existing entries, at most 13,491 rows and 2,590,272 branch steps plus 350,208 path replay steps; 60-minute cumulative cap, continuous execution. Internal saved timing/count/hash checks passed. Zero-entry mandates missing from the previous feature-screen manifest are explicitly newly pinned, not claimed to have prior identity confirmation. Full native parity remains pending. Independent review remains pending before promotion, not passed.

Next: implement and test this exact diagnostic, freeze sampled membership, verify native original-path/branch parity and resource admission. Do not launch until those readiness checks pass. No causal sequential candidate is selected; the protocol specifies the necessary later gate without treating oracle hindsight outcomes as tradable signals. All prior failed gates remain closed. [Assessment](eligible_wait_design/assessment.md), [protocol](eligible_wait_design/protocol.md), [census](eligible_wait_design/inventory.csv), [readiness](eligible_wait_design/readiness.json), [predecessors](eligible_wait_design/previous_documents/mapping.json).

## Eligible-WAIT implementation/execution authorized — historical launch stage

17 November 2026. User requested doing the necessary work through execution. Isolated runner implemented under eligible_wait_execution. It freezes deterministic WAIT selection and replays every original path once, capturing branch states. All 342 mandate parity checks must complete before outcome evaluation. No market-model inference or fit. Generated checks and runtime admission are not claimed passed before receipts exist. The original fixed scientific/work budgets remain unchanged. Root predecessor bytes preserved in eligible_wait_execution/baseline/mapping.json. Completion or interruption must supersede this launch-stage note with exact completed/pending scope.

## Eligible-WAIT diagnostic complete — closed study

17 November 2026. COVERAGE_DIAGNOSTIC_COMPLETE. All 342 saved original mandates passed exact request/due/open/eligible, equity, reward, funding and trade-ledger parity before any new branch outcomes. Frozen selection evaluated 8,197 WAIT samples plus 2,547 complete original entries. WAIT weights represent the 132,412 eligible WAIT memberships; these are overlapping seed/cost/path memberships, not independent market samples. Prior entry LONG/SHORT labels matched within 0.005 USDT.

Either constant direction had positive estimated WAIT mean in 1/18 cells only (seed 42, block 3, base LONG +7.421 equity bps). In all nine stress cells, both directions had negative mean. Under the stress path in that exceptional seed/block, LONG was -4.728 bps; the cost paths use different original states and are not a matched-cost intervention. Hindsight positive-side opportunities exist, but no observable strategy was selected. The earlier entry-only screen cannot describe all WAIT states; this new coverage evidence does not establish a missed tradable edge.

Checks: generated clone/delay/funding/cooldown/settlement checks, all native paths, existing side-label parity, source hashes, and a separate CSV/math.fsum saved verifier passed internally. No independent reviewer was used; independent review remains pending before promotion. The worker exited 0; process inspection found no remaining Python worker. Work: 350,208 original replay steps, 579,702 branch steps including 288 generated fixture steps, approximately 414.16 seconds measured execution and 915,795,968-byte peak sampled RSS. All fixed caps held. No retries, model fitting, inference, downloads, collector, protected outcomes or sequential candidate evaluation.

Decision: close this diagnostic, retain all negative gates and current baseline. Do not automatically expand samples, fit to hindsight labels or tune a cutoff. Remaining uncertainty is whether a distinct causal economic signal can identify positive-net decisions and survive sequential occupancy/costs. No concrete sequential candidate is selected; the next study requires that premise and a separately frozen nonredundant protocol. [Report](eligible_wait_execution/report.md), [cells](eligible_wait_execution/cells.csv), [weekly summaries](eligible_wait_execution/weekly.csv), [completion](eligible_wait_execution/completion.json), [saved review](eligible_wait_execution/saved_review.json), [predecessor bytes](eligible_wait_execution/baseline/mapping.json).

## Successor candidate assessment

17 November 2026. Candidate selection completed under the [new ledger](../../../candidate_selection_20261117/progress.md). Options-expiry-conditioned reversal is selected for source feasibility only; there is no execution-ready strategy. Current DQN/WAIT work remains closed. No further study is queued inside this DQN branch, and original negative gates are unchanged.

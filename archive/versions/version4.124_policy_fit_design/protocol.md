# Frozen PPO apparent economic fit: prospective no-fit protocol

## Single question and frozen scope
Can the six existing v121/v123 final policies earn positive net returns on fixed, previously used fitting chronology under the same long-horizon evaluation semantics as their already-saved later-development evaluations? Distinguish apparent economic fit from later performance before selecting another learning intervention. No underfitting verdict from negative PnL alone.

Use all six final1,048,576-step pairs: OFF42,ON42,ON43,OFF43,OFF44,ON44. Neither best seed/arm nor earlier checkpoint is selected. All are81-input hardclip policies; OFF is not an identical historical77-input model. Original pair contract bf86d00f6a8861a80755410ff22c1b2f7cb520a8b00e4d3bccc3c2bc8c6acbeb; canonical pairs are v123/run/{cell}/step_1048576. Verify original v121 sources, v123 recovery/completion/review and model/normalizer pair hashes before any replay. Never save back to these paths.

## Data and exact matrix
Only guarded consumed data/processed/version4.11/BTC_USDT_multi_tf_train.parquet and its previously pinned transform; same data/transform bytes. Read registry and require_access before hashing/loading. No VAL/TEST/September, downloads, feature recomputation or scaler fit. Design itself reads metadata/code/reports only.

Fitting membership is[0,73133). Choose by index geometry, before new outcomes, three nonoverlapping first/center/last intervals whose lengths match the existing development blocks:

|Block|New fitting rows [lo,hi)|Reused development rows [lo,hi)|Rows / expected transitions|
|---|---|---|---|
|1|[0,19736)|[73325,93061)|19736 /19735|
|2|[26698,46434)|[93253,112989)|19736 /19735|
|3|[53377,73133)|[113181,132937)|19756 /19755|

No labels, PnL or regimes select these intervals. Other fit rows omitted for a bounded comparison; no claim of complete fitting-distribution coverage. Preserve prepared features and inherited gap handling; assert index membership, monotonic unique timestamps, initial contiguous next candle and native episode boundary reasons. If preflight cannot honor these intervals, stop and report; never silently shift windows or fill gaps. No warmup or extra reset introduced: flat10000, no positions, inherited reset account/cooldown state, recurrent zero/episode_start true, one full interval until legitimate terminal. Final close/terminal settlement semantics unchanged. Random1024-step fitting is different from this diagnostic; the shared long-horizon evaluation removes one comparison mismatch but does not recreate training trajectories.

New evaluations:6policies x3fit blocks x2modes x1base-cost=36unique streams. Exactly18deterministic streams each repeat once from a fresh model/environment load with identical seeds;54total passes. Reuse exactly36 corresponding v123 final base-cost development streams, including their existing18repeat receipts; do not replay them on market data. No cost-stress/262k/intermediate checkpoint evaluation. Matrix ordered by original cell order, block1..3, mode0deterministic then1sampled. No result-dependent cancellation or expansion, except integrity/budget failure.

Sampling seed stays12390000+trainseed*100+block*10+mode at basecost, reseeded after model load as inherited. Same seeds on different markets are not matched states or causal pairs. One sampled trajectory per fixed stream cannot estimate the full sampling distribution; report deterministic and sampled separately.

## Unchanged economics and evaluator
Reuse v121 study.evaluate(pair, frame_slice, seed, arm, block, cost=0, mode, budget, original_contract) with existing risk_core and v117 telemetry/native v113 evaluator. Readiness must prove reuse is instrumentationally equivalent; no scientific source edit. CPUone-thread, weights/RMS frozen, training=False,norm_reward=False; correct81schema/arm/transform, use_soft=False. No .learn, optimizer.step, normalization updates or checkpoint rewriting. The final normalizer contains fit-wide information, appropriate for apparent fit, never described as forward-only training-period validation.

Keep same-close execution, maker.0002/taker.0005, historicalfunding, configured risk/sizing/stops/trailing/cooldown and zeroentryshaping/partialfill. This does not validate live execution. Fees/funding included; slippage already embedded, never deducted twice. Reuse later results only with exact source/runtime/data/transform/economics/model/normalizer identity. Runtime drift stops readiness rather than silently accepting incomparable results.

Record saved actions/equity/raw rewards, trade ledger, entry eligibility/probabilities/blocked requests, risk diagnostics, full-horizon/terminal cause and reload digests. Record before/after weights and normalization content fingerprints. Repeats are checked runtime assertions with both array digests; do not imply separately saved repeat trajectories unless actually retained. Native HOLD reference is0net/0trades with flat cash/no holdings under this contract; verify with synthetic fixture, no new market HOLD rollout needed. No predictive labels invented from action directions.

## Fixed interpretation, not promotion gates
For each policy and mode separately, report all3fit and all3later blocks: net, full horizon, trades, drawdown, fees, signedfunding, embeddedslippage and eligibility. Pool net only as sums of separately initialized accounts, never compounded. Compute existing accounting allowance B=.005*(1+2*closedtrades+nonzero_funding_events) per stream. Count nonzero_funding_events across the supplied interval exactly as the inherited evaluator does, including for early legitimate termination; do not substitute paid-event counts. B is a numerical reconciliation bound, not statistical confidence or an economically meaningful profitability threshold.

- Integrity/budget failure: INCOMPLETE; no diagnosis.
- Any fit block has fewer than30closedtrades: LIMITED_SUPPORT for that policy/mode; show all results without a fit-success conclusion. Zero-trade HOLD remains a behavior finding, not missing data.
- All3fit blocks full horizon with net>B and sufficient support, with all3later nets<-B: APPARENT_FIT_WITH_LATER_FAILURE. Prioritize transfer/state-distribution review; not proof of a sole overfitting mechanism. High DD remains prominently adverse; this label does not imply a safe/profitable candidate.
- All3fit blocks net<-B and sufficient support: NO_POSITIVE_APPARENT_FIT_IN_TESTED_WINDOWS. The policy fails even on these fitting periods under this evaluation protocol. Cannot distinguish absent learnable economic signal, learning design/optimization, representation or training/evaluation state-distribution mismatch.
- All other complete cases: MIXED_OR_NEAR_ZERO. Report variability; do not tune windows, add seeds or extend fitting automatically. Legitimate insolvency is an adverse full accounting result, never excluded to manufacture a favorable label.

Never aggregate across policies/modes into a single pass. No accuracy requirement, selected winner or claim of independent generalization. v123 NO_CONSISTENT_IMPROVEMENT and all earlier failed gates remain unchanged. Final deliverable is one bounded diagnosis and one justified next decision, or an explicit inconclusive result; no automatic new experiment.

## Budget, integrity and readiness
Proposed future implementation/execution budget:7200active seconds including synthetic readiness, imports/preflight, inference/repeats and final saved-artifact verification;1GiBnew unique physical artifacts. Preserve current2.9GB prior artifacts; do not copy model archives unnecessarily. Expected inference roughly45–75minutes from v123 timing, not a promise. Five-hour cooling is not due inside this2h cap; no cap increase/retry without approval. New controller and fresh process per unique stream+its required repeat, no training, no duplicate process, exclusive output, no resume of partial unit. Stop owned worker on failure; preserve partial evidence. Existing monitor is reusable read-only with appropriate fit/development labels. If followup requested, ETA+10min only.

Readiness must bind this protocol, final model pairs, source/runtime/data/transform and prior development outputs. Tests must cover wrongperiod/endpoints, forbiddendata guard before read/hash, wrongarm/schema/normalizer rejection, frozen policy/RMS, identical-action/economics parity with native evaluator, actual sampled/deterministic seed-reset/reload behavior, exact36/54matrix, all interpretation/support boundary cases, and worker/budget/partial-file failures. Use small synthetic fixtures without fitting; do not rerun existing heavy learning controls. No implementation or inference is authorized by this design approval. Separate concrete implementation/replay approval is needed after the plan is reviewed.

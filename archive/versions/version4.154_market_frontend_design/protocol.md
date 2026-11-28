# Matched market PPO frontend comparison

Status: DESIGN ONLY. Proposed disposition: PROCEED_TO_SEPARATE_IMPLEMENTATION_READINESS, subject to independent design review. This document authorizes no implementation, model loading, replay or training. The user approved the design task in v153, including its independent review.

## 1. Question, treatment and decision

On the consumed BTCUSDT USDT-M Futures development task, does replacing the custom feature extractor with the existing parameter-free information-preserving Padding frontend improve the ordinary PPO policy consistently at 1,048,576 transitions?

The treatment is the **frontend package**, not an isolated GRN, Time2Vec, dropout or parameter-count component. Both policies retain the same observation, task, ordinary all-valid PPO objective, recurrent/head dimensions, optimizer settings, normalization algorithm, sampler implementation and evaluation rules. Different induced gradients, optimizer trajectories, recurrent states and actions are consequences, not additional selected interventions. This diagnostic does not estimate the cause of every historical production loss.

Reuse all three completed v141 ordinary-custom controls and their registered evaluation evidence. Train exactly three fresh simple policies, in seed order 42,43,44, after separate implementation/readiness and launch approval. No new custom fit, synthetic learning study, alternate frontend, chosen checkpoint, entry-only actor loss or fallback six-fit experiment is included. Failure to establish valid retained-control matching rejects launch under this protocol.

The contrast is adaptive exploratory development: custom outcomes and earlier synthetic outcomes are already known, and the market periods have been repeatedly consumed. All three seeds and all fixed score blocks must remain; there is no independent-confirmation or population-significance claim. Full economic failure remains failure even if a relative comparison improves.

## 2. Existing evidence and novelty

The v153 review and v128 evidence mapping distinguish completed immediate-cue PPO, synthetic economic PPO and supervised market forecast comparisons. v132's simple signal means are positive in 6/6 streams, while all three custom sampled means are negative; simple nevertheless fails all six synthetic DD gates and neither family passes its complete criteria. v96 favors custom relatively under supervised MSE, with negative chronological transfer for both. v142 tested an actor objective change with custom in both arms, not this frontend contrast. v152 found low local recurrent-state sensitivity; it does not establish a frontend cause by elimination.

New evidence would be a direct frontend-package contrast under the original market PPO task, using the existing alternative and matched common initial tensors. Its purpose is to choose whether that replacement deserves consideration, not to re-prove known-cue learning. Prior v132/v136 risk failures, v119/v123 market failures, v142 NO_CONSISTENT_MARKET_TRANSPORT and v152 LOW_EFFECT_AT_TESTED_ANCHORS remain unchanged. See [evidence_mapping.md](evidence_mapping.md).

## 3. Retained comparator and source identity

The fixed comparator is `versions/version4.141_market_timeout_recovery/run/control_{42,43,44}`. Each has native ordinary actor loss (`entry_actor_only=False`), initial/final pairs, 64 rollout/update records, saved sampler/mask/RMS/reset/eligibility telemetry and a training summary. Control42 retains its original v138 contract; control43/44 retain v141 contracts. Do not relabel them as newly trained or overwrite pair metadata.

Reuse 36 control policy streams (indices 006–017 and 042–065), nine exact reload repeats (078–080 and 087–092) and six HOLD references (096–101): 51 retained passes. Per-item identities and original contracts are listed in [retained_metadata.json](retained_metadata.json). Historical treatment streams are background only, not additional matched controls. Existing initial/final normalizers remain paired with their own policies.

Before implementation can reach readiness, verify all original control cell/evaluation inventories, final v142 review identities, original v138 failure preservation and v141 completion/source/runtime/data contracts. Recompute saved-array arithmetic in the final review; do not run old policies again merely because the outputs are retained. Retained artifacts are immutable inputs; hardlinks are optional only with write-denial protection covering aliases and original paths. Do not change shared file attributes or overwrite a link. Unique physical bytes are counted once; copied bytes count separately. Original failed attempts and closed budgets remain preserved, not retried or charged as new completed transitions.

Source/runtime equivalence is exact for inherited scientific behavior. Pin the installed original Python/package identities and relevant runtime source hashes, and all current source/config/data-contract identities. A changed implementation cannot silently use these controls. Version-local wrappers/serialization fields needed for the new frontend must be source-diff reviewed and mechanically shown behavior-neutral outside the treatment. If numerical identity or matching cannot be demonstrated, stop at NOT_READY; do not automatically recreate the old controls.

## 4. Representation, initialization and native RNG contract

Both arms observe 81 float32 values: 60 market fields, 17 native account fields and four risk slots fixed to literal zero. The fixed simple frontend is v129's `Padding`: `concat(x[0:81], zeros(47))`, producing 128 outputs, without trainable projection, activation, deletion, whitening or time rearrangement. Custom retains `CryptoSotaFeatureExtractor(60 market,21 account,4 time,128 output,use_attention=False)`, including its native GRN dropout 0.2. Both use separate actor and critic one-layer LSTMs with 128 inputs/hidden units, shared frontend, two 128-unit layers in each head and the same action/value heads. No parameterized dummy modules are added.

Unique trainable parameter counts: common backbone/heads 330,756; custom frontend 157,920; total custom 488,676 and simple 330,756. Simple has 47 unexcited input columns in each LSTM; those parameters still exist and may decay. The simple `features_extractor`, `pi_features_extractor` and `vf_features_extractor` aliases must all reference the intended shared Padding object. Optimizer parameter groups must cover only the actual simple policy parameters exactly once, with no stale custom parameters and empty initial Adam state.

**Fixed historical-anchor coupling:** for each seed, reconstruct the pinned native custom constructor and original pre-learn sequence under that seed, on a schema-equivalent generated/no-step environment in readiness. Require every reconstructed custom initial tensor's digest to equal the original saved initial pair, with the expected empty optimizer. Construction must leave market environment reset ordinal zero, empty schedules and fresh normalizer state. Inspect/verify the original order: environment construction, native model construction, initial model/normalizer save, initial metadata/callback setup, then `learn` and its first actual reset. Do not insert a market reset during new setup.

Preserve the native Python, NumPy and CPU Torch global RNG state after that original pre-learn sequence, plus the relevant environment/action-space seed state. Construct the simple policy inside a preserved-RNG context; copy exactly the same-named `lstm_actor`, `lstm_critic`, `mlp_extractor`, `action_net` and `value_net` tensors from the matching seed's native initial custom policy. Restore the captured native pre-learn RNG state and fresh environment/normalizer state before learning. The simple policy is **not** initialized from a separately seeded simple-template backbone. Initial logits and values are not forced equal because frontend representations differ.

The existing initial pair does not serialize global RNG as a scientific checkpoint. A weight digest alone is not evidence of RNG identity. Readiness must independently reconstruct and compare the original native sequence, including save/callback setup, prove new save/instrumentation/setup does not consume RNG or reset the environment, and preserve all three RNG snapshots/digests in the initialization receipt. Do not use whatever RNG state a model loader happens to leave behind. Actual launch repeats this exact initialization contract and checks the saved initial receipt before any fit step. Retained initial tensors may be loaded only after separate implementation approval; no final market model forward is permitted in readiness.

Training thereafter uses native global RNG semantics, native `EntryActorPPO` with `entry_actor_only=False` and its installed recurrent buffer. Do not transplant v129 ContextPPO's separate collection/optimization RNG, template seeds or per-update reseeding. Native cyclic minibatch splits and KL early stopping remain intact. Custom dropout consumes random draws that Padding does not; subsequent global RNG draws, actions, minibatch splits, KL stopping and visited states may diverge. This is an explicitly conditioned native-package comparison, not an equal-uniform paired trajectory or a sample from the default independently initialized simple-policy population. Save and report divergence; do not erase it by resetting RNG at updates.

Use seed/rank/reset-ordinal plans `SeedSequence([seed,rank,ordinal])` identically for common ordinals. Native `FrameEnv.reset` chooses its own actual reset seed from that plan; matching `VecEnv.seed` alone is insufficient. Actual termination may change reset counts. Policy recurrence resets only on actual episode starts; account state, return RMS and later market RMS may legitimately differ with trajectories. Never transplant another policy's hidden state, force equal actions or overwrite normalizers to create apparent matching.

## 5. Unchanged market task and access

Reuse v137/v141 ordinary-control economics and data contracts. Native same-close entry and next-candle stop/trailing/funding handling; one position; 8% equity margin allocation, leverage 3; SL 1.5 ATR, TP 3 ATR; native 48-bar holding/trailing-freeze and 48-bar reentry cooldown; maker 0.0002, taker 0.0005; historical signed funding; partial-fill probability zero; entry shaping zero. Preserve base `friction_mult=1` and stress `=2` exactly, including inherited fee semantics. Slippage is embedded in executed prices and must not be deducted twice. Do not import the synthetic next-open adapter or opportunity clock.

Raw reward remains native clipped `100*log(equity_next/equity_previous)`. Training random-start episode cap is 1,024 transitions; sampling truncation preserves holdings and native recurrent time-limit bootstrap. True data/session termination is different and settles positions. Evaluation begins flat with 10,000 and zero recurrent state in each full fixed development block; liquidation/insolvency is an adverse outcome, not a missing stream to exclude.

Only the guarded, consumed `data/processed/version4.11/BTC_USDT_multi_tf_train.parquet` is eligible for future market execution. Fit rows `[0,73133)`; score blocks `[73325,93061)`, `[93253,112989)`, `[113181,132937)`, with 192-row gaps. Require exact original dataset/manifest/fit-transform/schema/timestamp identities and no prohibited calendar overlap through `research_access`. The v113 hardclip transform is unchanged. Do not fetch new data, read validation payload, reserved TEST or September, or restart the collector. This design uses text/JSON metadata only, no payload.

Fresh own normalization per simple fit: first 60 market fields normalized, account21 unscaled, `clip_obs=5`, `norm_reward=True`, `clip_reward=10`, `gamma=.999`, `epsilon=1e-8`. Risk OFF remains fixed. Training reward return RMS can differ as an induced effect. Evaluation uses the policy's own frozen final normalizer, raw reward and no RMS updates. Schema/arm/transform mismatches fail closed.

## 6. Fixed fit, opportunity and readiness quotas

| Item | New work | Retained comparison evidence |
|---|---:|---:|
| Fits / seeds | 3: simple42, simple43, simple44 | 3: custom42, custom43, custom44 |
| Transitions per fit | 1,048,576 | 1,048,576 |
| Total transitions | 3,145,728 | 3,145,728 |
| Rollout/update cycles | 192 (64 per fit) | 192 |
| Maximum scientific Adam calls | 15,360 (5,120 per fit) | Actual original counts, up to 15,360 |
| Initial/final model-normalizer pairs | 6 | 6 |

Recipe: CPU float32, one intra/inter-op thread, deterministic Torch algorithms, no AMP/GPU fallback; eight environments, `n_steps=2048`, batch 2048, ten epochs, LR 3e-5, gamma .999, GAE lambda .95, clip .15, entropy .03, value coefficient .5, max gradient norm .5, target KL .05, normalized advantages, no value clipping or SDE. Native Adam weight decay 1e-4, eps 1e-8, betas(.9,.999) and remaining pinned defaults. No schedule or hyperparameter search. Exact final endpoint is after update64, not merely the final collection callback. Native KL can reduce actual minibatch/Adam counts; do not force extra updates.

Use fixed transition budgets without stopping for favorable PnL. At least 4,096 recorded native pre-action eligible transitions per fit is an engineering support floor, not a power proof. Lower support, including legitimate zero eligibility, yields an insufficient-training-opportunity result without extending fits, resampling or removing a seed. Record eligible/HOLD/blocked/entry counts, reasons, mask/transition identities, native cyclic splits and valid/entry row mappings, reset schedules, per-update RMS and learning metrics. Repeated epochs are not new opportunities. Nonfinite arithmetic or independently invalid metadata triggers integrity handling; low legitimate support alone does not.

Future implementation/readiness quota: at most 4,096 generated environment transitions and 512 disposable mechanical Adam calls **cumulatively including failures**. No scientific learning curve, market policy inference or market fitting during readiness. Inherit prior proven tests where applicable; use new tests only for Padding/schema/aliases, parameter copying, native RNG/pre-learn/save purity, normalizer/reset parity, family-aware save/load, ordinary-loss/native recurrent masks and fresh-parent finalization. Reuse earlier known-cue/null learning evidence; do not run another trained synthetic positive control. Mechanical fault injections must catch swapped family/schema/tensors/normalizers, contaminated RNG/reset state, changed source/runtime and wrong comparator/job inventories.

## 7. Evaluation matrix and saved-result verification

After all three new fits, evaluate final endpoints only: `3 seeds * 3 blocks * 2 costs * 2 modes = 36` unique simple policy streams. Repeat all nine deterministic base-cost streams in fresh reload processes, saving second complete arrays/ledgers and exact equality receipts. New passes: 45. Retain 36 unique custom streams, nine old exact repeats and six old HOLD references unchanged. Combined: 96 passes, 72 unique policy streams and six unique HOLD references. Reuse does not count as newly executed transitions.

Block lengths are 19,735 / 19,735 / 19,755 transitions. New unique policy maximum 710,700; new repeat maximum 177,675; **new evaluation maximum 888,375**. Combined old/new maximum including HOLD is 1,895,200. Early liquidation shortens an observed stream; it is preserved as failure evidence. No initial market policy evaluation, extra action replay, per-checkpoint evaluation or selected seed/window.

Use the inherited evaluation seed `12390000 + train_seed*100 + block*10 + cost*2 + mode`, with NumPy/Torch reseeded after model load; mode0 deterministic argmax, mode1 native sampled distribution. Architecture/family must not enter the seed formula. Own frozen RMS, one action distribution forward per transition and recurrent reset only at actual episode start. A single sampled trajectory is not its population expectation.

Persist actions/probabilities/equity/raw rewards/funding/balances/native step/reasons/opened flags, trade ledger, net/gross-at-executed-prices, fees, funding, slippage, turnover, drawdown, eligible counts and full-horizon/terminal reason. Repeat exact arrays, ledgers and summaries, not only their means. The family-aware loader must resolve new simple class metadata without mutating scientific evaluator logic. Old custom arm metadata remains false and must never accidentally activate entry-only actor training for the simple family.

Independent final saved-result review is required before a scientific conclusion: all exact pairs/endpoints/initial common-tensor receipts, 64-cycle quotas, full retained/new provenance, row/mask/schedule conservation, unchanged sources/runtime/data identities, 45 new passes plus 51 retained passes, literal executions/fees/funding/equity/reward/DD, exact repeats, original decision arithmetic, budgets/storage and absence of owned workers. Model/RMS freezing, initialization/RNG equivalence and runtime computations retain their assertion/mechanical-proof scope unless independently replayed; do not overclaim saved snapshots. No extra scientific replay is authorized by review.

## 8. Prospective decision rules

Keep v137/v141 market gates numerically unchanged, interpreting simple as candidate and ordinary custom as comparator. Per-stream numerical allowance `B=.005*(1 + 2*closed_trades + nonzero_funding_events)` is rounding tolerance, not a confidence interval.

First require integrity/completeness and the training opportunity floor in every retained and new fit. Then require each of nine simple deterministic base-cost streams to have at least 30 trades. For **each** seed require: summed simple-minus-custom net over the three separately capitalized blocks greater than the sum of their six allowances; at least two of three block improvements greater than the two respective allowances; and each simple block DD <= custom DD + .01. All three seeds must pass. Pool independent account units by summation, not compounded portfolio returns. Preserve the original gate order for early liquidation/insolvency as well: report the adverse terminal reason and actual outcomes, never exclude the stream or replace it as missing. Full horizon is required by the absolute gate below; there is no newly added primary termination veto.

The stronger absolute candidate requirement is **all 36 simple streams** net>B, at least30 trades, DD<=.10 and full horizon. HOLD remains zero net/trades. Preserve failed synthetic1%DD gates separately; the existing market10%limit is not a relaxation of those historical findings.

Decision order:

1. Invalid/incomplete identities, quota/resource/runtime failure or missing units: `INCOMPLETE_INTEGRITY_OR_BUDGET`; no valid architecture-effect conclusion.
2. Training opportunity floor failure: `INSUFFICIENT_TRAINING_OPPORTUNITY_SUPPORT`.
3. Primary trade floor failure: `INSUFFICIENT_SUPPORT`.
4. Primary relative gate failure: `NO_CONSISTENT_FRONTEND_IMPROVEMENT`.
5. Relative pass but absolute fail: `IMPROVEMENT_WITHOUT_PROFITABILITY`.
6. Both pass: `EXPLORATORY_DEVELOPMENT_CANDIDATE_REQUIRES_CONFIRMATION_DESIGN`.

Report all absolute outcomes even if decision order stops earlier. A positive pooled total or lower loss alone is not profitability. Negative/mixed results close this exact frontend hypothesis/budget; no automatic depth/entropy/2M or feature sweep. Both arms failing does not prove absent information or universal RL failure. A favorable result supplies only a candidate for separately approved confirmation design; no protected-data release, production adoption or live orders.

## 9. Time, memory, storage and stopping rules

Propose one **new 86,400-active-second (24-hour) ceiling** covering future implementation/readiness, all new execution, verification/review and closure. This is a prospective allocation, not authorization today, and does not reopen v152 or any prior budget. Within it: per fit <=7,200 active seconds from worker startup through saved completion; reserve 21,600 seconds for evaluation, final verification/review/closure. Require at least `7200*remaining_fits +21600` before each fit: 43,200 seconds at the first fit. Readiness must leave that minimum after its independent review and final accounting seal; otherwise no launch.

Active work is charged through explicit durable session accounting, including startup/import/save/controller overhead, all failed work and review. An open session continues charging on interruption conservatively; no hidden reset. A verified closed readiness stop permits waiting for separate user launch approval without billing that idle interval; any subsequent preparation must be separately charged and reclosed before authorization binding. Whole-task cooling follows each five active hours with at least20minutes recorded pause, carried across workers. Per-fit active time excludes only recorded cooling. No automatic retry or partial-unit resume. Timeout, storage, integrity or memory failure terminates owned worker safely, preserves partial artifacts and requires a separately reviewed user recovery decision without debt reset.

Direct historical timing: v141's three fresh custom fits plus96 passes/finalization used25,992.291 active seconds,28,392.293 wall seconds and2,400.002 cooling seconds. Claim-to-completion filesystem metadata estimates recovered fit maxima6,368.860 active seconds and evaluation maximum88.665 seconds. Those per-job metadata proxies omit startup/supervisor overhead and are not monotonic benchmark receipts. Budget new simple work conservatively without assuming it is faster: 3*6,368.860 +45*(2*88.665)+3,600 review = approximately30,686.428 active seconds, excluding implementation/readiness; hard fit and total guards still dominate. This is planning evidence, not a promised completion time. v140's real slowdown timeout remains relevant. [Resource evidence](resource_evidence.json).

Artifact cap **4 GiB unique physical bytes**, including new outputs, readiness artifacts, specifically retained control/evaluation payloads and copied baselines. Initial metadata measurement of retained payload is157,370,679 bytes. Conservative new half-matrix bounds plus full test/log allowance, retained payload and128MiB initialization/resource evidence allowance sum2,256,157,239 bytes. Readiness must independently recompute the bound, identities and free-space requirement; require at least6GiB free on the destination volume. All other existing source datasets are referenced, not duplicated into outputs. Lossless compact sampler storage is required; no quadratic padded trace dump.

One controller, fresh process per fit/evaluation/repeat, no concurrency. Worker RSS and private memory <=4GiB; host available physical and commit headroom each >=3GiB while running, >=6GiB before launching a new worker. These guards control safe failure, not guarantee no Windows error. Use bounded retry of atomic status replacement only under a tested no-duplicate-write contract; never retry scientific units automatically. Resource instrumentation must consume no scientific RNG and alter no model/environment state. Preserve unrelated processes. Monitor only if requested; use ETA+10minutes scheduling rather than frequent checks.

Final launch approval must bind exact protocol, source/runtime/data pins, independent readiness review, final accounting stop after that review, budget origin/charged debt and control inventories. Missing/stale identity, insufficient reserve or unclosed work means DO NOT LAUNCH.

## 10. Present decision

The design selects the retained-control route because native initial-tensor/RNG coupling is reconstructible from pinned source and original metadata, subject to mechanical proof at readiness. It removes three unnecessary custom fits without claiming that runtime checks have already passed. No six-fit fallback is part of this proposal. Independent review may reject the design if that coupling, the task isolation or budgets are not defensible.

If independent design review passes, recommend only separate version-local implementation/readiness. That future task may build/test the runner and verify retained inputs within the defined quotas, but may not launch market training. A further explicit launch approval is required. Current design reads sources/JSON/filesystem metadata and writes documents only.

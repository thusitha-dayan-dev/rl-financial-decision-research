# Matched discount / terminal-growth comparison — design only

29 October 2026. **PROCEED to isolated implementation and correctness checks; NO TRAINING LAUNCH from this document.** Primary design review complete, not an independent readiness verdict. The user approved this design after the reward review. No production source, model, environment execution or market payload was used in designing it.

## Decision question and limits

In a shared finite 1,024-bar trading task with fixed reward scale, does RecurrentPPO with gamma=1 learn better cost-inclusive terminal log growth than gamma=.999, across three seeds and the same chronological development blocks?

The single between-arm treatment is policy discount. Its effects on critic targets and GAE are part of the treatment; this is not a pure actor-loss intervention. Both arms require fresh training. The shared task differs from the original continuing/sampling-cutoff task, so a positive result would support this conditional design, not establish discounting as the primary cause of the old losses or make an old failed gate pass.

The horizon is an engineering choice inherited from the existing sampling length, not an outcome-selected best horizon or a claim about the user's preferred investment horizon. At 15 minutes per bar it is 10 days 16 hours. It defines an account-management mandate with known ending time. This first study cannot establish continuous unrestricted deployment performance.

New evidence beyond [v11](../../versions/version4.11/learning_interactions/report.md) and [the completed reward review](../reward_objective_review/report.md): a controlled policy-learning effect under an explicit terminal objective. Earlier work measured arithmetic, normalization and descriptive path ordering; it did not train this matched contrast. No repeat entropy, generic synthetic-learnability, reward-sign or optimizer experiment is selected. The [CLOSE result](../ppo_close_comparison/final_readout/report.md) remains NO_CONSISTENT_CLOSE_IMPROVEMENT.

## Exact arms and common task

| Component | Discounted control D | Terminal-growth treatment U |
|---|---|---|
| Policy/critic/GAE gamma | .999 | 1.0 |
| Raw reward | 100 log(E_next/E_now), entry shaping zero | Identical |
| Reward scaling | Fixed divisor 1; no online reward RMS or ±10 normalized-reward clipping | Identical |
| Horizon | 1,024 transitions, true terminal settlement | Identical |
| Boundary bootstrap | None at the genuine mandate end | Identical |
| State | Existing 81 fields plus remaining fraction (1024-elapsed)/1024 | Identical |
| GAE lambda | .95 | .95 |
| Action behavior | Original WAIT/LONG/SHORT, no learned discretionary CLOSE | Identical |

For positive equity without raw clipping, U's episode reward sum is exactly 100 log(E_1024/E_0). D's return is the discounted path functional derived in the previous report. U has finite values because the task genuinely ends; a continuing gamma=1 value function is not assumed. PPO's approximate values, GAE, minibatch standardization, entropy and finite optimization still prevent claiming exact maximization of either scalar objective.

The common changes from the latest historical control are terminal semantics, one time-to-go field, and fixed reward scaling. They are deliberately applied to BOTH arms. Their own effects cannot be attributed by this two-arm study. The fixed divisor follows the existing 100-times-log reward units; it is not fitted from favorable paths. Market observation normalization remains adaptive during training and frozen during evaluation, using each policy's own statistics. It can diverge through treatment-induced trajectories; do not forcibly equalize later endogenous states or RMS. There is no reward RMS gamma to accidentally change.

Time-to-go is the declared mandate clock, not a lookahead to the next missing-data gap or a future price. Add it to the unnormalized account fields without moving market time features or changing their transforms. The new observation width is 82. Measure and record the resulting parameter count during implementation; do not reuse the historical 81-input parameter count. Both arms must have identical full initial tensors and geometry for each seed.

Reuse existing custom GRN+Time2Vec, recurrent architecture and ordinary native RecurrentPPO. Both arms: CPU float32, eight environments, n_steps=2,048, batch=2,048, 10 epochs, LR=3e-5, clip=.15, entropy=.03, value coefficient=.5, max gradient=.5, target KL=.05, advantage normalization, Adam weight decay=1e-4/epsilon=1e-8/betas(.9,.999), custom dropout=.2. No actor masking, clipping change, depth change, optimizer customization, entropy schedule, drawdown penalty or trade bonus.

Economic rules retain the corrected CLOSE-study common implementation: initial balance 10,000 USDT, margin 8%, leverage 3, SL 1.5 / TP 3 times max(ATR,.005 price), trailing-freeze 48, cooldown 48, one position, no partial fills, maker 2 bps/taker 5 bps, historical funding, entry shaping zero. Base friction 1 and stress friction 2 affect spread/slippage only. Do not add a second exit charge. Exits triggered at the horizon use the existing true-termination execution semantics; native protection/exit occurs first as usual, then settle any remaining position exactly once. Recompute final reward from pre-step equity to settled final equity. Native insolvency/raw clipping remains recorded; an insolvency is an economic failure, never a replaced episode.

## Calendar and sample support

Only the consumed TRAIN source/transform already used in the CLOSE protocol is eligible. Fit rows [0,73133); score blocks [73325,93061), [93253,112989), [113181,132937). Keep the 192-row separating gaps. No VAL, TEST, reserved September, new features or online data. A later implementation must bind exact source identities and the data-use declaration before payload access; this design grants no bypass of existing guards.

Training start choices must have the full 1,025 observations within a contiguous valid session, using timestamp/schema metadata only. Common seed/rank/reset-ordinal start plans in both arms. Do not cross data gaps, select starts by reward or expose future gap locations. If the existing pinned source cannot supply this geometry, return DESIGN_NOT_IMPLEMENTABLE rather than invent an imputation or alternate dates.

For each score block, use all 19 complete nonoverlapping windows starting at offsets 0,1024,...,18432. Each uses 1,025 observations for 1,024 transitions; adjacent windows share a boundary observation but no transition. Omit the declared 279/279/299 remaining transitions, consistently in both arms. All 57 fixed windows must pass continuity checks before training; do not discard failing windows after outcome inspection. These are already repeatedly consumed development periods, not new holdout evidence.

Reset balance, holdings, account history and recurrent state at each mandate start. Each window is an independent 10,000-USDT account; no funding or return is fabricated across gaps. A full score stream consists of the 19 mandates for one seed/arm/block/cost/mode. Economic early termination remains in the fixed denominator of 19 and fails the absolute full-horizon criterion; never substitute another window. Report why each episode ended.

## Fixed work allocation, not an elapsed-time kill

- Fit order: D42, U42, U43, D43, D44, U44.
- Six fresh fits, each exactly 1,048,576 transitions / 64 rollout-update cycles / at most 5,120 Adam calls; 6,291,456 fit transitions and at most 30,720 Adam calls total. Native KL stopping is allowed and recorded; it does not authorize more transitions. Save initial and final pairs only, 12 pairs total. No best-checkpoint selection, extra seed, 262k economic promotion or 2M extension.
- Each fit needs at least 4,096 pre-action flat-entry-eligible transitions and 4,096 occupied transitions. Record unique calendar starts, eligible timestamps, reset ordinals, actual entries and repeated calendar exposures. The floors are engineering screens, not power estimates; 1M steps are not 1M independent opportunities.
- Final evaluations: 6 policies × 3 blocks × 2 friction levels × 2 modes = 72 unique streams. Repeat all 18 deterministic base-cost streams by fresh load; add 6 HOLD reference streams. Total 96 passes, each at most 19×1024=19,456 transitions, or 1,867,776 evaluation transitions. Overall scientific ceiling 8,159,232 transitions. Repeats do not enlarge statistical support.
- Evaluation RNG seed: 12,390,000 + seed*100 + block*10 + cost*2 + mode, common across arms; sampled trajectories need not coincide. One sampled path does not estimate its entire stochastic expectation.
- Generated implementation checks only, up to 2,048 transitions and 64 Adam calls, separate from science. No additional supplied-cue learning curve or tuning.
- At most 4 GiB new artifacts. Reuse existing resource checks and serial fresh workers; no new watchdog framework/recovery versions. Pre-worker available physical/commit RAM and disk at least 6 GiB, ongoing host available at least 3 GiB, worker RSS/private at most 4 GiB. Keep five-active-hour / twenty-minute cooling. Record actual elapsed time; do not stop a healthy fit for exceeding an arbitrary hour estimate. No automatic retry, partial resume or silent quota extension.

## Outcomes fixed before learning

For mandate i define g_i=log(E_end/10000), net_i=E_end-10000, and intra-mandate maximum DD_i including the initial balance and settled final equity. Report each episode, not only means. For a stream report mean g over the fixed 19 mandates, summed net (19 separately capitalized accounts), total trades/costs/funding, and worst DD_i. Summed net is not a compounded return; worst mandate DD is not continuous multi-month drawdown. Do not compare these numerically with the original long-account DD as an improvement claim.

Classification order:

1. Invalid endpoints, source/tensor contracts, terminal/reward identities, missing streams or repeat failures: INCOMPLETE_OR_INVALID. No economic conclusion or retry.
2. Any fit below either opportunity floor: INSUFFICIENT_TRAINING_SUPPORT. No automatic step extension.
3. Any U deterministic/base stream below 30 executed closed trades: INSUFFICIENT_EVALUATION_SUPPORT. An all-WAIT improvement is not success.
4. Relative improvement requires EACH seed: mean of its three paired base/deterministic block log-growth differences >0.0001; at least two of three block differences individually >0.0001; U worst-mandate DD <= D worst-mandate DD +.01 in every block. The one-basis-point average log-growth margin per mandate is a prospective engineering relevance screen, not a significance threshold. Failure: NO_CONSISTENT_DISCOUNT_IMPROVEMENT.
5. Absolute criterion for ALL 36 U streams: mean log growth >.0001, at least 30 closed trades, worst mandate DD <=.10, every mandate reaches its scheduled horizon, and summed net exceeds the sum of per-mandate arithmetic allowances .005*(1+2*trades+nonzero funding events). Allowances are inherited accounting tolerances, not uncertainty intervals. Relative-only pass: IMPROVEMENT_WITHOUT_PROFITABILITY. Both pass: CONDITIONAL_FINITE_HORIZON_DEVELOPMENT_CANDIDATE.

Report absolute outcomes even if an earlier gate fails. Publish all seeds/blocks/costs/modes. No trade, horizon, coefficient, favorable block or winner-seed selection. Three seeds and correlated market windows cannot prove a universal causal market result. The .10 DD threshold and trade support do not become a deployment guarantee merely because they are numerically similar to older gates.

Negative decision: do not replace production reward or repeat this exact gamma contrast with arbitrary extra steps. Relative improvement still losing: retain it only as mechanism evidence. Full conditional pass: next decision is whether it transfers to the intended continuous account-management setting, not live orders, protected-data access or immediate production promotion. Old market and OI failures retain their classifications.

## Required implementation evidence before any launch

Implement in research-local adapters; leave production files and previous artifacts untouched. Reuse existing accounting/normalization primitives and launcher where feasible. Required checks are limited to what changes:

1. Exactly 1,024 transitions; true terminal flag; one settlement; no terminal bootstrap; settlement reward identity. Cover final-bar TP/SL/already-flat, insolvency and data-gap refusal with generated fixtures.
2. Time-to-go 1 at reset, decreases correctly to 0 at terminal, remains unnormalized and has no future-market/gap information. Both arms schema/parameter count/common initial weights/reset plans match.
3. No reward RMS adaptation or normalized clipping; actual buffer rewards equal raw reward except valid handling of genuine boundaries. Only policy gamma differs in exported configuration. Observation normalization retains its established behavior.
4. A generated fixed finite path has the expected terminal log sum; native critic targets/GAE use each registered gamma and lambda, with correct terminal masks. This is integration verification, not a new learnability experiment.
5. Exact endpoint and frozen model/normalizer evaluation reload, deterministic repeats, literal ledger/reward reconciliation, evaluation-window manifest and quotas.

A saved-result verification must occur after execution, before any scientific conclusion. This primary design has no new independent reviewer verdict; previous independent reward-review receipts do not certify this protocol or its future implementation. Do not mark implementation/readiness complete from document inspection.

## Design outcome

**PROCEED to the small research-local implementation**, because a meaningful between-arm discount question can be isolated in a common finite task. **Reject the shortcut of changing only root GAMMA to 1**, because it fails the declared objective/boundary/scaling contract. The original-market primary-cause question remains outside this conditional comparison. No extra experiment is bundled, and no training was started by the design task.

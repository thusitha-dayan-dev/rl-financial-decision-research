# Matched market PPO CLOSE comparison

2026-10-28. User authorized design, then explicitly requested training to start. Execution is authorized after local implementation/correctness checks; do not request launch permission again for this exact study. No live trading or production modification.

## Question and treatment

Does enabling learned discretionary closing improve the complete sequential PPO strategy, including later entries and cooldown, compared with the same PPO recipe without that capability?

Use the reviewed v178 81-field adapter with shared v176 gap correction in BOTH arms. Flat actions remain WAIT/LONG/SHORT. While occupied, OFF ignores all requests; ON closes on the opposite-direction code, otherwise continues. No reversal, resize, TP extension/cancellation, new feature or action-head expansion. Native protections remain active. The different action aliases/entropy effects and resulting entry/state trajectories are consequences of the capability package, not separately isolated exit-quality effects.

Evidence: [v186](../../versions/version4.186_resource_admission_recovery/report.md) supports supplied-cue learning. [The small tree screen](../close_exit_screen/report.md) failed for four features, one age1 decision and fixed entries; it is opposing evidence but cannot reject recurrent, repeated management with jointly learned entries. [v174](../../versions/version4.174_evaluation_only_recovery/result_closure/report.md) rejects the previous frontend comparison, not this capability contrast. [v177](../../versions/version4.177_next_research_decision/protocol.md) defines the reviewed action semantics. No previous negative gate is changed.

## Matched scientific settings

- Six NEW fits: OFF42, ON42, ON43, OFF43, OFF44, ON44. Seed-paired initial full policy tensors must match; both fresh empty Adam and normalizers. Old v174 controls have different settlement economics and cannot be reused as matched controls.
- Exact final endpoint 1,048,576 native transitions per fit, 64 rollout/train cycles, <=5,120 Adam calls per fit. Total6,291,456 fit transitions, <=30,720 Adam. Save initial/final pairs only:12 pairs. No outcome-selected checkpoint, early economic stopping, extra seed or 2M extension. One million matches earlier market budgets; it is not asserted sufficient for asymptotic convergence.
- Native ordinary sb3-contrib RecurrentPPO objectives and recurrent buffer, no entry weighting/masking or separate collection/optimization RNG intervention. Instrumentation wraps the installed train method without replacing its losses. CPU float32, one intra/inter-op thread; deterministic algorithms. Both arms share custom GRN+Time2Vec (dropout .2,attention off),60market+21account,128features, separate128actor/criticLSTM, two128heads, Discrete3;488676trainable parameters.
- Eight environments;2048steps;batch2048;10epochs;LR3e-5;gamma.999;GAE.95;clip.15;entropy.03;vf.5;maxgrad.5;targetKL.05;normalized advantages;Adam weight_decay1e-4,eps1e-8,betas(.9,.999). Native KL stopping may reduce Adam calls. No hyperparameter or device changes.
- Identical seed/rank/reset-ordinal sampler, random-start1024transition episodes, native truncation/termination/bootstrap. Common reset ordinals match exogenous starts; different termination counts and endogenous hidden/account states are permitted consequences. Initial saves/telemetry must not consume scientific RNG. Do not force actions or normalizers equal after learning diverges.
-81observations:60market,17account,four literal-zero risk fields; hardclip daily transform retained; market-only normalization clip5, account21unscaled; normalized training rewards clip10,epsilon1e-8; own frozen normalizer/raw rewards at evaluation.
- Costs/timing unchanged: native decision-close entry/exit, next-candle protection; balance10000, margin8%,leverage3,SL1.5/TP3 times max(ATR,.005price);trailing-freeze48,cooldown48,oneposition,partialfills0,entryshaping0,maker2bps/taker5bps,historicalfunding. Basefriction1 and stressfriction2 (spread/slippage only), shared corrected gap logic. No added double slippage charge.

## Data and evaluation

Only consumed version4.11 TRAIN and its pinned v113 transform. Fit[0,73133); score[73325,93061),[93253,112989),[113181,132937). Preserve192-row gaps. Registry/calendar checks apply before use; no VAL/TEST/September, collector or new data. These repeatedly consumed periods are development evidence.

Final evaluation only:6policies x3blocks x2costs x2modes=72unique policy streams. Fresh-load repeat all18deterministic base streams; six HOLD references (3blocks x2costs), total96evaluation passes. Fullblock lengths19735/19735/19755; maximum evaluation1,895,200transitions. Combined market work8,186,656transitions. One sampled path is not its expected value. Seed formula12390000+seed*100+block*10+cost*2+mode, same for ON/OFF; no equal endogenous-state claim. Repeat arrays/trades/summary exactly; do not count repeats as independent observations.

Save model/normalizer identities; native step counts/64update metrics/Adam count; reset schedules; pre-action entry and occupied decision counts; requested versus executed CLOSE; exits/ages; equity,balance,raw reward,funding,actions,probabilities and ledgers for evaluations. No full padded-rollout dumps or extra market inference. Saved checking uses literal cash/fees/funding/rewards/DD and frozen-runtime receipts; distinguish authenticated runtime assertions from independent model reload evidence.

## Fixed decision criteria

Apply in order; all absolute outcomes are reported even if an earlier gate fails.

1. Missing/invalid endpoints, identities, required passes, exact repeats or resource/work violation: INCOMPLETE_OR_INVALID. No automatic retry.
2. Each fit must have >=4096 pre-action flat-entry-eligible transitions AND >=4096 occupied pre-action transitions (regardless of action). These engineering support floors are not power calculations; failure is INSUFFICIENT_TRAINING_SUPPORT, without extending steps. Report actual executed closes separately; none is not fabricated as evidence of effective treatment.
3. Each of nine ON deterministic base streams must have >=30 trades; else INSUFFICIENT_EVALUATION_SUPPORT.
4. Relative gate for EACH seed: ON-minus-OFF net summed across three separately reset base/deterministic blocks exceeds summed arithmetic allowances; >=2/3blocks individually improve beyond paired allowance; ON DD <= OFF DD+.01 in every block. Allowance per stream .005*(1+2*trades+nonzero funding events), inherited from the earlier market comparison, not statistical uncertainty. All three seeds required; otherwise NO_CONSISTENT_CLOSE_IMPROVEMENT.
5. Absolute gate: all36ON policy streams net>allowance,>=30trades,DD<=.10 and full horizon. Relative-only pass is IMPROVEMENT_WITHOUT_PROFITABILITY. Both pass gives EXPLORATORY_DEVELOPMENT_CANDIDATE_REQUIRES_CONFIRMATION. No protected-data release or deployment follows automatically.

Liquidation/insolvency is an economic failure, not a missing stream to replace. Early termination retains its actual observations and is ineligible for absolute success. No posthoc gate changes, winner seed, parameter sweep or automatic follow-up. A negative result closes this exact matched capability hypothesis/budget, not all RL trading.

## Implementation and operational limits

Reuse reviewed native classes and existing library training. A small runner only: one serial controller, fresh processes per scientific job, one output directory, explicit job receipts and bounded artifacts. No new recovery/version chain or administrative stop/lease framework.

Finite scientific quotas above,4GiB newartifact cap,6GiBfree disk,6GiBhost physical/commit before job,3GiBongoinghost/4GiBworkerRSSprivate. Brief unavailable prelaunch memory may wait up to30minutes cumulatively with no job start; otherwise stop. Every5active runtimehours take20minutes cooling, carried between jobs. No arbitrary healthy-fit elapsed-time termination. Record actual startup/compute/save time and failed work. Preserve unrelated apps. Never retry or duplicate a running/failed job automatically.

Generated readiness max2048native transitions/64Adam attempts, no market policy probes: verify schema/arm behavior, pairedinitialization, native updater isolation, serialization and frozen own-normalizer reload, both-action endpoints and evaluation arithmetic. Reuse prior v178/v186 correctness; no repeated learning curve. Save the package configuration and relevant source/library hashes once. A saved-result verification is required on completion; no broader independent review is claimed unless it actually occurs.

Readiness success permits the user-approved launch. Failures preserve evidence and stop for diagnosis; no stealth quota extension or partial resume. Initial runtime estimate is provisional, based on earlier approximately1–2hours per1Mmarketfit plus evaluations; refine from completed updates. Requested follow-up checks use completion ETA+10minutes, not frequent polling.

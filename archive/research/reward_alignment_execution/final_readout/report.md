# Reward-alignment comparison — completed saved readout

Published 1 November 2026, Asia/Colombo; saved verification completed before publication. **COMPLETE; primary saved verification passed. Registered decision: NO_CONSISTENT_DISCOUNT_IMPROVEMENT.** No new independent reviewer or model replay is claimed or required by this protocol. The user ended the external audit dialogue; it is not an ongoing task.

[Verification receipt](verification.json), [full comparison](comparison.json), [all-stream table](streams.md), [original protocol](../../reward_alignment_design/protocol.md), [saved run result](../run_memory_fixed/result.json), [completion](../run_memory_fixed/completion.json), [verifier](../verify_completed.py).

## Answer to the registered question

Gamma1 did not improve the preregistered finite-mandate outcome consistently over gamma.999. Each of three seeds fails its relative gate: mean paired log-growth difference is negative, and only one of three blocks improves beyond the prospective margin. All paired drawdown allowances pass, so drawdown or insufficient support did not cause this negative classification.

Both arms used the same1024-bar terminal mandate, raw log-equity reward without return RMS, time-to-go state, native CUDA backend, architecture, economic rules and training budget. Only policy/critic/GAE gamma differs between arms. Effects of the shared finite-task/scaling changes versus the older continuing task cannot be identified by this comparison.

## Primary outcome, all seeds

Net figures sum57 separately initialized10000-USDT mandates per seed/arm (19mandates x3development blocks). They are NOT returns from one10000-USDT continuously compounded account. Log differences are averages per mandate, U minus D; bps here are10000 times log difference, not ordinary cash-return percentages.

|Seed|D gamma.999 net USDT|U gamma1 net USDT|U minus D USDT|Mean log difference, bps|Improved blocks|Relative gate|
|---|---:|---:|---:|---:|---:|---|
|42|-3342.93|-3637.04|-294.10|-5.230|1/3|Fail|
|43|-822.25|-1374.38|-552.13|-9.734|1/3|Fail|
|44|-3173.01|-3610.97|-437.96|-7.685|1/3|Fail|

Training eligible counts23916–24623 and occupied counts275572–279943 exceed the registered4096floors in every fit. Unique eligible timestamps13272–13720 are descriptive, not independent samples. All U deterministic/base streams exceed30trades. This is neither a missing-support result nor an always-WAIT policy. Passing those floors does not prove statistical power or training convergence.

## Absolute outcomes and costs

- D:35/36policy streams net-negative; U:36/36negative. Executed-price gross has the same sign counts. Gross equals net+fees+signed funding and already includes execution-price friction; adding recorded slippage back is not an attainable counterfactual.
- One D seed43/block2/base/deterministic stream has +47.773USDT across19separate mandates,33trades, mean log+.00024325 and worst mandate DD1.7383%. This is a disclosed exception, NOT a selected candidate: other blocks/modes/costs and the arm-wide result fail. No best-seed/window selection follows.
- All policy streams reach their fixed horizons. Worst mandate DD ranges up to5.4473% in D and6.3056% in U. These are repeatedly reset mandate drawdowns, NOT evidence of better continuous-account risk than historical studies.
- Fees, signed funding, per-trade executed gross, aggregate net, drawdowns and dense log rewards reconcile within the unchanged accounting tolerances. Those tolerances are not confidence intervals.

|Arm|Cost|Action mode|Trades|Summed net USDT|Fees USDT|Signed funding USDT|Executed gross USDT|
|---|---|---|---:|---:|---:|---:|---:|
|D|Base|Deterministic|1742|-7338.20|3839.04|22.62|-3476.54|
|U|Base|Deterministic|1789|-8622.39|3968.85|39.13|-4614.42|
|D|Base|Sampled|2389|-11818.96|5283.73|-8.16|-6543.39|
|U|Base|Sampled|2390|-11709.10|5289.04|18.60|-6401.46|
|D|Stress|Deterministic|1782|-15925.88|3961.85|13.99|-11950.04|
|U|Stress|Deterministic|1830|-19423.96|4095.03|49.96|-15278.97|
|D|Stress|Sampled|2409|-24406.40|5386.36|0.31|-19019.73|
|U|Stress|Sampled|2401|-22851.50|5363.13|1.13|-17487.23|

Each row pools171separately capitalized mandates across correlated seeds/blocks. Small sampled-mode pooled improvements do not override the fixed deterministic primary gate and do not show consistent seed/block superiority. Stress doubles spread/slippage, not maker/taker fees.

## Integrity, recovery and scope

- Six exact1048576-transition fits,64updates/5120Adam each;12initial/final model-normalizer pairs authenticated. Paired initial tensor digests and common reset-ordinal prefixes agree. No trained partial fit was resumed.
- All102jobs and3906hashed job artifacts checked;96evaluation passes comprise72unique policy streams,18exact reload repeats and6HOLD references. All1824mandate passes have saved accounting checks; all repeat ledgers and array values match exactly. HOLD net/trades are zero.
- Saved readout reproduced with the pinned pure verifier/aggregation functions extracted without importing model libraries. Separately written seed gates and update/optimizer/backend telemetry checks agree. Verification is primary, not an independent implementation or reviewer verdict.
-62manifest source files,5pinned runtime source files, parent pins, consumed TRAIN/transform byte identities and60old failed-attempt inventory entries passed. TRAIN bytes were hashed after registry authorization; no new market rows were decoded, no protected data accessed and no inference/fit performed.
- Frozen model/RMS, RNG preservation and full tensor equality retain authenticated runtime assertion/digest scope; saved verification does not claim a new independent tensor reload or market simulator reconstruction. Recorded funding allowances retain their original event-count provenance.
- All384optimizer observations used cuDNN disabled with CUDA retained. Per-fit observed private-memory peaks4.94–5.05GiB; none reproduced the old linear growth pattern.18,313saved resource observations satisfied the applicable host/disk floors. This establishes recovery success for these six fits, not a universal backend guarantee.
- New study transitions8159232; including prior failure charge8842240. NewAdam30720 plus retained upperbound3280 equals34000. Execution clock55546.708active seconds already includes4430.583carried seconds; cooling3600.002seconds; memorywait0. These are execution-accounting values, not a claim that later readout time is inside the stopped worker clock. Saved verifier took19.057seconds separately. Artifacts approximately130.44MiB at verification, below4GiB. No owned training/controller process remained when inspected.

Original run files, checkpoints, completion/status and negative historical findings remain untouched. In particular run/status.json keeps its original complete_pending_saved_verification bytes; this successor receipt and root status establish completion. Prior external-audit hypotheses were not patched into either arm.

## Decision

**Reject gamma1 promotion and close this exact comparison.** Do not extend it to2M, sweep gamma/lambda, combine speculative preprocessing/exit changes, or select the one positive stream. This result directly tests the chosen discount hypothesis under its defined task; it does not prove reward design is universally irrelevant or identify a primary market-loss bug.

Current profitable-model objective remains unmet. The next work is evidence triage, not another queued fit: a candidate must identify one genuinely untested mechanism and a decision that existing saved evidence cannot already answer. The proposed decision-value test from the external dialogue is already [complete/INSUFFICIENT_SUPPORT](../../decision_value_design/readout/report.md); do not repeat it. Trailing timing, CLOSE, frontend, entropy and dropout evidence retain their documented scopes. The direction-streak semantic issue is a separate correctness cleanup, not an established alpha remedy. No new market experiment is justified or started by this readout alone.

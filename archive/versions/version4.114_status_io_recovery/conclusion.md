# Daily EMA comparison: completed recovery and result

2026-10-14. Six fresh cells finished at exactly 262144 steps each. The unchanged registered decision is **INSUFFICIENT_SUPPORT**. Do not promote soft compression or start a larger training batch from this result. Independent final review is recorded separately in final_review.md/json; this conclusion does not substitute for that receipt.

## Primary evidence

Net is the sum of three independent development blocks starting at $10000 each, not a compounded return. DD is the maximum block drawdown. Sources: [readout](result_readout.json), [completion](run/completion.json), [unchanged protocol](../version4.113_daily_ema_comparison/protocol.md).

|Seed|Control net $|Soft net $|Soft minus control $|Control trades/block|Soft trades/block|Control / soft max DD|
|---|---:|---:|---:|---|---|---|
|42|-1628.49|-208.55|+1419.94|119,72,75|10,5,12|7.84% / 1.57%|
|43|0.00|0.00|0.00|0,0,0|0,0,0|0.00% / 0.00%|
|44|-167.33|+26.94|+194.26|21,17,17|26,16,19|3.29% / 2.62%|

Every soft seed/block fails the registered minimum of 30 closed trades. Seed-level relative improvement checks pass for 42 and 44, fail for 43; the all-seed improvement and stronger development gates remain false. Seed42 takes far fewer trades (266 to 27); seed44 takes slightly more (55 to 61). Therefore reduced trading is not a sufficient explanation for both relative improvements. Seed44 soft block nets are +234.83, -262.02, +54.12; its pooled deterministic net becomes -75.52 under stress costs. A single small positive pooled base result is not consistent profitability. Seed43 HOLD is inactivity.

## Secondary economics and costs

|Seed|Control sampled base $|Soft sampled base $|Control sampled stress $|Soft sampled stress $|
|---|---:|---:|---:|---:|
|42|-4461.53|-4252.40|-6587.85|-6320.64|
|43|-4781.70|-4782.86|-7393.11|-7506.66|
|44|-4530.09|-4530.09|-7271.44|-7271.44|

All 36 individual sampled streams lose money. Equal rounded/pooled seed44 results do not mean every saved action/reward/equity array is identical. Fees, funding and reported crossing/slippage sums are retained per cell/cost/mode in result_readout.json and checked against saved ledgers. Native gross already incorporates execution crossing; adding slippage back would not establish a valid zero-cost counterfactual. Different policy/cost trajectories are not pure fee attribution. HOLD references have zero net and zero trades.

## What this intervention established

Final frozen-normalizer daily EMA distinct counts across fit/block1/block2/block3 increase from control 320/39/84/93 to soft 762/207/206/207, with zero target normalized-boundary saturation. The coordinator verified saved reports; the reviewer independently recomputed these diagnostics from the saved transform and final normalizers. Other 59 market RMS coordinates match within each seed pair. The representation change reaches the policy input and preserves more standardized EMA variation. Final-normalizer diagnostics are retrospective, not a reconstruction of every training-time input.

This is not evidence that daily clipping was the primary cause of historical PPO losses. The soft mapping changes the whole channel, including values inside the old bounds, and downstream shared normalization/network responses are part of the intervention. No lossless raw-gap ordering or causal feature importance claim follows. The current full policy still fails the economic gate.

All three fresh controls reproduce v4.109 final tensor hashes and stream summaries exactly. Thus the earlier daily ON/OFF comparison remains valid; removing the whole daily family was not a supported repair. See [109 conclusion](../version4.109_daily_ppo_comparison/conclusion.md) and [110 representation audit](../version4.110_daily_representation_audit/conclusion.md). No generic entropy, reward arithmetic, optimizer or architecture sweep is reopened by these results.

## Integrity, recovery and limits

Coordinator and independent verifier checked 478 completion file hashes, 96 checkpoint model/normalizer pairs, 72 full-horizon streams, six exact endpoints, original 30 source pins, nine recovery pins, transform and guarded TRAIN hash, and all 89 original failed-attempt inventory entries. Reviewer additionally checked actual initial tensors, checkpoint tensor hashes and regenerated paired reset schedules. Sources: readout_verify.py, final_review_verify.py, final_review_verification.json. No new fit or policy-forward replay was performed during this readout; saved reload/replay assertions are evidence from the original runner, not a newly independent execution reconstruction.

Successful attempt active time was 13982.761 seconds; with the failed attempt's 1315.625 seconds, combined active time was 15298.386 seconds (4h14m58s). Combined fit artifact bytes 671766405 are below 4GiB. No five-hour cooling break was due. The training PID exited and stderr is empty. Original v4.113 artifacts and pinned sources remain untouched. The Windows reporting I/O fix concerns run reliability, not historical negative economics.

The coordinator's first readout used an unnecessarily strict 1e-8 tolerance for sums of serialized float32 cost terms. Preserved failure log records this verifier-only issue. Maximum fee and slippage differences were approximately 7.15e-7 and 1.43e-6; reusing the already registered accounting allowance resolves it. No economic threshold, saved result or training code was changed.

Only consumed TRAIN chronological development blocks were scored. Three seeds and this bounded budget do not establish out-of-sample profitability or a universal failure at every training budget. Reserved TEST/September, collector and live orders remain untouched.

## Single next decision

See [next decision](next_decision.md). Proposed, not started: a bounded no-fit entry-decision diagnostic on these six frozen policies. It must reuse existing ledgers first and capture missing eligible-state probabilities only where needed, reproducing saved traces before interpreting them. It asks whether the new soft/control difference is mostly entry suppression or a change in state-conditioned decision margins; it does not assume entropy or architecture is causal. No new market fit, feature change or 2M extension is authorized by this conclusion.

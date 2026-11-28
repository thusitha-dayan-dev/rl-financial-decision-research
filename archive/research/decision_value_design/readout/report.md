# Completed finite-class objective comparison

The user explicitly approved execution. The one bounded run completed, exit code0, with primary saved verification passing. **Registered decision: INSUFFICIENT_SUPPORT. No candidate promoted.** [Result](../work/result.json), [completion](../work/completion.json), [saved verification](../work/saved_verification.json), [readout checks](verification.json), [unchanged protocol](../protocol.md).

## What happened

All twelve real/shuffled MSE/VALUE policies were selected across three folds. Six scans evaluated165,062 partition score pairs, below172,806. Real and shuffled arms have identical candidate-grid hashes within each fold. Their candidate counts per scan are27,457 /27,521 /27,553. Saved initial/current source/data/normalizer/label identities passed launch and final verification. No PPO training, old model loading, extra seed or second market scan.

| Outer development fold | Opportunities | MSE trades | VALUE trades | MSE net | VALUE net |
|---|---:|---:|---:|---:|---:|
|1|4,981|0|0|0|0|
|2|4,981|0|0|0|0|
|3|4,986|0|0|0|0|

Net is summed fixed-reference-notional bps, not account return. Results are zero at BOTH fixed crossing costs because the policies always choose WAIT. Both shuffled-policy controls also always WAIT. Zero PnL from zero participation is not profitability. All support floors fail, and the positive-net/improvement/robustness criteria do not pass. The prescribed classification is retained; it is not replaced by a different gate after observation.

The stronger within-class observation is that every real VALUE winner has **fit objective0**, selecting the no-split rule under the fixed tie ordering. In the registered exhaustive grid search, no partition achieved a strictly positive total fit decision value. Because each leaf can choose WAIT, this means no admissible grid leaf had a positive average stress-net action value under this finite class and sample. This is a property of the executed enumeration, supported by its bounds/grid receipts and generated correctness tests; the final verifier checked selected rules, not a second independent enumeration.

| Fold | VALUE fit LONG mean (bps) | VALUE fit SHORT mean (bps) | VALUE action | MSE selected leaf actions |
|---|---:|---:|---|---|
|1|-18.1331|-21.8712|WAIT|WAIT / WAIT|
|2|-18.5102|-21.4933|WAIT|WAIT / WAIT|
|3|-19.0973|-20.9050|WAIT|WAIT / WAIT|

MSE selected different feature partitions, but both learned leaf means remained nonpositive. VALUE therefore did not produce a different active trading policy. The comparison cannot establish an advantage or disadvantage of objective alignment for active market decisions. It does establish that this exact finite class/one-hour/stress-target recipe supplies no eligible trading candidate even before testing transfer.

Fit targets contain5bps taker plus5bps crossing per leg and historical funding. This is approximately20bps roundtrip before price effects/funding. Decisions were deliberately trained at stress costs and evaluated unchanged at both costs; the result does NOT say no positive leaf exists if separately optimized at the lower cost. No lower-cost reoptimization is authorized by this outcome.

## Meaning relative to prior research

The current [PPO CLOSE result](../../ppo_close_comparison/final_readout/report.md) remains negative, and [v186 synthetic cue learning](../../../versions/version4.186_resource_admission_recovery/report.md) remains successful within its fixture. This diagnostic adds a small, optimizer-free negative boundary: a one-split grid policy did not discover a positive fitted mean action at the registered stress target. It does not diagnose the entire original PPO loss, prove all market information absent, or test richer interactions, other horizons, adaptive trading or real exchange execution.

Do not conclude “transfer alone caused this result”: there was already no active VALUE rule in fitted data. Equally, do not label zero actions a policy-gradient collapse: this task has no policy gradient and WAIT is the exact empirical optimum within the evaluated class. The earlier negative tree/neural transfer evidence is not invalidated by this different limitation.

No universal economic impossibility conclusion follows. The rule class is restricted to one threshold on one of1,920 lagged features, with15 fixed quantiles and64-row leaves. There may be useful patterns outside it; this result provides no evidence selecting which extension to try.

## Completion and verification

Start receipt:2026-10-28 23:00:49 Asia/Colombo. Final recorded active time24.18seconds includes carried no-fit preparation/revalidation; no cooling was due. Saved work footprint16,268,515bytes, below256MiB. Exit code0 and process inspection after verification found no Python comparison worker remaining. No monitor or automation was needed for this short run.

Primary saved verification passed twice: the runner's required final verification and the explicit read-only `verify` command. Checks cover input/source/runtime and completed output hashes, selected-rule action replay on all saved stages, rowwise fit-objective/leaf-mean reconciliation, both-cost saved components, fixed control actions, all2,000 bootstrap draws and exact result reclassification. The second verify leaves completed artifacts unchanged. Separate inventory checks reconciled all twelve selections, scan counts, common candidate grids, zero actions/net and storage. This is not an independent reviewer verdict or a second global optimum search.

Prepared labels inherited294,172 scalar cash checks from preflight; those were not needlessly repeated. No protected TEST/September/VAL payload, collector, live orders or production changes. Old artifacts and failed gates preserved.

## Decision and stop boundary

**Close this exact objective/class/horizon comparison.** There is no support for promoting its policy, extending its runtime, relaxing its trade count, lowering fees, choosing a new horizon or increasing tree depth automatically. The meaningful next scientific prerequisite is a materially distinct, economically motivated information/strategy hypothesis with available evidence—not another nearby setting of this test. No such new study is selected or launched by this result.

The user's execution request is complete. Root status and the [ledger](../progress.md) record the same closed result. Prior documentation bytes are retained in [baseline_mapping.json](baseline_mapping.json). The potentially profitable-model objective remains unresolved.

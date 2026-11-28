# Matched economic PPO representation comparison

Registered result: **SHARED_OR_MIXED_LEARNING_DIFFICULTY**. Both family gates fail under the unchanged v128 criteria; null and reference controls pass. This is not evidence that neither representation learned anything, and does not establish absence of market information. Independent final verification is recorded separately in final_review.json; completion is not claimed until that receipt is saved and verified.

## What completed

All12 original fits ended at262144transitions after16updates, with24initial/final policy-normalizer pairs. The approved no-refit recovery completed the70missing evaluations and60action replays. Combined evidence contains84evaluation passes, including24exact final reload repeats. The completion manifest covers901files. Saved arithmetic, original pair files, source/runtime identity, training topology, paired initialization digests, ordinal market RMS/path identities and native sampler prefixes verify. Actual24pair tensor reload checks are in pinned reload_readiness.json; independent final review distinguishes those checks from its own saved-file computations. No additional training occurred.

The original interruption was a serialization-sensitive normalizer identity check. Canonical float64 array allocation restores the original expected digest without changing numeric bytes or saved files. This verifier repair did not change PPO, policies, observations, economics, rewards, seeds, steps, evaluation paths or success thresholds. Original v130run and v131incident remain preserved.

## Fixed signal results

Mean net is synthetic account units per completed256-step episode, averaged over32episodes with10000initial equity. DD is maximum individual-episode drawdown, not a compounded portfolio. Deterministic and sampled modes use the original fixed paths; one sampled trajectory per stream is not a population estimate.

|Family|Seed|Deterministic mean net|Sampled mean net|Deterministic DD|Sampled DD|Trades det/sample|
|---|---:|---:|---:|---:|---:|---:|
|Custom|42|98.21|-32.80|1.2485%|1.6582%|86/79|
|Custom|43|0.00|-28.26|0.0000%|1.2425%|0/62|
|Custom|44|130.41|-3.05|0.4848%|1.6611%|67/75|
|Simple|42|70.72|46.96|1.3095%|1.3059%|107/93|
|Simple|43|115.22|76.90|1.2396%|1.3148%|92/97|
|Simple|44|73.68|36.51|1.3088%|1.3066%|113/93|

Simple passes positive mean net, rule-capture and trade support in all6signal streams, but all6exceed the1%maximum drawdown gate. Custom42deterministic fails drawdown; custom43deterministic is all-HOLD and fails net/capture/support; custom44deterministic passes its mode-specific criteria. All3custom sampled streams fail net, capture and drawdown. The family gate requires both modes and all3seeds, so neither passes. Do not relax the drawdown gate or remove sampled mode after seeing results.

The visible-rule signal mean nets are132.43/148.04/139.26 for seeds42/43/44. Simple sampled capture is35.46%/51.95%/26.22%, above the25%threshold. Custom sampled capture remains negative. Relative simple-minus-custom capture differs by mode and seed: deterministic[-.2075,.7783,-.4073], sampled[.6023,.7103,.2841]. It does not satisfy the preregistered all-six simple superiority criterion, and simple itself fails the full family gate. No architecture replacement follows.

Costs do not explain all custom sampled losses: seed42/43already have negative gross mean PnL(-27.20/-23.91 before recorded fees/funding), while seed44gross+1.95 becomes net-3.05 after about5.01fees and negligible signed funding. Embedded slippage is already in fills and gross; these are not frictionless counterfactuals. Simple remains positive after fees/funding in all6signal streams. Full costs/turnover remain in run/result.json and saved_verification.json; no cost removal or threshold change was performed.

## What learning evidence means

Initial-to-final means improve across the24unique policy streams (including null streams), but improvement alone is not robust economic learning. Simple consistently earns positive signal means while custom has weak sampled behavior and seed-dependent deterministic behavior. Thus the current custom architecture is not a necessary barrier to learning the deterministic cue in every seed, but neither package solves the registered economic task reliably at this budget.

Saved entry telemetry provides a specific descriptive weakness: simple makes25–50entries on61–68NONE-cue opportunities per signal stream, even though these opportunities call for abstention. Those observed trades lose about1045–2086synthetic units in total across32episodes. Simple deterministic directional-entry errors are zero; sampled directional errors are1/1/4. Custom sampled makes28–40NONE entries and8–19wrong-direction entries. These are observed groups, not matched endogenous states or a counterfactual claim that removing trades would produce the same later account path. Aggregate grouping does not identify every worst drawdown event.

Sources: run/result.json, saved_verification.json (per-mode exact failed gates, costs and funding), saved_breakdown.json (original trace/ledger-bound cue groups), saved_verify.py and saved_breakdown.py. No new inference or action replay was added for these tables.

## Continuity and next decision

The genuinely new result is the matched custom/simple representation contrast with common81input/128recurrent geometry and the current PPO recipe on the existing economic fixture. Earlier v77immediate-cue and v96supervised transfer studies did not answer it. The result does not prove the custom extractor is the primary cause of historical BTC losses, nor that deeper networks or more steps will solve them.

Do not repeat earlier findings as new work: v87already showed an entry-only actor intervention improving the flat economic fixture but failing the full risk gate; v91closed the tested entropy branch; v78already explored readable cue versus policy mapping. Their configurations differ from this comparison, so they are supporting context, not matched numerical controls. v126negative market apparent-fit/later outcomes remain unchanged. Full market training, simple-architecture promotion, risk-threshold relaxation and another entropy/hyperparameter sweep are not justified.

Close this registered representation comparison. At most, propose one design-only decision synthesis mapping this evidence to v78/v87/v91 and the intended deployment decision/risk objective, with a strict reject-if-redundant condition before any new intervention is selected. No follow-up experiment is authorized by this closure. See next_decision.md. Profitability in Binance BTCUSDT Futures remains unestablished.

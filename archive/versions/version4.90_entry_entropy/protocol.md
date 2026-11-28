# Conditional entropy comparison after entry-surrogate correction

2026-10-12 authorized next bounded comparison. v488 original drawdown attribution
and v489 original probability replay identify repeated NONE trades, mostly
sampled against a HOLD argmax, with substantial directional probability mass.
This motivates testing entropy pressure; it does not establish it as the cause.

One change relative to frozen v487: ent_coef0.03 ->0.0. Keep the EXACT pinned
EntryActorPPO, all-valid advantage normalization/actor denominator, critic,
optimizer, clipping, gamma/GAE, architecture, reward, execution, costs and paths.
Six fresh65536step cells signal/null x seeds42/43/44. Same initial weights and
zero arrays,1024entry opportunities, endpoints, final/reload/matched evaluations.
No threshold sweep, extra seeds, checkpoint selection or budget extension.

Reuse v487 only after12exact baseline replay streams. Compare matched streams
to v487 matched streams, never v484 policy outputs as the conditional baseline.
Original v483 economic gates/reference roots unchanged: all signal positive in
both modes, >=50%det/25%sampled rule capture, >=32trades, DD<=1%; null<=0.
Preserve failures and use all6cells. Secondary per-seed descriptive interaction:
(v490-v487)-(v485-v483), same metric/mode/seed/arm. Verify initial/path pairs
across all four arms; only this fourth arm is newly trained. No population
causal significance or market profitability inferred from three synthetic seeds.

Six final model/normalizer pairs,12zero matches,12baseline replays,12reload
streams,12matched diagnostics,48saved-ledger causal replays. Retain entry support
and Adam telemetry/checkpoint recipe flags. Independent pre-run/source and
post-run saved numeric review mandatory, including conditional and interaction
deltas. All old sources/artifacts pinned, protected test/September untouched.

7200active-second cap including final independent audit; no automatic resume,
overwrite or2Mbatch. Existing5h/20min cooling threshold cannot be reached. No
collector restart, production edits, market data or live trading. Scheduled
follow-up at observed remaining ETA+10minutes; quiet if state is unchanged.

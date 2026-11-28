# Fixed warmup and linear entropy decay

User approved this bounded schedule comparison after v490 on2026-10-12.
First32768of65536steps: ent_coef0.03. Then linearly decrease to0 at65536.
At each PPO train() call use the completed rollout's absolute num_timesteps,
not epoch count, rollout start or learn() progress fraction. Four envs x128steps
means128updates: updates1-64 use0.03, update65 uses0.02953125, update128 uses0.
Each update retains that coefficient for all its epochs/minibatches. Freshfits
only; refuse out-of-budget, duplicate or non512step endpoints in scheduleclass.
Schedule designed before any new fit output; do not adapt/extend/sweep.

Everything else is pinned v487EntryActorPPO: entry-only surrogate/all-valid
denominator and advantage normalization, entropy ALL valid rows, critic, LR,
network, reward, costs, paths, budget and unchanged economic gate. Six65536step
fits signal/null x42/43/44. Primary comparison v487constant0.03; secondary v490
constant0, with paired weights/training paths checked. No factorial-interaction
claim is needed for this schedule. Reuse historical verified evidence.

Validate initial weights and12zero arrays,12exactv487baseline replays,6final
model/normalizer pairs,12final reload streams,12matched diagnostics withv487
matchedbaseline,48saved causal ledger replays. Record all128step/coefficient
entries and checkpoint schedule definition, check each against literal protocol.
Base policy may load for inference only. Continuation outside this fixed fresh
run is unsupported; do not use model.load()+learn() as an unregistered extension.

Gate unchanged: all3signal seeds positive bothmodes, rulecapture>=50%det/25%samp,
>=32trades, DD<=1%, nullmean<=0. Include all failures, noconstantHOLDpromotion.
Use current recipe0.03 initial coefficient, saved final coefficient0 with explicit
schedule metadata; verify all other checkpoint hyperparameters unchanged.

TDD boundary tests + constant-coefficient installed-parent parity, persistence,
independent pre-run review and saved-numeric audit required.7200active-second
combinedcap; no automaticresume/overwrite, no2Mbatch, productionedits, protected
test/September access, marketrows, collectorrestart or liveorders.5h/20mincooling
threshold unreachable. Schedule follow-up ETA+10. This is one final registered
entropy-schedule hypothesis, not permission for an open-ended entropy sweep;
if it fails consolidate the branch and reconsider learning design. Synthetic
success alone does not establish BTCprofitability.

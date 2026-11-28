# Registered production-shaped learning control

Question: can the fixed flat recurrent PPO recipe learn a known synthetic cue
with the v4.82 next-open adapter, production protective exits, marked equity,
funding and48bar cooldown? This is not a same-close/next-open causal comparison
or real-market edge test. No production sources/old artifacts/market files changed.
Generated parquet is the only dataset input. Inherited pin verification reads
old source/model artifact bytes for hashes, not old policy inference or market
rows; freshly generated unit-test models may be reloaded for reproducibility.

Fixture:256transitions, four64bar blocks. New entry requests permitted only at
block phase0 and parent eligibility; unmasked HOLD/LONG/SHORT remain on every
step. This externally specified synthetic opportunity clock is deliberately
retained, not claimed as a causal BTC entry rule. Rule enters only when visible
phase0 cue is LONG or SHORT. NONE permits entry too, so the gate never uses truth.
No forced exit added. Each block's independent hidden class has probabilities
NONE.5/LONG.25/SHORT.25. At transition reaching phase4, a directional class
produces a single4%bar (open previous close, close endpoint, high/low endpoints).
NONE produces a high+2%/low-2%bar returning to the same close. Other bars are flat.
ATR held at1%block-start price throughout that block. With1.5ATR stop/3ATR target,
correct direction reaches TP; wrong direction or NONE reaches SL. No invented
future rate/label enters inputs; perfect known cue is explicitly the positive
control target, not a realistically computed market feature.

Signal cue is block class; null cue is independently drawn with same distribution.
Both arms draw all hidden/null/noise RNG values identically before actions. Noise
53features N(0,.1),3cue one-hot magnitude2,4block/episode sine/cosine phase fields:
60market+17inherited account fields. Cue is visible only at decision phase0.
Same episode seed/number defines OHLC/ATR/funding/noise path independently of
action RNG and any environment reset draws. Exogenous schedule advances one
episode per true256step termination. Starting cash10000, size8%, leverage3,
maker2/taker5bps, spread.0002+ATR*.05, slip.0005with inherited gap/stop factors,
full fills, shaping0, historical funding +.0001 at phase2, mark=reached close.
SL/TP1.5/3,48bar trailing freeze/cooldown, next-open execution. Finite known
episode horizon remains; this is not the final live-state contract.

Reference gate before fitting: on every declared stream signal rule mean net>0,
win rate>.9 and at least32trades; null rule mean<=0; HOLD exact0. Stop as harness
inconclusive if any gate fails; do not search seeds/change probabilities afterward.
Report eligible opportunities, blocked clock/occupied/cooldown requests, executions,
gross/fees/funding/net, trades, direction counts, win rate and peak drawdown.

Six fresh flat policies signal/null x42/43/44. Exactly65536steps each,393216total;
fourenv,128steps/env,batch128,epochs4,LR3e-5,gamma.999,GAElambda.95,clip.15,
entropy.03,vf.5,maxgrad.5,targetKL.05,Adam decay1e-4. CPU1thread, flat recurrent
128LSTM and128/128policy/value MLP inherited from the pinned v4.77 recipe.
Train seed seed*100; explicit per-env episode sequence. No larger custom network
or additional budget is selected in this run. Total opportunity count per fit
1024versus4096in v4.80 is disclosed; totalsteps are not equal useful decisions.

Each evaluation stream:8env x1024steps =32episodes =128clock opportunities.
Deterministic root83,100,000+seed*100, sampled83,200,000+seed*100; sampling RNG
root+7919. Signal/null/rule paths matched within stream. Separate deterministic/
sampled path sets are not a sampling-effect estimate. Frozen RMS, raw rewards,
RNG restored around evaluation. Zero and final only; no checkpoint selection.

Final gate each signal seed: positive mean net in both, >=50%det and>=25%sampled
signal-rule capture, >=32trades each, max episode drawdown<=1%. All3seeds pass
and every trained null mean<=0 required. Otherwise report failure/inconclusive,
never tune thresholds. Gates are synthetic engineering checks, not inference
about market profitability. Compare to own initial policy/reference, not v4.80
as a one-variable comparison because production semantics/opportunity counts differ.

Two active hours include references, training, evaluations, reload, ledger replay
and independent numeric checks; no automatic budget extension.5h/20min cooling
retained but not reached within cap. Source/runtime and adapter evidence pinned.
Save6model/normalizer pairs, exact endpoints, requested/effective action ledgers,
initial weights/path hashes, rule/zero/final metrics. Reload final pairs and
reproduce arrays/metrics exactly. Causal action replay in fresh generated envs
must match saved traces for42reference/zero/finalstreams. Independent savedledger
review covers economic identities/gate and states its limits. Never overwrite or
restart incomplete run without an explicit recovery protocol. No2M/market run.

Decision: pass justifies a separately specified custom-architecture comparison
on this frozen fixture; failure narrows the unresolved learning-design question
to the new sparse production-shaped task, not real feature edge. Record failures
and stop this recipe rather than automatically lengthening or adding layers.

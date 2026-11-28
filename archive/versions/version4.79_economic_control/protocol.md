# Sparse delayed economic learning control

User-approved question: can the passed flat recurrent PPO recipe use a known
causal opportunity with HOLD/OPEN_LONG/OPEN_SHORT, sparse opportunities, delayed
outcomes and costs? Preserve all3 actions. Action-space simplification is a
possible later diagnosis, not a simultaneous change.

This is an isolated synthetic economic fixture, not a reproduction or validation
of CryptoTradingEnv. No market files, protected outcomes or collector. No
production source/settings changes. Maker2bps/taker5bps are user-reported rates,
not fetched account data. Baseline market entry/exit both incur taker5bps;
maker2bps is covered by ledger unit tests only, with no claimed maker fills.
Adverse deterministic slippage1bp each side, zero additional spread. One
position, fixed1000USDT entry notional,10000USDT starting balance, no leverage,
no discretionary close/reversal, forced exit4transitions after entry. All
non-HOLD actions while occupied are ignored and counted, not action-masked.
All flat-step LONG/SHORT entries are accepted, including unprofitable times.

Episodes128 steps,8blocks of16. Eachblock independently has an opportunity
with probability.5 and direction uniform+1/-1. Midprice starts100 and jumps
40bps in that direction only on the transition reaching phase4 of a signal
block. It is flat otherwise. At phase0 a visible categorical cue is NONE/LONG/
SHORT. Signal observes true opportunity/direction; null observes an independent
cue with the identical distribution. Subsequent steps show NONE. Current cues
precede the jump; future truth is never supplied to policy observations or
training info. Price paths/observation nuisance streams match between arms for
the same seed, but action-dependent account state need not match.

Raw77-vector: first3one-hot cue amplitude2;3:56 IID N(0,.1);56:60 sine/cosine
of block/episode phase. Account17values include cash/initial, equity/initial,
positiondirection, age/4 and remainingepisode/128; others0. No future price,
hidden null label, or simulated cumulative PnL target in market features.
Funding+1bp at transitions reaching phase2, paid by longs/received by shorts,
on signed marked notional carried from the interval start. Entry quantity is
1000/midprice; adverse execution prices determine fee notional and realized PnL.
Reward log(equity_after/equity_before) includes entryfee, MTM, funding and exit
costs, without shaping or lookahead. Allsteps share one ledger. Positionends
after4steps or trueepisodeend; settlednet=gross-fees-funding. A synthetic
samplingcutoff (unitfixture only) truncates without forcedsettlement and retains
equity/position for bootstrap; normal training uses only true128step endings.

Before fitting, literal ledger tests cover long/short, slippage, taker/maker,
funding signs, delayed entry cost versus payoff, trueend versus truncation,
ignored occupiedactions, no-trade zero and rawreward telescoping. Rule reference
acts once at phase0 according to visiblecue; null rule is not given true labels.
Signalrule must earn positivenet and >90%winningtrades; no-trade exactly0;
nullrule aggregate nonpositive in each registered evaluation set. Failure of
ledger/reference/data checks invalidates the harness, not PPO.

Training: fresh flat recurrent policies only, signal/null x seeds42/43/44.
Same v4.77 flat architecture and hyperparameters:4env,128steps/env,batch128,
epochs4,LR3e-5,gamma.999,lambda.95,clip.15,entropy.03,vf.5,maxgrad.5,
targetKL.05,Adamweightdecay1e-4. MarketVecNormalize clips market5, preserves
accountslice, normalizes rewards during fitting; evaluation freezes allRMS
and uses raw rewards. Exactly65,536transitions each,393,216total. CPU1thread.
No steps/LR/layers/cost/threshold sweeps or selected checkpoints. Save each
finalmodel/normalizer pair plus zero/final evaluation and optimizerstepcount.

Evaluate deterministic and sampled policies on separate32episode sets
(8env x512transitions=4096/stream), independent of training. Seed ranges
79,100,000+seed*100 (det),79,200,000+seed*100(sampled), training seed*100.
Each reset progresses its environment RNG; episode sequences are shared among
models/rules within stream. Independent policy sampling RNG offset7919.
Evaluate signalrule, nullrule and no-trade before training, save complete
pertransition ledgers and episode summaries. Model checkpoints use same sets;
this is a registered engineering gate, not independent market confirmation.

Signal per-seed final gate: mean net positive in both streams; deterministic
mean net>=50%signalrule, sampled>=25%signalrule; max within-episode equity
drawdown<=1% in both; >=32closedtrades across each32episode set. All3seeds
required. Nulltrained per-seed mean net must be nonpositive in both streams;
a violation makes the control inconclusive, not evidence of marketedge. Do
not interpret positive syntheticreturn as a profitable tradingmodel.

Report net/gross/fees/funding, equity drawdown, closedtrades, directionalcounts,
profitabletrades, ignoredactions and no-entrytimesteps. Compare reference capture
and seedwise outcomes. Verify ledger arithmetic, action/state alignment,
observation schemas, source/runtime hashes, exact steps and matched exogenous
episodepaths. Numerically reload finalpairs and reproduce savedarrays before
completion, keeping original models unchanged. RNG restored around evaluation.

Two active hours including references, training, evaluation, finalreload and
numeric verification; checks at vectorsteps/optimizerupdate/file boundaries,
single declared operation overshoot. No budgetextension/resumeguess/overwrite.
Below5h cooling interval; retain existing5h/20min policy for later longer runs.
CLIverify hashes/metadata only; any independent savedledger arithmetic is timed
separately and added to the same7200s budget. Oninterrupt preserve completed
cells and incomplete status; no partialrun passes.

Decision: if flat learns known aftercostedge with controls valid, proceed to
a separatelyspecified bridge for production execution/data semantics. If it
fails, do not conclude realmarketfeatures lackedge; timing/direction, delayed
credit, rewardscale and redundantoccupiedactions remain plausible. Any simpler
action or immediate-versus-delay comparison needs one-variable registration.

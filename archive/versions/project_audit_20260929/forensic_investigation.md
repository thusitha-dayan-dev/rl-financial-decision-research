# BTC reinforcement-learning forensic investigation

Date: 2026-09-29. Audited production revision: `320a2fa49b5e8526b56c15ccb5640dcd48824d79`. This report follows the requested 22-section structure and incorporates the earlier audit, new independent ledgers, a complete instrumented policy replay, and the now-completed dropout comparison.

## 1. Executive diagnosis

**The negative result is a reproducible financial loss under the current simulator, not merely a misleading optimizer-loss sign.** The exact final v4.7 policy turns $10,000 into **$7,659.97**, a **-23.4003%** return. Replaying all **43,186 validation transitions** independently reproduces the saved equity path within **$1.82e-12**, with unchanged model weights and normalization statistics. Every actual observation has the declared float32, 76-element shape and is inside its observation space.

The numerical financial mechanism is established: the observed trades generate approximately **+$245.64 before execution costs**, then pay **$805.90 fees, $1,406.97 slippage and $372.80 spread**, leaving **-$2,340.03**. That identity does not establish why the learned choices have such a small gross edge. Confirmed account-state distribution and episode/continuation mismatches remain relevant; their contributions cannot honestly be converted into dollars without controlled retraining.

Independent synthetic testing passed **38 cases / 953 numerical assertions**, including all required long/short/hold/same-price paths. Existing regression tests also passed **35/35**. No tested sign inversion, duplicated ordinary fee, hidden recurrent reset, swapped action label, incompatible saved normalizer, or active future-candle leak explains the loss.

Two causal interventions are now available. Removing the false-gap surcharge improves the frozen final result by only **$14.73**, to **-23.2530%**. A fresh same-seed 2M-step run changing only dropout from .2 to zero finishes at **-27.7082%**, **4.3079 percentage points worse** than baseline. Neither intervention restored profitability. The dropout experiment has one seed and is not a universal estimate of dropout's effect.

Coverage includes all current root modules, both experiment scripts, four historical scratch scripts, an empty notebook checkpoint, tests/diagnostics, **31 version documents, 32 historical logs containing 5,657 metric tables**, current TensorBoard scalars, checkpoint pairs and **458 raw ZIP files / 1,136,758 rows** through the validation cutoff. Historical scripts were inspected rather than executed under incompatible current code. Historical immutable source snapshots and original per-step training trajectories do not exist for every version. Held-out test returns were deliberately not consumed during diagnosis.

Evidence index: [source inventory](D:/Project/Final-ml/versions/project_audit_20260929/forensic/source_inventory.json), [complete policy trace](D:/Project/Final-ml/versions/project_audit_20260929/forensic/policy_trace.csv), [trace verification](D:/Project/Final-ml/versions/project_audit_20260929/forensic/policy_trace_evidence.json), [summary figure](D:/Project/Final-ml/versions/project_audit_20260929/forensic/forensic_summary.png), [completed comparison](D:/Project/Final-ml/versions/version4.8_dropout_comparison/comparison.md).

## 2. Critical bugs

**No confirmed critical accounting or recurrent-evaluation defect was found on the tested active path.** This is scoped evidence, not certification of every parameter combination or every future dataset.

Remaining important defects/contract problems are:

| Finding | Category | Severity | What is confirmed |
|---|---|---|---|
| Artificial episode cutoff settles holdings, then PPO bootstraps continuation | Episode/objective contract | HIGH | Different terminal state from an uninterrupted trajectory; economic impact unisolated |
| Short-episode account statistics applied to a full continuous validation account | Observation/train-eval design mismatch | HIGH | Large clipping and states outside training support |
| Dropout active only during PPO likelihood recomputation | Optimization implementation mismatch | MEDIUM | Ratios differ without weight changes; removal did not cure this seed |
| Flat-price trailing-stop exit classified as a gap and overcharged | Execution bug | LOW measured impact | Synthetic reproduction and $14.73 full-replay benefit |
| Noninteger/string/bool actions coerced before validation | Input-validation bug | LOW | 1.5, '1', True become long; current policy emits valid integers |
| OHLC relationship validation incomplete in environment constructor | Latent input-validation bug | LOW for this dataset | Invalid high/low relationships can enter a synthetic fixture; actual retained data passes |
| End-of-candle exposure omits exit intervals; risk log names mislead | Reporting defects | LOW | Does not change cash P&L |

The small measured execution defect must not be presented as a $2,340 explanation. Exact code regions, mechanisms and minimal corrections are in section 17.

## 3. High-impact design problems

**Sparse effective decisions.** With one open position and 48-bar cooldown, all three actions are equivalent during most steps. The complete deterministic final evaluation has **5,617 eligible states / 43,186**, so **86.99%** of requested actions cannot change exposure. The separate stochastic frozen training-data probe has **170 / 8,192 = 2.075%** eligible states. Different action modes/paths explain the different percentages.

In eight frozen 512-step diagnostic windows, blocked-state actor-gradient norms were **3.68–20.55×** eligible-state contributions. The expected local policy gradient at genuinely equivalent actions is zero, but finite-sample gradients add noise. This proves neither systematic harmful direction nor actor disconnection. Critic learning and recurrent state updates still require those market transitions.

**Incomplete instantaneous risk state.** Direct ATR/price, active SL/TP distances and running extrema are absent. Synthetic identical observations with different hidden ATR give different financial outcomes. LSTM history and other volatility features can recover part of that context, so “no risk information” would overstate the finding.

**Restricted strategy.** Actions select entries only: fixed 8% margin, 3x leverage, automatic exits, no CLOSE or resize. `MIN_HOLDING_STEPS=48` is a trailing-update freeze, not a guarantee that stops wait 48 bars. Average final holding time is only **24.88 bars / 6.22 hours**. The raw ATR floor is active on **61.44% train / 81.05% validation** rows, making much of the nominal ATR policy percentage-based.

These restrictions can prevent profitable behavior, but no isolated experiment yet quantifies their return effect. Increasing network size or timesteps before resolving the contracts would not answer those questions.

## 4. Data/feature problems

Raw-to-master OHLCV/taker-volume cells match in the audited scope. Retained timestamps are sorted and unique; no nonfinite inputs, invalid actual OHLC, conflicting duplicates or mixed-unit source files were found. Historical gaps and irregular timestamp spacing are real. The environment separates contiguous sessions; the merge uses completed-candle availability with bounded as-of joins. No backward filling or centered/future rolling window was found on the active input path. The environment's fallback forward filling is not triggered by invalid inputs in these audited splits, because they are finite before construction.

The raw close-time supplement maps anomalies into the actual selected candles: **zero train/validation rows** receive a candle before recorded close plus timestamp quantum. Four 1 ms early nominal-close cases precede training. Other malformed/late metadata affects 172 training rows, none in validation. Epoch times are treated consistently as naive UTC; no local-time conversion is applied. This should be made explicit in the data contract.

Indicators remain row-count based across historical gaps. **8.58%** of training base normalization windows have nonstandard elapsed length; the longest spans 1.201 nominal weeks. Hourly/four-hour rates are 7.94%/4.99%; validation has no such gaps. They remain causal, but their elapsed-time semantics differ. EMA history is infinite and decaying; the embargo comment about covering a 30-day scaler does not imply every EMA influence ends after 30 days. Causal access to earlier market history across a split is not itself leakage.

The new [catalog covers every one of the 60 ordered market inputs](D:/Project/Final-ml/versions/project_audit_20260929/forensic/feature_catalog_market.md): raw formula, source columns, lookback, action-time availability, transformations, expected range, saved mean/variance and train/validation observations. [480 statistics records](D:/Project/Final-ml/versions/project_audit_20260929/forensic/feature_catalog_statistics.csv) provide minimum, maximum, mean, population std, median, p1/p5/p95/p99, skew, NaN/Inf and clipping at four stages: raw indicator, engineered pre-clip, pre-VecNormalize, and exact-final normalization. Final-stat normalization of train rows is retrospective, not the unavailable online history seen during training.

All regenerated pre-VecNormalize inputs and explicit normalization equations match actual implementations exactly. None of the 60 inputs is constant or at least 99% one value. Full-data maximum absolute pair correlations are **0.9321 train / 0.9392 validation**, below .95. This does not prove feature usefulness or absence of nonlinear redundancy.

The material representation defect is loss of magnitude: daily EMA-cross saturates on **56.21% train / 70.91% validation** observations. Raw daily trends of +3.60% to +32.58% can all become +5. Later normalization cannot recover that magnitude. Standardized MACD/momentum can change sign relative to raw values because they measure deviation from recent averages; that is not automatically an inverted market signal.

Raw prices, volume, ATR and epoch counters do not enter the network as uncontrolled large numbers. Higher-timeframe OHLC is converted to log distance from current base close. The active time features are bounded hour/day-of-week sine/cosine; legacy fractional-day and raw hourly-volume normalization branches are inactive. Four time features occupy the correct last market slots for Time2Vec.

Additional evidence: [data audit](D:/Project/Final-ml/versions/project_audit_20260929/data_audit.md), [feature verification](D:/Project/Final-ml/versions/project_audit_20260929/forensic/feature_catalog_evidence.json), [16 account-feature definitions](D:/Project/Final-ml/versions/project_audit_20260929/forensic/feature_catalog_account.json).

## 5. Environment problems

The actual temporal chain is: **completed candle t observation → action at close[t] with adverse modeled fill → funding for held interval → candle t+1 stops/gaps → settlement if required → equity → reward → next observation**. It does not see close[t] and trade at open[t]. Higher-timeframe values are completed candles available by that decision timestamp. Same-close execution assumes negligible decision/order latency; it is an optimistic simulation assumption requiring next-open/latency sensitivity before real execution, not a demonstrated cause of this negative P&L.

For safe prices without an automatic exit:

| Position before action | 0: HOLD | 1: OPEN_LONG | 2: OPEN_SHORT |
|---|---|---|---|
| Flat, cooldown satisfied | Flat | Long | Short |
| Long | Same long | Same long | Same long |
| Short | Same short | Same short | Same short |
| Flat, cooldown active | Flat | Flat | Flat |

All nine primary pairs and cooldown/aged-position variants pass. Opposite entry requests do not reverse, overwrite entry price, pyramid or duplicate fees. Position quantity is cleared through the production close caller, stops are consumed once per candle, and trailing updates apply to the next candle. Direct reversal count in final evaluation is **zero**. There is no CLOSE action to test as a policy output; private settlement is explicitly identified in synthetic tests.

Episode semantics remain problematic: random caps/session ends close positions and return `truncated=True`, after which SB3 bootstraps the modified flat terminal state. Choose whether a boundary is an economic terminal settlement or an external sampling cutoff; preserve the appropriate continuation state. A known finite horizon requires time-to-end information. See [Gymnasium's termination/truncation semantics](https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/).

The false-gap surcharge, ambiguous intrabar order and missing strict action/OHLC validation are separate issues. Actual final data contains two dual-hit exit candles; OHLC alone cannot determine stop-versus-target order. Even optimistically assigning both the favorable target and removing all known false-gap surcharge leaves **-$2,249.60** on fixed observed trades. This is not a bound on every alternative policy.

## 6. Reward-function problems

For positive equity in the unsaturated range, the implemented equation is

`r_t = 100 log(E_(t+1)/E_t) - c_entry * 100 * estimated_round_trip_cost / E_after_entry`,

with the entry term applied only on a successful opening. Production has **c_entry=0**. The returned value is clipped to ±1,000 and equity is floored at 1e-8 for insolvency protection. Realized/unrealized P&L, fees, spread, slippage and funding already affect E; they are not added again as independent rewards.

| Component | Active value / mechanism |
|---|---|
| Financial return | 100 log equity ratio, every transition |
| Separate realized/unrealized bonus | None |
| Flat penalty | **0** |
| Holding/directional/TP/jitter bonus or penalty | **0** |
| Separate drawdown/risk penalty | **0** |
| Extra entry shaping | **0**, although bare constructor default remains 1 |

Final-path observed reward ranges from **-0.988343 to +0.527279**, mean -0.0006173, median 0: nowhere near environment clipping. Its sum is **-26.6576686**, versus `100 log(7659.972613/10000) = -26.6576685`; difference is VecEnv float32 rounding. Maximum single-step error is **2.03e-8**. Correlation with the same-step simple return is **0.99999930**. Correlation with drawdown level is -0.00444; a drawdown level and a change in equity measure different things.

Thus **positive raw undiscounted reward for the same complete, non-clipped episode cannot coexist with negative endpoint P&L** under this equation. There is no current high-raw-reward/negative-P&L contradiction: all 123 logged mean episode rewards are negative. Earlier v2.8 high shaped reward belongs to a different historical objective.

The optimizer's objective is not identical to undiscounted final dollars. It sees changing reward scaling, discounting, truncation value terms, GAE, standardized advantages and an entropy bonus. A mathematical illustration: rewards +1 at t=0 and -1.05 at t=96 sum to -0.05, yet gamma=.999 gives discounted sum +0.04616. Hypothetically scaling those rewards by .5 and 2 gives +1.475. These prove a distinction; they are not observed training episodes. Actual saved reward divisors are roughly .79–.84, not an observed scaling explosion. Expected log growth also differs from maximizing expected dollar P&L and does not directly enforce a maximum-drawdown constraint.

Per-episode reward/P&L correlations for the original training run cannot be recreated from mean-only logs. The raw identity is stronger than a correlation for checked complete episodes, but original per-episode trajectories are missing. [Reward and training evidence](D:/Project/Final-ml/versions/project_audit_20260929/forensic/training_analysis.md).

## 7. PnL/accounting problems

Let E be equity, s=.08 margin fraction, L=3 leverage, d=+1 long/-1 short, Pe/Px adverse entry/exit fills. Margin M=sE; notional N=LM; quantity q=N/(Pe+1e-8); entry fee Fe=N·f. Entry subtracts M+Fe from free cash B. Fill-price gross P&L is **G=d·q·(Px−Pe)**. Exit fee is Fx=q·Px·applicable fee, and net trade P&L is **G−Fe−Fx−funding**.

Open equity is **B+locked margin+unrealized P&L at a modeled liquidation fill−estimated exit fee**. Settlement returns M+G−Fx to free cash, algebraically equivalent to the separate production long-borrowed-cash and short-P&L formulas. Already deducted funding appears in the trade's reporting P&L but is not charged twice to cash/reward.

Required isolated zero-cost tests at $10,000, 8% margin and 3x leverage give: long 100→110 **+$240**, long 100→90 **-$240**, short 100→90 **+$240**, short 100→110 **-$240**. Flat HOLD returns zero. Same-price round trips lose only modeled costs. HOLD in position updates marked equity without repeated entry charges. Tests also cover 100→110→120→110→100, increasing/decreasing/constant paths and nonzero deterministic funding.

The independent float64 ledger does not reuse the environment's fill/accounting helpers. Maximum discrepancy across checks is **$0.00184**, with explicit float32 tolerances. Final trade P&L sums reconcile to balance within **$9.2e-7**. No material accounting gap remains on the recorded path.

Terminology matters: the evaluator's `gross_profit` means the sum of profitable **net trade P&Ls**, and `gross_loss` the absolute sum of losing net trade P&Ls. Neither is “pre-fee/pre-slippage market profit.” This report distinguishes them. [Ledger equations and results](D:/Project/Final-ml/versions/project_audit_20260929/forensic/accounting_report.md), [step-by-step synthetic traces](D:/Project/Final-ml/versions/project_audit_20260929/forensic/accounting_step_traces.csv).

## 8. Fees/slippage findings

Full spread per unit is **W=P·.0002+ATR·.05**. Base slippage is **U=P·.0005**: despite the legacy `slippage_model='atr'` label, active base slippage is percentage-of-price. Ordinary stops double U. Material opening gaps can multiply it by 1.5, and the `gap_sl` reason adds another 1.5; the latter also triggers on false gaps. Entry buys pay P+W/2+U; entry shorts receive P−W/2−U. Non-TP exits use the adverse opposite adjustment. TP limit fills have zero modeled spread/slippage and maker fee .0001; other fills use taker fee .0004.

At BTC **$60,000**, ATR **$300**, equity **$10,000**, margin **$800**, notional **$2,400**: W=$27/BTC and U=$30/BTC; entry crosses $43.50/BTC. A same-raw-price market round trip costs approximately **$5.40**, requiring about **22.5 bps / 0.225%** favorable raw movement to break even under those fixed assumptions. A normal stop-priced exit has roughly 27.5-bp break-even costs; maker target about 12.25 bps. These are per-unit price movements, not percentages of total equity.

The native floor-sized long stop/target example nets **-$22.82 / +$34.77**, reducing nominal 1:2 barrier distance to about 1:1.52 net dollars. The costs are substantial relative to narrow exits, but profitability is not mathematically impossible. Actual execution calibration needs venue, instrument, order size/depth, latency, maker eligibility and funding/borrow records. Those records were not provided. Zero default funding and cost-free target slippage are optimistic realism assumptions, not evidence of an artificial negative fee bias.

The false-gap correction was tested, not merely proposed: **-$2,340.03 → -$2,325.30** in a full frozen-policy replay. Costs must not simply be reduced until a backtest turns positive. [Measured correction](D:/Project/Final-ml/versions/project_audit_20260929/profit_restoration_review.md).

## 9. PPO/RecurrentPPO findings

The final artifact records **2,015,232 transitions, 1,230 update epochs and 9,840 Adam steps**. Eight environments × 2,048 rollout steps = 16,384 transitions; batch size 2,048 gives eight minibatches per epoch and 80 steps per ten epochs. The arithmetic is compatible. The final stdout reports 1,220 epochs because SB3 dumps before the next optimizer update; the final ZIP proves the last update was saved. BPTT length cannot be inferred by dividing batch size by environment count.

| Full-run metric | Observed range | Interpretation in this run |
|---|---|---|
| Raw mean episode reward | -1.4833 to -0.6286 | Always losing sampled-episode log reward |
| Approximate KL | .0000156 to .0047466 | Small logged average updates; no recorded KL stop |
| Clip fraction | 0 to .02698 | Rare clipping; not excessive clipping |
| Entropy loss | -1.09860 to -1.00563 | High categorical entropy persists |
| Value loss | .00985 to .12827 | Declines without ensuring trade profit |
| Explained variance | .0943 to .7320 | Partial fit to value targets, not direction accuracy |
| Policy-gradient loss | -.003217 to -.0000961 | Nonzero learning; sign not P&L |
| Learning rate | Constant .00003 | No active cosine/linear schedule |

`train/loss` is the last minibatch, other components are averaged, and logged KL is the last processed epoch's mean rather than its worst minibatch. There was no evidence of NaNs, missing optimizer steps, exploding KL or entropy collapse. Actor gradients are connected; the sampled gradient evidence does not support “critic clipping killed the actor” or “entropy dominates because its scalar loss is bigger.”

Validation improves to **-13.21% at 750k**, then deteriorates to **-27.37% at the 2M callback**; exact final is **-23.40%**. Final is not best. Critic EV improvement does not establish policy improvement. Single-seed checkpoint deterioration alone cannot distinguish overfit from optimization variance or state mismatch.

Actual optimizer: Adam, epsilon **1e-8**, weight decay 1e-4. Supplying optimizer kwargs bypasses SB3's conditional epsilon=1e-5 default. This is a reproducibility detail, not a measured financial cause. Installed package/source information is recorded; future recipes should pin it.

The completed dropout-only intervention yields **-27.7082% net, 29.0096% drawdown, PF .6052**, versus baseline **-23.4003%, 24.1967%, PF .6714**. Its zero-friction replay is -0.5667%, versus baseline -5.5974%. Both all-cost final policies lose. Mixed intermediate checkpoint differences and this final degradation reject a confident “dropout removal fixes the model” claim for this run. [Full training analysis](D:/Project/Final-ml/versions/project_audit_20260929/forensic/training_analysis.md).

## 10. VecNormalize findings

Training uses `norm_obs=True`, `norm_reward=True`, `clip_obs=5`, `clip_reward=10`, gamma=.999, epsilon=1e-8. Evaluation loads the exact paired snapshot, then sets `training=False`, `norm_reward=False`. Source/data/schema hashes and model-normalizer identity are verified. No fresh incompatible normalizer is silently fitted. The complete replay confirms statistics remain unchanged.

The actual defect is **distribution support**, not loading the wrong file. Observed final-path pre-clip exceedances are: trade count **91.79%**, drawdown/equity-to-peak **69.87%**, cash-to-peak **17.05%**. Market VecNormalize exceedances are much rarer; feature-engineering saturation is a separate earlier operation.

Training episodes permit at most **41 entries** under the current cap and cooldown, whereas validation reaches 523. The trade-count input clips at entry 44. Drawdown above roughly **6.16%** maps to the same normalized bound. Drawdown clipping begins after initial losses, so it cannot explain their onset, but it can erase useful recovery-state distinctions. A stable, bounded account representation with deliberate normalization and consistent history horizons should be tested with fresh weights; changing scales under existing weights would be invalid.

The trace captures all 76 raw and normalized inputs in [compressed arrays](D:/Project/Final-ml/versions/project_audit_20260929/forensic/policy_observations.npz), [152 complete-path feature-stat rows](D:/Project/Final-ml/versions/project_audit_20260929/forensic/policy_observation_statistics.csv), and a fully enumerated first-observation example in [trace evidence](D:/Project/Final-ml/versions/project_audit_20260929/forensic/policy_trace_evidence.json). The earlier short-window no-clipping statement is superseded for full-path account observations.

## 11. Recurrent-state findings

Evaluation carries the returned hidden/cell state every step and uses an episode-start boolean array of shape (1,). It resets at the start/done boundary, not every candle. Training keeps state across ordinary rollout boundaries and masks episode starts. Padding is excluded from policy/value/entropy losses and advantage normalization in the installed recurrent implementation.

The new complete trace independently obtains action distributions and checks that every deterministic `model.predict` action equals their argmax. It reproduces the saved equity curve within $1.82e-12. Earlier sequence replay error is below 6e-7 in log probability. These checks clear the active recurrent evaluation wiring in the measured scope.

Architecture: 60 market +16 account, correctly placed four time inputs, 128-dimensional GRN/Time2Vec extractor, separate one-layer 128-unit actor/critic LSTMs, two 128-unit MLP layers per head, 488,356 parameters, attention disabled. Five dropout layers create the confirmed rollout/train likelihood mismatch; no wrong feature slice or disconnected actor was found.

## 12. Train/evaluation mismatches

| Field | Training | Full-cost evaluation | Assessment |
|---|---|---|---|
| Period | 2017-09-13–2023-11-11 | 2023-12-13–2025-03-06 | Intended chronological split; different regimes |
| Rows/sessions | 215,477 / 32 | 43,187 / 1 | Gaps explicitly bounded |
| Features/order/shape | 60+16, float32 | Same | Verified |
| Initial equity | $10,000 | $10,000 | Match |
| Size/leverage/positions | 8% / 3x / 1 | Same | Match |
| SL/TP and ATR floor | 1.5/3.0, max(ATR,.005P) | Same | Match |
| Cooldown/trailing freeze | 48/48 | Same | Match |
| Fees/spread/slippage/funding | Full configured / funding 0 | Same | Match |
| Partial fills | Probability 0 | Probability 0 | Match |
| Raw reward and shaping | Log equity; shaping 0 | Same | Match |
| Flat penalty/curriculum | None / inactive | None | Match |
| Start/horizon | Random; cap 500–2,000, earlier session end | Start 0; 43,186 transitions | Material account/history mismatch |
| Action mode | Stochastic | Deterministic | Intended but different behavior |
| LSTM/account resets | Each sampled episode | One continuous path | Material support difference |
| Obs normalization | Updating online | Exact snapshot, frozen | Correct lifecycle; shifted state distribution |
| Reward normalization | On | Off for reports | Deliberate; logs must distinguish units |
| Workers/seeds | 8; 42–49 | 1; callback 42, standalone default 123 | Zero stochastic fills/funding make seed irrelevant to deterministic replay |
| Indicator warmup | Calculated from prior source history | Same causal method | No future fitting |

Fee curriculum, old LR schedules and plateau stop classes remain defined but are not in the current callback list. The bare environment constructor still differs from factories (entry shaping 1, cooldown 8); production paths use the shared configuration, so this is an integration hazard rather than the cause of the verified result.

Historical `scratch/compute_baselines.py` uses old unversioned data, random episode caps, default entry shaping/partial fills and a hardcoded +93.73% buy-and-hold line. `scratch/audit_saved_policy.py` loads v4.5 artifacts without current contracts; old synthetic fixtures use indexes now rejected by the environment. They are unsuitable current entry points and were not executed. The notebook checkpoint contains zero cells. Existing source comments saying norm_obs is disabled or implying active old fixes are stale; runtime evidence takes precedence.

## 13. Trading behavior analysis

| Metric | All | Long | Short |
|---|---:|---:|---:|
| Trades | 523 | 362 | 161 |
| Win rate | 31.74% | 32.60% | 29.81% |
| Profit factor | .6714 | .7115 | .5973 |
| Gross before execution costs | +$245.64 | +$416.22 | -$170.58 |
| Net P&L | -$2,340.03 | -$1,333.25 | -$1,006.78 |
| Net expectancy/trade | -$4.47 | -$3.68 | -$6.25 |

Average net winner is **+$28.80**, average loser **-$19.95**; largest winner +$83.05, loser -$70.40. Positive net P&L sums to $4,781.44, negative sums to -$7,121.47. The ten worst trades contribute only **5.75% of all losing dollars**: the loss is not one isolated tail event. Average/median holding is 24.88/18 bars, frequency 1.16 trades/day, entry-plus-exit turnover **$2.224M**. Maximum drawdown is 24.20%; the reported annualized bar-Sharpe is -3.79, descriptive only given dependent returns.

Requested actions are **HOLD 33.13%, LONG 48.88%, SHORT 17.99%**. At eligible entry states they are **HOLD 90.69%, LONG 6.44%, SHORT 2.87%**. No CLOSE output exists. The final policy is not a 90%-SHORT collapse; 69.2% of executed entries are long. Direction labels, fills and P&L signs pass independent tests. Mean probabilities at eligible states are approximately 39.19/33.56/27.25%; deterministic argmax creates much more HOLD than stochastic sampling would. These are action probabilities, not calibrated trade-win estimates.

Entry-time regime attribution uses a predeclared trailing 96-bar return: >+1% up, <-1% down, otherwise sideways. High/low volatility is based on entry ATR/price versus the training median, approximately .4177%. No future returns label a regime.

| Entry regime | Trades | Gross before costs | Net P&L |
|---|---:|---:|---:|
| Up over prior 24h | 165 | -$263.64 | -$1,111.12 |
| Down over prior 24h | 166 | +$228.26 | -$586.30 |
| Sideways over prior 24h | 191 | +$243.40 | -$677.38 |
| Insufficient initial history | 1 | +$37.62 | +$34.77 |
| High ATR/price | 164 | +$61.40 | -$779.72 |
| Low ATR/price | 359 | +$184.24 | -$1,560.31 |

Trades are attributed to entry regime even if conditions later change. These are descriptive dependent groups, not independent strategy tests. Every represented calendar quarter loses, with largest dollar decline in 2024Q2 (-$762.28); poor results are not confined to one directional bucket. Validation daily EMA trend is positive throughout and volatility is lower than training, but that does not prove a feature-induced directional bias.

Same-environment baselines: **flat 0%, always-long -25.25%, always-short -25.71%, random seed42 -27.82%, causal SMA50/200 entries -19.04%, final RL -23.40%**. These all share RL's sizing/costs/automatic exits. A single buy-and-hold at matched initial 24%-of-equity notional earns **+27.57% after the same per-unit execution costs**, but deliberately has different exit rules and continuous exposure. Full-cash unlevered buy-and-hold earns +114.82% after costs; its raw +115.30% price return is not a cost-matched RL comparison. No baseline was tuned to validation profit.

[Trade attribution and regime evidence](D:/Project/Final-ml/versions/project_audit_20260929/forensic/behavior_evidence.json), [trade ledger](D:/Project/Final-ml/versions/project_audit_20260929/forensic/trade_attribution.csv), [quarterly path](D:/Project/Final-ml/versions/project_audit_20260929/forensic/quarterly_performance.csv).

## 14. PnL decomposition

For fixed observed entries, quantities and raw exit events:

**Net = +245.64 gross −805.90 fees −1,406.97 slippage −372.80 spread −0 funding = -2,340.03.**

No shaping penalty subtracts dollars from this account. Rounding/reconstruction residual is below $0.002. Per trade, **+$0.47 gross −$4.94 costs = -$4.47 net**. Gross-win probability .3442 × average gross win $29.84 − gross-loss probability .6558 × average gross loss $14.94 gives that small pre-cost expectancy. Using net average wins/losses already includes costs; subtracting them again would double count.

| Requested causal category | Identifiable from current evidence? |
|---|---|
| Fees/slippage/spread/funding | Yes, amounts above |
| Gross direction + entry/exit timing combined | Yes, +$245.64 on observed executions; long/short split above |
| Pure direction versus pure exit-timing loss | No unique additive split without chosen counterfactual entries/exits |
| Overtrading | Frequency/turnover and costs measured; cannot add costs again as a separate loss |
| Forced terminal trades on this final path | None; all 523 exits are SL, TP or gap-SL |
| Training boundary distortion | Mechanism confirmed; retraining impact unmeasured |
| Position-sizing contribution | Quantities known; alternate-size path needs an explicit replay |
| Known false-gap defect | +$14.73 corrected full-policy replay; +$17.78 fixed-trade attribution |
| Account normalization mismatch | Clipping/support measured; causal dollar effect not isolated |
| Unknown accounting residual | Below numerical tolerance on tested path |

These categories interact and cannot be summed as independent invented dollar effects. Zero-friction replay is -5.60% with different trades/account states; subtracting it from the real-friction return is not exact cost attribution.

## 15. Root causes ranked by severity

| Rank | Finding / category | Severity and confidence | Mechanism / measured impact | Required validation |
|---|---|---|---|---|
| 1 | Weak observed gross edge relative to costs; economic outcome | HIGH, CONFIRMED accounting | +$245.64 cannot cover $2,585.66 | Net-entry payoff, calibrated costs, independent chronological evaluation |
| 2 | Account horizon/normalization mismatch; design contract | HIGH, CONFIRMED mismatch | Trade-count and drawdown distinctions lost; dollar effect unknown | Fresh selective/stable normalization ablation and full-path support checks |
| 3 | Settlement plus continuation bootstrap; objective contract | HIGH, CONFIRMED mechanism | Learner continues from artificially modified boundary state | Explicit task semantics, actual SB3 target regression, controlled retrain |
| 4 | Mostly equivalent actions; learning-efficiency design | HIGH concern, CONFIRMED counts; causal impact SUSPECTED | Few effective entry decisions; large finite-sample blocked gradients | Actor decision mask with critic/recurrent transitions retained |
| 5 | Saturation, missing risk context and regime shift | MEDIUM, CONFIRMED representation facts | Daily trend magnitude lost; incomplete immediate risk state | One-feature-family ablations and net-payoff probes |
| 6 | Dropout likelihood mismatch | MEDIUM, CONFIRMED mechanism | Tested removal worsened final result by 4.31pp in one seed | Do not claim sufficient remedy; repeat only within justified recipe |
| 7 | False-gap surcharge | LOW measured financial impact, CONFIRMED | Corrected replay saves $14.73 | Existing synthetic true/false gap test and frozen replay |
| 8 | Input guards, metrics, legacy entry points | LOW current impact, CONFIRMED/scoped | Misleading APIs/reports; not current net-loss arithmetic | Guards, metric equality and logging tests |

Rank 1 is a direct financial decomposition, not an exclusive claim that implementation is fully correct. Ranks 2–5 prevent attributing everything to “PPO failed” or “bad strategy.” No financially material CRITICAL sign/accounting defect has been demonstrated.

## 16. Causal failure chain

The **verified downstream chain** is:

Completed causal market inputs → correctly ordered/paired normalized policy inputs → correctly carried recurrent state → correctly mapped valid discrete actions → 362 long/161 short trades under fixed exits → correct cash/reward reconciliation → small +$245.64 raw-execution edge → $2,585.66 execution costs → **-$2,340.03 net**.

The **verified weaknesses feeding that chain**, with unisolated return effects, are:

Short random training episodes → low account-history/count support → continuous validation reaches unseen counts/drawdowns → large account clipping → actor loses distinctions between later account states.

Automatic exits plus cooldown → most requested actions equivalent → few entry decisions per rollout and noisy actor gradients → entry selectivity is harder to learn.

Random sampling cap → forced settlement and cooldown change → `truncated=True` → critic continuation added for the modified flat state → hybrid learning target.

Trend/std scaling → widespread daily feature saturation, alongside changed market regime → lost magnitude/generalization risk.

The arrows from those weaknesses to a specific return improvement after fixing them are hypotheses. The measured dropout and surcharge interventions show why a code defect alone cannot be assumed to explain all losses.

## 17. Exact code fixes

These are minimal implementation specifications, not production edits made during the audit. Preserve the completed frozen comparison and old artifacts. Financial behavior/observation changes need a new recipe and new model-normalizer pair.

| File / function / current code region | Current code / why wrong or limited | Minimal fix and verification |
|---|---|---|
| [trading_env.py:842](D:/Project/Final-ml/trading_env.py:842), `step`, HIGH, CONFIRMED contract mismatch | Cap/session end sets truncation and forcibly closes positions before terminal observation. State differs from a continuation but receives bootstrap. P&L impact unknown. | Separate sampling cutoff from economic terminal. For continuing sampling preserve holdings in the bootstrap observation and mark equity; explicitly define true session/data-end settlement. If finite-horizon, terminate settlement and expose remaining horizon. Compare identical capped/uncapped transitions and actual SB3 targets. |
| [train_agent.py:309](D:/Project/Final-ml/train_agent.py:309), normalization; [trading_env.py:775](D:/Project/Final-ml/trading_env.py:775), account state; HIGH, CONFIRMED design mismatch | One running scaler clips all 76 channels; lifetime count/peak reset each short episode. 91.79%/69.87% later clipping. | Normalize market features separately from bounded account ratios (custom wrapper or explicit Dict schema), replace lifetime counters with a declared rolling horizon or remove noninformative counts; preserve consistent train/eval semantics. Fresh model, serialization tests, full-path clipping/support report. Do not simply load old weights under new scales. |
| [trading_env.py:816](D:/Project/Final-ml/trading_env.py:816), action gate; RecurrentPPO actor loss; HIGH concern, effect SUSPECTED | Identical-action samples still enter stochastic actor loss. | Experimental recurrent actor/entropy loss mask for effective decisions; value loss and recurrent state evolution remain on all valid transitions. Normalize advantages over intended actor samples; test all-blocked minibatches. Do not skip bars without correcting discounting/time. |
| [feature_engineering.py:237](D:/Project/Final-ml/feature_engineering.py:237), trend scaling; MEDIUM, CONFIRMED saturation | Nonzero persistent trend divided by small rolling std, then clipped to 5. | Preserve signed magnitude with an explicitly bounded percentage transform or train-only scale; compare one family at a time. Add causal ATR/price/stop distances only in a separate declared representation experiment. Verify all-stage catalog and net-payoff improvement. |
| [custom_networks.py:15](D:/Project/Final-ml/custom_networks.py:15), GRN dropout; MEDIUM, CONFIRMED mismatch | Train-only dropout changes PPO old/new likelihoods without weight updates. | Expose explicit dropout setting and preserve mode-consistent likelihood semantics. Zero dropout is already tested and not a profit fix; keep the result, do not silently merge a performance claim. Verify unchanged-weight ratios. |
| [trading_env.py:459](D:/Project/Final-ml/trading_env.py:459), `_close_position`; LOW impact, CONFIRMED | `gap_sl` multiplies slippage even when stop equals prior close and open is unchanged. | Base surcharge on an actual signed discontinuity/execution convention, not only a reason label; use documented price precision. Synthetic unchanged-open and true-gap controls already pass in the diagnostic patch. Expected tested net benefit $14.73, not profitability. |
| [trading_env.py:809](D:/Project/Final-ml/trading_env.py:809), `step`; [trading_env.py:44](D:/Project/Final-ml/trading_env.py:44), constructor; LOW, CONFIRMED | `int(action)` precedes membership check; positive OHLC alone does not enforce high/low containment. | Reject noninteger/bool/string actions before conversion; validate high>=max(open,close), low<=min(open,close), high>=low. Test failures before state mutation. Actual saved policy/data already satisfy these constraints. |
| [trading_evaluator.py:200](D:/Project/Final-ml/trading_evaluator.py:200), exposure; [evaluate.py:227](D:/Project/Final-ml/evaluate.py:227), metrics; LOW, CONFIRMED | Exit intervals counted flat; Calmar definitions differ; negative-only Sortino convention unlabeled. | Count interval-start exposure or label end-state occupancy accurately; share one metric function and explicit annualization/downside definition. Test known equity paths; net P&L unchanged. |
| [train_agent.py:169](D:/Project/Final-ml/train_agent.py:169), risk logger; [evaluate.py:160](D:/Project/Final-ml/evaluate.py:160), standalone trade log; LOW, CONFIRMED | `risk/max_drawdown` logs current terminal drawdown; standalone copies only step/P&L/reason/equity, discarding execution fields; shared realtime log lacks run/env ID. | Rename/compute true max, preserve complete execution records and scoped run/env IDs; flush final training metrics. Reuse the forensic trace schema below. |

Necessary trace fields are now implemented in the diagnostic runner: decision timestamp/price, raw and normalized observation arrays and summary, probabilities/action, eligibility, position before/after, entry/exit/raw exit, quantity, realized/unrealized P&L, trade fees/slippage/funding, cash/equity/drawdown, raw reward and independently calculated reward, done boundary. Full execution events record active stop/target. Completed-trade total costs are explicitly labeled, not misrepresented as new cash charges on the exit step. [Trace runner](D:/Project/Final-ml/tests/forensic_policy_trace.py).

## 18. Unit tests required

Executed checks comprise 35 existing regression tests, 38 independent synthetic cases with 953 assertions, the full 43,186-step policy trace, true/false-gap correction controls, regenerated feature equality, and saved-pair integrity checks.

Mandatory A–G paths, monotonic/constant sequences and 100→110→120→110→100 are in [accounting evidence](D:/Project/Final-ml/versions/project_audit_20260929/forensic/accounting_evidence.json). Tests clearly distinguish manual/terminal settlement from a nonexistent CLOSE action. Native SL/TP tests retain protective behavior; isolated cash-ledger fixtures place brackets far away deliberately. Float32 tolerances are stated rather than hiding discrepancies.

Add regression tests alongside each future fix: economic termination versus sampling bootstrap; selective normalization save/load with untouched account channels; finite all-blocked actor batches; causal gap-aware indicator prefixes; strict action/OHLC guards; and common metric definitions. No full retraining should be interpreted until these deterministic contracts pass.

## 19. Ablation experiments

Each row specifies one factor; changed financial/account inputs require fresh artifacts for learning comparisons. Frozen-policy stress replays diagnose behavior but do not estimate what retraining would learn.

| Test | Hypothesis / single change | Signal supporting hypothesis / metric |
|---|---|---|
| Dropout off — DONE | Train-only likelihood noise causes loss; .2→0 only | Final net worsened 4.31pp; insufficient remedy on this seed |
| False-gap correction — DONE | Overcharged stops explain negative account | +$14.73, still -23.25%; small cause |
| Zero fees | Remove maker and taker fees only; preserve spreads/slippage | Net change and altered trades; compare fixed-fee attribution separately |
| Zero slippage | Set slippage_bps=0 only; preserve spread and fees | Cost sensitivity and entry/exit changes; do not use friction_mult=0 because it also removes spread |
| Zero flat penalty / no auxiliary shaping / direct return | Proposed old diagnoses | Already zero/direct log equity: these would be no-op experiments, not new evidence |
| Stable account normalization | Reset-induced input support shift harms learning | Reduced account clipping, clearer eligible-state policy, same-fold net improvement after fresh train |
| Boundary contract correction | Forced-close bootstrap hybrid harms targets | Identical continuing-state target at sampling cap, improved multi-seed net/critic stability |
| Decision-only actor loss | Blocked-action gradients dilute selectivity | Better eligible-state learning with no loss of critic/recurrent information |
| Nonsaturating trend family | Daily trend magnitude carries useful net payoff information | Out-of-sample payoff improvement before expensive RL comparison |
| Direct risk-state feature family | Hidden exit state obstructs learning | State-collision tests resolve; net improvement beyond added-feature complexity |
| Simpler/nonrecurrent PPO | Recurrent/custom capacity not beneficial | Same chronological folds/costs; compare parameter budgets and effective decisions, not just reward |
| Deterministic versus stochastic evaluation | Argmax changes behavior materially | Multiple fixed eval seeds; net dispersion, turnover and eligibility; deterministic baseline retained |
| Regime-matched development folds | Historical regime shift drives failures | Train-only regime selection, disjoint chronological validation; avoid choosing future test regimes after outcomes |
| Reduced feature family | Redundancy/noise harms generalization | Predeclared family removal, stable net payoff and multi-seed returns |
| Fixed sizing | Sizing inconsistency drives loss | Current fraction already fixed; constant dollar notional would be a distinct stated sizing experiment |

The zero-friction combined stress and simple payoff probes already exist; they must not be mislabeled single-factor fee or slippage experiments. No arbitrary learning-rate/network-size sweep is justified by this audit.

## 20. Retraining recommendations

Do not resume old weights after changing observation or boundary meaning. Keep completed baseline and dropout-off source/model/normalizer artifacts immutable. First implement/test the explicit episode contract and stable account encoding in a new recipe; isolate their effects with separate arms where possible. Correct small execution/reporting defects while retaining a comparable reference and recording every behavior change.

Before another long run, inspect synthetic target invariants, full-path account support and a short learning probe that demonstrates actor updates at eligible states. Preserve market transitions for recurrent/value training. Train-only net-payoff baselines and feature catalogs should justify representation changes; the fixed 60-feature ridge probe failed to select positive net validation entries, and adding ATR/price alone did not fix it.

There is no evidence that 2M is a universal sufficient budget or that 8M would cure this task. This run demonstrably updated parameters but failed to reach positive after-cost validation. Measure effective decisions and learning curves rather than treating successful program completion as success.

## 21. Evaluation protocol after retraining

Freeze data, source, dependency versions, costs, seeds, split dates and acceptance criteria before comparing. Keep the existing validation period labeled a development set because it has been repeatedly inspected. Use several predeclared seeds and chronological development folds; multiple runs are necessary to characterize RL variability. [SB3 evaluation guidance](https://stable-baselines3.readthedocs.io/en/master/guide/rl_tips.html).

Require exact model/normalizer pairing, frozen evaluation statistics, correct recurrent state, one continuous account, complete execution trace, cash/reward reconciliation, and independently calculated metrics. Report exact-final and selected-checkpoint results separately. Assess net after costs, profit factor, drawdown, turnover, expectancy by direction and regime, and all specified simple baselines. Account for dependence when constructing confidence intervals (time blocks rather than independent per-candle assumptions); no significance claim is made from the current single-seed experiment.

The final held-out period must remain unused until the recipe/selection rule is fixed. Separate realistic cost/latency/funding stress from optimistic zero-cost diagnostics. Venue execution evidence is still needed to establish that modeled fills are realistic. No real-funds deployment or test is proposed by this investigation.

Original logging is insufficient to reconstruct every historical training episode. The new final-policy trace is complete, but missing historical per-step normalized inputs/optimizer minibatches and missing venue fills limit causal claims. State those gaps rather than attributing exact dollars to overfitting, feature deficiency, or hypothetical live execution.

## 22. Final conclusion

The five requested explanations have different evidence status:

1. **Implementation contains a bug:** yes, specific execution/input/reporting defects and important episode/observation contract mismatches are confirmed. The measured execution correction is small; training-contract impacts are unisolated.
2. **Reward incentivizes wrong behavior:** raw current reward is financially consistent and has no flat/TP/directional shaping. Discounted normalized PPO targets and the boundary hybrid differ from the final-dollar objective; profitable-learning impact needs tests. The alleged current high-raw-reward paradox is absent.
3. **Correct system but PPO failed:** cannot claim the fully correct-system premise while these contract issues remain. It is factual that the tested policy has not learned positive net validation performance.
4. **Positive pre-cost policy destroyed by costs:** confirmed as an accounting description of the fixed final observed executions (+$245.64 versus $2,585.66). It is not an exclusive explanation that dismisses why entry edge is weak or uncorrected learning problems.
5. **Overfits training and fails out of sample:** not established. Raw training episode means are negative too, horizons differ, and comparable frozen full training evaluations across regimes/seeds are unavailable. Later validation deterioration is evidence for investigation, not proof of overfit.

The audit establishes the actual cash-loss mechanism, clears several plausible critical implementation failures on deterministic and actual-path tests, identifies remaining formulation defects, and rejects two proposed sufficient fixes through measured interventions. It has **not** found a correction that demonstrably restores positive after-cost validation P&L, and no result here establishes robust unseen-period profitability. The next work should correct and isolate the explicit contracts, not promise profit from another version number or training-step target.

Reproduction commands, run from `D:\Project\Final-ml`:

```powershell
python tests/forensic_accounting.py
python tests/forensic_feature_catalog.py
python tests/forensic_training.py
python tests/forensic_policy_trace.py
python tests/forensic_behavior.py
python tests/forensic_summary_artifacts.py
python -m unittest discover -s tests -p 'test_*.py' -v
```

Audit scripts write dedicated evidence and may overwrite their own outputs on rerun. They do not modify production weights/code/data or train a new model. The separate completed dropout experiment did train its isolated variant as previously authorized. Earlier detailed findings remain in the [full-project audit](D:/Project/Final-ml/versions/project_audit_20260929/full_project_audit.md); this document supersedes its interim dropout status.

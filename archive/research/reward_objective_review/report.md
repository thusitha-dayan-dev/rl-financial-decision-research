# Reward objective review — completed 29 October 2026

**Decision: retain the current cost-inclusive log-equity reward. There is a mathematically defensible objective-alignment question, but no demonstrated reward replacement or profitability fix.** Source review, nine generated mathematical checks, saved-path analysis and independent numerical verification are complete. No production edit, new policy fit, model load or inference was performed.

The user's request was to investigate reward improvement using the project's accumulated evidence and research literature. The genuinely new work is an exact objective-equivalence analysis with measured ordering differences on the latest saved PPO CLOSE paths. Discounting, GAE and reward normalization were already investigated; this report does not present those concepts as newly discovered defects.

[Independent review](independent_review.md) · [Machine-readable review](independent_review.json) · [Full-path results](results.json) · [Fixed-window results](window_results.json) · [Next decision](next_decision.md) · [Completed ledger](progress.md)

## 1. What the code actually rewards

For the configured zero entry-shaping penalty, positive equity and inactive clipping,

\[
r_t=100\log\left(\frac{E_{t+1}}{E_t}\right).
\]

`E` is the environment's liquidation-adjusted equity. Open positions include estimated spread, slippage and taker exit fee in their valuation; this is not simply cash balance or cost-free mark-to-market. Actual settlement can differ, including maker TP execution. The difference of successive valuations must not be mistaken for an additional actual cash fee. The earlier saved ledger checks and this review's reward identity pass in their declared scopes; neither authenticates real exchange fills.

Sources: [equity valuation](../../trading_env.py:447), [reward](../../trading_env.py:935), [configured shaping](../../config.py:40), [completed CLOSE accounting](../ppo_close_comparison/final_readout/report.md).

Important boundary details:

- The equity log uses an insolvency floor and the environment clips raw reward to ±1,000. Exact positive-equity telescoping must not be extended to insolvency/clipped cases without qualification.
- A sampling cutoff preserves holdings and bootstraps the continuing value; a true data/session termination settles positions. A 1,024-step sampling cap is therefore **not** automatically a 1,024-step terminal-wealth objective. [Termination code](../../trading_env.py:912).
- The bare `TradingEnv` constructor still has a legacy nonzero entry-penalty default. The configured production path and registered CLOSE experiment explicitly use zero. This report's pure-log claims concern those paths, not every possible caller. No new default patch is made or credited with fixing the evaluated losses.
- Training uses normalized rewards; evaluation reports raw rewards. `VecNormalize` divides by positive running return standard deviation and clips to ±10; it does not subtract a reward mean. [Normalizer construction](../../train_agent.py:307), [selective wrapper](../../selective_normalization.py), [v11 verification](../../versions/version4.11/learning_interactions/report.md).

The approximate training chain is

\[
R_t=\gamma R_{t-1}+r_t,\quad
\widetilde r_t=\operatorname{clip}\left(r_t/\sqrt{\operatorname{Var}(R)+\epsilon},-10,10\right),
\]
\[
\delta_t=\widetilde r_t+\gamma V(s_{t+1})-V(s_t),\quad
\widehat A_t=\sum_l(\gamma\lambda)^l\delta_{t+l},
\]

with terminal masks, sampling-cutoff bootstrapping and recurrent state handling in the implementation. PPO then standardizes advantages within valid minibatch entries and combines its clipped actor loss with value and entropy terms. Consequently, the scalar discounted score of an evaluation path is **not** a reconstruction of its native PPO loss or policy-gradient preference.

The root evaluator also gates on positive return/Sharpe, trade support and drawdown, then scores return relative to drawdown. These acceptance/selection rules are different from an unconstrained log-growth training objective. The CLOSE experiment has its own fixed economic gates, which remain unchanged. [Root selection](../../trading_evaluator.py:395), [CLOSE protocol](../ppo_close_comparison/protocol.md).

## 2. What previous work already answered

| Evidence | Established within its scope | What remains unresolved |
|---|---|---|
| [v11 normalization, discount and sampling](../../versions/version4.11/learning_interactions/report.md) | Positive reward scaling, no mean subtraction; no clipping in 4,096 fresh late-policy transitions; different accumulator reset schedules and gamma alter RMS even on fixed rewards. | Not a full-run clipping record or proof that dynamic scaling never matters. Gamma=1 was not established as a market remedy. |
| [v12 entropy completion](../../versions/version4.12_entropy_comparison/completion_review.md) | At exact 2,015,232-step endpoints, reduced entropy helped one seed and hurt two; scheduled checkpoints remained negative. | No basis for another generic entropy/reward-multiplier sweep. |
| [v13 entry credit](../../versions/version4.13_action_mask_pilot/entry_credit_audit/report.md) | Entry eligibility around 2.2%; retrospective entry advantage/PnL correlations .8488–.9099; no demonstrated sign, padding or bootstrap defect. | Retrospective credit association is not predictive edge, and does not prove every state has accurate value estimates. |
| [v14 critic weighting](../../versions/version4.14_critic_weight_comparison/README.md) | Tested reweighting worsened return from −23.111% to −30.072% in one paired 262k comparison. | Does not disprove all critic designs, but closes this exact remedy in that scope. |
| [v68 reward pipeline](../../versions/version4.68_reward_pipeline/README.md) | Scoped synthetic environment → normalization → recurrent GAE → gradients → Adam reference checks passed. Raw reward error 7.353e−9; GAE error 6.012e−7. | Oracle starts from reported equity; short CPU checks are not exhaustive real-ledger/GPU/insolvency proof. |
| [v76 optimizer completion](../../versions/version4.76_frozen_gradient_completion/README.md) | The historical frozen-gradient question completed with 144 discarded successors. | Old reports' unfinished-next-step text must not reopen this completed work. |
| [v142 actor-support market readout](../../versions/version4.142_market_entry_readout/report.md) | Entry-only actor treatment at 1M did not produce consistent transport; all 72 net and executed-price gross streams negative. | Sparse eligible states alone were not a sufficient repair; not every credit mechanism is ruled out. |
| [v152 recurrent-state readout](../../versions/version4.152_state_budget_completion/report.md) | Six supported anchors remained below the registered practical TV/clipping-flip screens. | Another generic stale-state/burn-in study is low priority without new contradictory evidence. |
| [Latest CLOSE readout](../ppo_close_comparison/final_readout/report.md) | Six 1M fits, valid support, all 72 net and executed-price gross paths negative; only one seed passes relative improvement. | No profitable policy established. Executed-price gross already includes price friction; commissions alone do not explain the observed losses. |
| [v133 synthesis](../../versions/version4.133_decision_synthesis/decision.md) | Drawdown penalties, decision-time transitions and thresholds were **deferred**, not empirically disproved. | New scope needs a discriminating rationale; wanting a positive result is not one. |

The objective mismatch was already mentioned in [v156's learning review](../../versions/version4.156_project_audit/learning_review.md). What was missing there was the exact path-ordering calculation and measured materiality on these particular recent saved policies.

## 3. Mathematical distinctions that matter

### Undiscounted log growth versus a discounted equity path

With the stated conditions, the reward telescopes:

\[
\sum_{t=0}^{T-1}r_t=100\log(E_T/E_0).
\]

Put \(x_t=\log(E_t/E_0)\), so \(x_0=0\). Then

\[
\sum_{t=0}^{T-1}\gamma^t r_t
=100\left[(1-\gamma)\sum_{j=1}^{T-1}\gamma^{j-1}x_j+\gamma^{T-1}x_T\right].
\]

For gamma below one this measures a weighted equity path, not only terminal growth. This identity is our derivation, tested numerically. It is not an assertion that the installed PPO exactly optimizes this evaluation-start functional: its sampled-state weighting, approximate critic, finite GAE, normalization and regularization matter.

A generated equal-horizon example makes the distinction explicit. Equity starts at 1, rises to 1.10, stays there through transition 999, and finishes at .99 on transition 1,000. Terminal return is −1%; raw log reward sums to −1.00503, but gamma=.999 discounted reward is +5.65308. A path flat until the same final .99 endpoint has the identical terminal result but discounted score −.36992. A path finishing at 1.01 only on the final transition ranks above the first by terminal wealth and below it by the discounted score. These are exact illustrative paths, not proposed trading strategies.

Gamma=.999 has a reward-discount half-life around 693 15-minute bars; gamma*lambda with lambda=.95 has a TD-residual-weight half-life around 13.25 bars. That was already measured in v11. The second number is not an LSTM memory cutoff or proof that later trade outcomes are unavailable: value bootstrapping and dense equity rewards transmit information too. The GAE paper explicitly studies discount/estimator bias and variance; it does not establish that gamma=1 is better for this market. [Schulman et al., GAE](https://arxiv.org/pdf/1506.02438).

### Expected growth is not expected dollars

For a single realized path with common starting wealth, log return and terminal wealth rank identically. Across stochastic outcomes, \(\mathbb E\log E_T\) and \(\log\mathbb E E_T\) are different. A 50/50 terminal wealth lottery of .5 or 1.6 has expected wealth 1.05, above a safe 1.01, but expected log growth −.11157, below the safe +.00995. Log utility is a defensible compounding/risk preference, not a reward-sign bug. The user's desire for profitability does not uniquely choose expected dollars over growth or define a hard drawdown constraint.

### Fixed reward scaling versus changing scaling

A common positive scale preserves return ordering. PPO's minibatch advantage standardization also largely cancels a uniform advantage multiplier, as v11 already checked. Critic fitting, entropy/value coefficients and shared gradient clipping mean the entire finite optimizer need not be invariant.

Changing positive scale over time can change trajectory ordering: rewards −.02,+.03 sum to +.01, but division by .1,1 gives −.17. This arbitrary-scale example proves non-invariance, **not** that actual training had those scales. No missing RMS path was invented. Changing gamma also changes the native return-RMS estimator; a gamma experiment must explicitly separate that effect or describe the combined treatment honestly.

## 4. New evidence from existing saved results

[Scope](scope.json) binds exactly 72 unique PPO CLOSE evaluation paths to the source completion and 216 trace/summary/completion files. Approximately 22.8 MB of saved TRAIN-derived artifacts were used. No raw market parquet, protected payload, model or replay was accessed. OFF/ON pairs match seed, block, friction setting and action mode; their endogenous recurrent/account trajectories differ.

| Diagnostic | Verified result |
|---|---:|
| Full paths with negative terminal net | 72 / 72 |
| Negative-terminal paths with positive gamma=.999 discounted raw score | 13 / 72 |
| OFF/ON pairs whose terminal-log and discounted-score ordering differ | 11 / 36 |
| Complete nonoverlapping 1,024-transition windows | 1,368 |
| Windows with opposite terminal-log and discounted-score signs | 71 / 1,368 |
| Window pairs with opposite OFF/ON rankings | 72 / 684 |
| Saved raw rewards at the environment's ±1,000 clip | 0 |
| Maximum raw reward versus equity-log identity discrepancy | 5.66321e−8 |

The 1,024 window length comes from the registered training sampling cap, not a horizon search. Every complete window from evaluation step zero is included; 279/279/299 trailing transitions by block are omitted and disclosed. No forced close, value bootstrap or reset is inserted at fragment boundaries. These windows are actual path fragments, **not reconstructed training episodes**.

The independent reviewer verified all source identities, recomputed every full-path/window score using scalar log ratios and reverse Horner recursion without importing the primary scoring implementation, and checked every paired difference. Maximum score disagreement was 1.213e−13. [Review details](independent_review.md).

**What this establishes:** ordering differences occur on the recent saved policies and remain visible on fragments with the same length as the training cap. The issue is not solely a generated mathematical possibility or an entire-evaluation-start artifact.

**What this does not establish:** native PPO reward hacking, harmful actual advantage signs, the primary cause of losses, statistical independence of the overlapping economic conditions, gamma=1 improvement, or a profitable latent policy. The actual normalized rewards, critic/bootstrap values and training visitation histories are not reconstructed. Raw evaluation clipping absence is not proof of zero normalized training clipping. All original market failure gates remain failures.

## 5. Which reward improvements are mathematically valid?

These are candidate formulations, not validated market fixes. The nine generated checks in [analyze.py](analyze.py) and the independent review distinguish mathematical correctness from economic evidence.

### A. Align the declared objective and its horizon — highest relevance

Keeping cost-inclusive log increments is sound if the intended objective is account growth. A true finite-horizon terminal-log objective uses undiscounted increments with well-defined terminal settlement and appropriate state, including time-to-go where relevant. Merely setting gamma=1 on the existing continuing/truncated task is not that implementation and may give poorly defined continuing values. Both arms of a comparison would need the same horizon/termination/reset/state rules and a common reward scaling treatment.

This is the best-supported **design question**, not a selected production patch. Changing gamma changes critic targets and GAE residual weights as well as the formal discount; it cannot be described as changing only the actor's preference while all learning quantities remain identical. See the [decision and separation requirements](next_decision.md).

### B. Explicit risk preference or constraint — valid, lower priority

Let \(P_t=\max_{j\le t}E_j\), \(D_t=1-E_t/P_t\), and \(M_t=\max_{j\le t}D_j\). For gamma=1,

\[
r_t^{risk}=100[\Delta\log E_t-\kappa\Delta M_t]
\quad\Rightarrow\quad
\sum r_t^{risk}=100[\log(E_T/E_0)-\kappa(M_T-M_0)].
\]

This penalizes increases in the lifetime maximum drawdown. Penalizing current drawdown every step instead measures cumulative drawdown depth over time; penalizing only positive changes in current drawdown charges repeated drawdowns. For 1→.8→1→.8→1.1, maximum DD is .2 but positive current-DD increments sum to .4. These are different objectives, not interchangeable implementations.

The current observation exposes current drawdown/peak ratios, not an explicit lifetime maximum-DD sufficient statistic. A max-DD objective needs that history represented or a justified recurrent formulation. A fixed penalty is also not a hard per-trajectory DD guarantee; expected penalty/constraint and pathwise bounds differ. Kappa is a declared risk preference, not a coefficient to choose from favorable toy results. With all current paths losing, reducing activity can improve risk without demonstrating useful trading. No risk penalty is promoted now.

### C. Potential-based shaping — correct tool, no new economic information

For a potential \(\Phi\), use

\[
r'_t=r_t+\gamma\Phi(s_{t+1})-\Phi(s_t).
\]

Then \(G'=G-\Phi(s_0)+\gamma^T\Phi(s_T)\). For the finite comparison used here, set true-terminal potential to zero and handle sampling truncation with the shifted bootstrap \(V'=V-\Phi\). An action-independent terminal constant alone is not generally sufficient when discounted episode lengths differ. A plain un-discounted potential difference at gamma=.999 need not preserve policy ordering. These conditions are consistent with the policy-invariance result of [Ng, Harada and Russell](https://people.eecs.berkeley.edu/~russell/papers/icml99-shaping.pdf).

Our direct substitution also verifies \(r'+\gamma V'_{next}-V'=r+\gamma V_{next}-V\): if the value shift is exact, TD residuals and GAE are unchanged. Shaping can help approximation/optimization under other conditions, but is not a free additional predictive signal. Online RMS changes, clipping and inconsistent boundaries can spoil the simple equivalence. No admissible potential with demonstrated benefit is identified by the present market evidence.

### D. Differential Sharpe — a different objective, not a general repair

Moody and Saffell study direct recurrent reinforcement, trading costs and risk-adjusted performance. This is evidence that an explicit financial objective is legitimate, not a PPO/BTC performance guarantee. [Original paper abstract](https://pubmed.ncbi.nlm.nih.gov/18249919/).

For EWMA first/second moments \(A,B\) and a new return \(R\), our derivative at zero moment-update rate is

\[
\frac{d}{d\eta}\frac{A+\eta(R-A)}{\sqrt{B+\eta(R^2-B)-(A+\eta(R-A))^2}}\Big|_{\eta=0}
=\frac{B(R-A)-\tfrac12 A(R^2-B)}{(B-A^2)^{3/2}}.
\]

The generated central-difference check passes. This is our algebra check, not a replication of the paper or a trading trial. A robust implementation needs moment state, initialization, update rate and a variance floor; its local ratio objective does not guarantee net growth or hard DD. It is not selected over the simpler log baseline on current evidence.

### E. Reward redistribution and value-target normalization — conditional tools

[RUDDER](https://papers.nips.cc/paper/2019/file/16105fb9cc614fc29e1bda00dab60d41-Paper.pdf) uses return decomposition/redistribution for delayed rewards. Our environment already has dense equity rewards, and entry credit was demonstrably present in scoped earlier checks. A return predictor and redistribution mechanism would introduce estimation/generalization questions; the paper alone does not justify replacing this pipeline.

[PopArt](https://proceedings.neurips.cc/paper_files/paper/2016/file/5227b6aaf294f5f027273aebf16015f2-Paper.pdf) adapts target normalization while preserving unnormalized network outputs. It is relevant to target-scale problems, but is not equivalent to toggling reward normalization, nor proof of whole-PPO invariance or profitability. Existing late-policy scales did not show an explosion; no present result selects this implementation.

Moving to decision-time transitions would require \(\gamma^{\tau}\) for a duration-tau transition and \(\sum_{k=0}^{\tau-1}\gamma^k r_{t+k}\) inside it to preserve the fine-step objective. Our generated check passes; simply summing rewards and applying one gamma is a different objective. This branch remains deferred.

Avoid trade-count/win/idle bonuses and redundant cost penalties without an explicit preference. They can reward activity rather than wealth, or charge an economic cost twice. Realized-only closing reward would remove the existing dense signal; no evidence currently selects that change.

## 6. Practical conclusion

There is room for principled reward design, but no evidence-supported claim that a more complicated reward will make this model profitable. The current economic reward arithmetic is defensible. The most relevant unresolved reward question is **objective alignment and its effect on policy learning**, alongside the broader unresolved existence of a learnable cost-inclusive market edge.

Retain the baseline; do not launch another reward, gamma, entropy or risk sweep from these descriptive counts. The single recommended follow-up is the bounded objective-alignment comparison design described in [next_decision.md], with **High** thinking level. No renewed user permission is required for already authorized design work, but this report does not pretend a scientifically matched experiment has already been specified, implemented or trained. No profitability gate, OI coverage rejection or earlier market conclusion is relaxed.

Verification scope: source/mathematical review and independent saved-result recomputation. Not a new independent exchange ledger audit, model replay, statistical confirmation or production certification. Prior root/registry bytes are preserved in [baseline_mapping.json](baseline_mapping.json).

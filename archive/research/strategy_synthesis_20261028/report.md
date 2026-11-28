# BTCUSDT research synthesis and decision map

28 October 2026. Research review only. Forty distinct papers are mapped in [literature_matrix.md](literature_matrix.md), with reading depth and applicability limits. Existing reports and selected implementation contracts were inspected; experiments were not rerun. No market payload, protected outcomes, model inference, new fit, collector or live order was used for this synthesis. The approved CLOSE experiment continues separately.

## Assessment

The objective is a potentially profitable, rigorously assessed strategy, not preservation of PPO. Research beyond PPO is warranted. However, the evidence does **not** identify a replacement algorithm that is likely to make the current recipe profitable merely by substitution.

The strongest current assessment is a combination of **weak or unstable executable signal, mismatch between signal horizon and trading decisions/costs, and imperfect learning of that task**. This is an evidence-based prioritization, not an identified causal decomposition. Market drift is plausible, but “the model learned a profitable strategy and only later failed because patterns changed” contradicts the tested apparent-fit result. No evidence establishes a universal two-to-three-month regime clock.

There is useful positive evidence: the learner can solve a supplied CLOSE cue, some earlier supervised strategy observations were positive, and published market studies demonstrate predictive structure. None yet supplies a robust deployable BTCUSDT candidate at our costs. Continuing research is worthwhile when a study can discriminate a new explanation; repeating broad optimizer sweeps or merely finding more favorable papers is not progress.

## Local evidence that changes the decision

| Evidence | What it establishes | What it does not establish |
|---|---|---|
| [v126 apparent-fit readout](../../versions/version4.126_fit_readout_recovery/conclusion.md): all 36 preselected fitting-window PPO streams and 36 reused later streams negative; fitting streams have 195–321 trades | Failure is already present in the tested fitting chronology, not confined to subsequent dates | Not exact training-rollout performance: frozen final RMS, selected windows, flat/reset account and long inference differ from random 1,024-bar episodes. Does not uniquely diagnose underfitting |
| [v174 frontend comparison](../../versions/version4.174_evaluation_only_recovery/result_closure/report.md): all 72 policy streams net negative, 71 executed-price gross negative; NO_CONSISTENT_FRONTEND_IMPROVEMENT at 1,048,576 steps | Replacing the registered custom frontend with the matched simple frontend did not rescue this recipe; fees alone do not explain all these losses | Gross already contains execution-price friction. This is neither a frictionless edge test nor a rejection of all simpler learners |
| [v96 neural transfer](../../versions/version4.96_neural_transfer_readout/README.md): positive supervised apparent fit, all 18 real neural outer fold/seed MSE skills negative | Forecast transfer is a separate, demonstrated weakness for these neural recipes | Negative MSE skill does not prove no profitable tail selection or no direct policy-learning solution |
| [v186 generated CLOSE comparison](../../versions/version4.186_resource_admission_recovery/report.md): all three signal seeds learn, 99.21–100.02% reference-gap capture | This PPO implementation is capable of learning the supplied short-horizon control mapping | The fixture supplies a clean cue and short episodes. It does not establish discovery of a noisy market cue, general convergence, or BTC profit |
| [v175 saved trade audit](../../versions/version4.175_saved_trade_audit/report.md): 78.32% of exits by bar 48; cooldown occupies 44.88–75.53% of rows | Task restrictions materially affect available decisions; “minimum hold” is not what its name suggests | Descriptive occupancy is not proof that removing cooldown or extending positions improves economics |
| [v54 tree robustness](../../versions/version4.54_tree_robustness/README.md): 48 one-hour and 63 four-hour Tree60 trades have positive stress-cost bps totals, but sparse folds and failed original screens | Some economically interesting observations exist; regime concentration was already examined | These are sums of constant-notional trade bps, not account returns or validated regime-filter profits. Removing five winners is a sensitivity, not a valid standalone rejection of positively skewed strategies |
| [v60 recency](../../versions/version4.60_tree_recency/README.md), [v65 calibration](../../versions/version4.65_mean_calibration/README.md), [v71 position-state](../../versions/version4.71_position_state/README.md) | A fixed 365-day recency treatment did not rescue Tree60; calibration and state continuation have already been tested with negative/support-limited outcomes | “Use recent data,” “calibrate scores,” and “account for positions” are not fresh untested solutions; their particular failures do not reject every adaptive model |
| [v156 data review](../../versions/version4.156_project_audit/data_review.md), [learning review](../../versions/version4.156_project_audit/learning_review.md), [v152 state diagnostic](../../versions/version4.152_state_budget_completion/report.md) | Daily EMA representation loss is real but its matched repair did not rescue economics; legacy grid defects do not describe active TRAIN; tested recurrent-state perturbations had low effect | Neither a repaired representation defect nor an inspected optimizer path proves the primary cause, or certifies all possible paths bug-free |

The positive Tree60 observations also have important subsequent opposing evidence. [v55 matched controls](../../versions/version4.55_tree_controls/README.md) found favorable joint timing/direction ranks but did not pass the stronger direction-at-fixed-times criterion. [v57 development transfer](../../versions/version4.57_tree_transfer/README.md) lost at both costs and had negative pre-cost gross; [v59 score reliability](../../versions/version4.59_score_reliability/README.md) did not support a stable higher-score/better-net ordering. These are not dormant validated candidates waiting to be deployed. Historical review-limit wording in v57–60 was subsequently reconciled as recorded in v74; it should not reopen completed scoped reviews.

Historical bugs remain distinct from unresolved hypotheses. Early settlement/account/instrument fixes and the later [false-gap correction](../../versions/version4.176_false_gap_correction/report.md) must not be rediscovered as still-unfixed explanations. The current CLOSE arms share that correction. Prior entropy, critic-weight, entry-weighting and recurrent-state results are not reset by this literature review. The [v74 consolidation](../../versions/version4.74_research_plan/README.md) is historical context; its old proposed-next sequence is superseded by subsequent completed work.

## What the papers add, including contrary evidence

**Predictable is not necessarily tradable.** Bitcoin fragmentation research finds strong very-short-horizon predictive structure while its tested default-fee taker results remain negative; execution and fee tier change the picture. This directly challenges the inference that better prediction automatically yields profit. [Albers et al.](https://arxiv.org/pdf/2108.09750)

**LOB findings are horizon-specific.** Stationary order-flow inputs can outperform raw-book inputs, but the reported stock-specific effective horizon is approximately two average price changes. Contemporaneous imbalance/price relationships also differ from advance predictions. Neither finding justifies appending sparse L2 aggregates to a 15-minute, hours-long strategy and expecting rescue. [Kolm et al.](https://onlinelibrary.wiley.com/doi/abs/10.1111/mafi.12413), [Cont et al.](https://arxiv.org/abs/1011.6402)

**The three HFT papers solve different tasks.** MacroHFT uses minute-scale features and specialist aggregation with long/flat positions and a lower paper commission. EarnHFT uses second-scale specialists, a minute router and a teacher; its main text/appendix costs require reconciliation, and zero-fee BTC/TUSD is not our account. DeepScalper studies Chinese futures and five-level books with a training hindsight bonus. They motivate specialization, context and auxiliary supervision, but published returns cannot be transferred to this project. [MacroHFT](https://arxiv.org/html/2406.14537v1), [EarnHFT](https://arxiv.org/pdf/2309.12891), [DeepScalper](https://arxiv.org/html/2201.09058v3)

Local MacroHFT/DeepScalper/EarnHFT archive closure/correction notes were also inspected as secondary code-investigation records. They warn about differences between papers and public implementations. Their statistical interpretations were not accepted wholesale, and no external implementation was independently reproduced here.

**Forecasting-first is a useful diagnostic choice, not a theorem.** Direct recurrent trading optimization and cost-aware financial control have precedent; a policy can optimize decisions without winning a standalone MSE benchmark. Conversely, successful trade execution or derivative hedging solves a supplied obligation and is not proof of discovering directional alpha. These comparisons prevent us from making “supervised forecast must pass first” an absolute condition on all RL research. [Moody & Saffell](https://pubmed.ncbi.nlm.nih.gov/18249919/), [trade-execution generalization](https://arxiv.org/abs/2307.11685), [Deep Hedging](https://arxiv.org/abs/1802.03042)

**Adaptation can fail even when drift is real.** Nonstationary MDP guarantees rely on controlled variation assumptions. Continual-learning research distinguishes losing capacity to fit new data from ordinary overfitting. On-policy experiments show that some proposed remedies fail and training improvements need not generalize. Our independently initialized historical fits do not yet demonstrate a sequential warm-start/plasticity problem. [Cheung et al.](https://proceedings.mlr.press/v119/cheung20a.html), [Dohare et al.](https://arxiv.org/abs/2306.13812), [Juliani & Ash](https://arxiv.org/html/2405.19153v2)

**Uncertainty can govern participation, but cannot manufacture direction.** Adaptive conformal methods concern coverage and adaptation, not a profitable decision guarantee. Coverage across all timestamps need not hold on only the predictions selected for trading. Their appropriate potential role is calibrating uncertainty or limiting participation after identifying a useful decision signal; not replacing one unvalidated confidence threshold with another. [Gibbs & Candès 2021](https://proceedings.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html), [2024](https://www.jmlr.org/papers/v25/22-1218.html)

**More sophisticated algorithms change a particular bottleneck.** SAC addresses off-policy entropy-regularized control; CQL addresses offline action-support/value problems; quantile RL models return distributions; model-based methods trade sample efficiency against dynamics error. None implies discovery of absent useful information. A Decision Transformer conditioned on a large desired return cannot certify that the data support actions earning it. See P07–P14 in the matrix. A generative market model must not be rewarded for exploiting its own forecasting errors.

**Foundation forecasting is a candidate benchmark, not a ready trading strategy.** Chronos/TimesFM address broad forecasting; the earlier linear-versus-transformer comparison uses different data and training conditions. These works are not mutually exclusive and none establishes BTC profitability. Before any use, training-data overlap, date cutoff, return rather than price-level skill, costs and a simple matched baseline would matter. [Chronos](https://arxiv.org/abs/2403.07815), [TimesFM](https://arxiv.org/abs/2310.10688), [Zeng et al.](https://arxiv.org/abs/2205.13504)

## Mathematical checks that constrain proposed solutions

### Economics and action choice

For a small price-taking strategy, a useful schematic is

`net wealth change = sum(position * price change) - execution costs - fees - signed funding`.

The exact ledger must decide where costs enter. Our recorded execution prices already incorporate slippage; subtracting it again is wrong. If price is a martingale relative to available information, positions are predictable and integrable over a finite horizon, funding is zero and costs are nonnegative, the expected price component is zero. Changing SL/TP, leverage or the number of actions alone cannot create positive expected net wealth under those assumptions. This is a conditional mathematical observation, **not** a claim that BTC is a martingale. Carry, liquidity provision and predictable returns provide different possible cash-flow mechanisms.

For an illustrative fixed-outcome trade, `E[net] = p*G - (1-p)*L - c`, so break-even requires `p > (L+c)/(G+L)`. At the current minimum distance floor, SL=75 bps and TP=150 bps. Two taker fees total 10 bps, giving 37.78% in this deliberately simplified example. Actual fills, mixed maker/taker exits, slippage, trailing, discretionary close, funding and variable payoffs invalidate treating that number as the real strategy's required win rate.

The correct sequential comparison is `Q_net(observation, account, action) - Q_net(observation, account, WAIT)`. WAIT has future option value; it is not universally a zero-valued alternative. The practical design target is useful net action advantage with uncertainty and realistic feasibility, rather than maximizing how often the model predicts a direction.

### Time scales and credit assignment

At 15-minute bars, gamma=.999 has a reward-weight half-life of about 692.8 bars / 7.22 days. With lambda=.95, GAE residual weights have a half-life of about 13.25 bars / 3.31 hours. At 48 bars, gamma^48 is .9531 while (gamma*lambda)^48 is .08126. The 48-bar cooldown is 12 hours; a 1,024-bar training episode spans about 10.67 days. These numbers reveal several interacting time scales, not a newly proven bug. Value bootstrapping means GAE does not simply ignore everything after three hours. [GAE](https://arxiv.org/pdf/1506.02438)

Only roughly 2.3% entry-eligible transitions in earlier 1M fits means far fewer fresh entry choices than nominal steps. Reusing 73,133 fit rows over 1,048,576 transitions is about 14.34 row-count equivalents, not 1M independent observations. Distinct paths, account states and updates matter; this ratio is not an effective-sample-size estimator. Earlier entry-actor intervention failed, so merely masking more rows is not newly supported.

An event-time formulation is conceptually possible, but skipping blocked bars requires the accumulated discounted rewards and a discount gamma^delta_time for the next decision, with correct terminal/bootstrap semantics. Applying gamma once per trade changes the objective. This alternative remains conditional research, not an implementation recommendation today.

Without active clipping or shaping and with positive equity, undiscounted log rewards telescope: `sum(100*log(E[t+1]/E[t])) = 100*log(E[T]/E[0])`. Discounting, normalization, clipping and expectation over stochastic paths change the optimization objective. Expected log growth is not identical to expected terminal money or a hard drawdown constraint. The scoped [reward pipeline audit](../../versions/version4.68_reward_pipeline/README.md) does not justify calling these design choices arithmetic defects.

### Drift, observability and uncertainty

Suppose a feature pattern has expected return +20 bps in context A and -20 bps in context B. Mixing them can cancel the apparent signal. Context conditioning helps only if context is observable before acting and its relationship persists long enough to exploit after costs. A hindsight label constructed from the subsequent price path is not deployable context. Changes in feature distribution `P(x)` alone do not prove changes in `P(future return | x)`.

The current features already contain multiple trend/volatility timeframes. Adding a “regime feature” is not automatically new information. A real new hypothesis would identify which conditional decision relationship is missing, and compare one fixed context-dependent decision treatment with an otherwise matched context-agnostic treatment. It must not simultaneously change learner, reward, window, features, costs and exits. Existing v54 context descriptions and v60 recency failures are starting evidence, not fresh proof of adaptation value.

### Statistical support

Thirty trades is an engineering floor, not evidence of adequate precision. As a toy IID illustration, a 100 bps standard deviation and a desired 95% mean interval half-width of 5 bps require roughly `(1.96*100/5)^2 = 1,537` observations with known variance. Real returns are dependent, nonnormal and selected; this is neither a project power calculation nor a required trade count. Seed repetitions and exact reloads do not multiply independent market support.

Previously consumed development windows cannot become confirmation again by changing the model name. Report chronology, uncertainty and all registered failures; reserve genuinely untouched evidence for a frozen candidate. Repeated selection remains a risk even when every individual implementation is correct. [Agarwal et al.](https://arxiv.org/abs/2108.13264), [Bailey et al.](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf)

## Ranked unresolved questions

1. **Does accessible information support decisions with positive net value at a feasible horizon?** Highest decision value. Weak transfer, negative executed gross and positive-but-sparse earlier leads all bear on this. It is not answered by classification accuracy, a larger network or more epochs.
2. **Does the trading task waste or suppress that value?** CLOSE is being tested now. Cooldown, stop distances and trailing freeze affect opportunities, but their effects cannot be inferred from occupancy percentages alone. Change only one decision capability at a time after this comparison.
3. **Is useful information conditional on causal context and time?** Plausible and partly supported by descriptive concentration, not established as the primary cause. Distinguish genuine conditional drift from changing volatility, selection and sampling noise; do not choose a universal retraining interval.
4. **Does learning fail to extract an otherwise available decision signal?** Synthetic success narrows the question but does not solve noisy market learning. Apparent-fit PPO failure keeps this open. Simple-frontend, risk-state, entry-weight and recurrent-state studies reduce the priority of repeating those exact treatments.
5. **Is the deployment information/execution setup appropriate?** TRAIN ends in 2023; eventual contemporary confirmation is essential. Short collected L2 history did not support the required claims. Market-making or cross-venue strategies require different data, execution and operational capabilities. No collection restart or protected access is authorized by this review.

These are not numerical causal probabilities. More than one may be true.

## Recommended direction beyond the present recipe

The proposed organizing method is **economics first, causal context where justified, selective participation, and sequential control only where it adds measured value**. This is a research design principle, not a claimed new profitable algorithm.

| Route | Why it might help | Condition before spending on it | Current decision |
|---|---|---|---|
| Complete matched PPO CLOSE study | Tests a currently absent sequential capability with paired costs/observations/objectives | Already authorized; fixed gates and all outcomes must be retained | Highest priority existing science |
| Low-capacity, cost-aware conditional decisions / abstention | Separates information and selection from a complicated policy-learning loop | Identify a new mechanism beyond v53–73; observable context, matched comparator and untouched future evaluation design | Conditional research direction, not an automatic new tree/calibration sweep |
| Causal adaptation / periodic refit | Could track a relationship that demonstrably changes | Evidence of a learnable local relationship and transfer deterioration; compare fresh versus updated models with matured labels | Conditional; no arbitrary 2–3-month retraining rule |
| Direct recurrent utility optimization or event-time control | Could better align useful decisions and economics | A particular objective/credit bottleneck not already answered; exact cost and elapsed-time semantics | Lower priority until current capability result |
| CQL / distributional Q / Decision Transformer / SAC | Different estimation, support or control properties | Diagnose the matching bottleneck and show the required data support | Do not launch an algorithm sweep |
| Foundation forecasting or learned world model | Potential representations / sample efficiency | Temporal overlap audit, simple benchmark and decision-cost relevance | Postpone; no proof that scale creates an executable edge |
| Market making / cross-venue lead–lag | Spread income or fast information transmission | Venue-specific queue/fill/latency data, fee structure and infrastructure | A different project capability, not a quick fix to this OHLCV agent |
| Hedged carry or slower diversified strategies | Alternative economic source and potentially different cost/horizon balance | Explicit instruments, capital/margin constraints and relevant objective | Worth conceptual comparison; outside current single-perpetual experiment |

For market making, expected economics conditional on a fill are spread capture plus any rebate minus fees, adverse price movement and inventory/hedging cost. A passive fill is not a free taker trade. Inventory-aware quoting in a model is not evidence of manipulation or a way to infer individual market makers' intentions from candles. [Avellaneda–Stoikov](https://math.nyu.edu/inmemoriam/avellaneda/HighFrequencyTrading.pdf)

Hedged carry has a distinct cash-flow mechanism, but basis, funding, leverage, margin and capital constraints matter. The old v30 post-settlement directional trade was mostly price driven; it was not a replication of hedged carry. [BIS Crypto Carry](https://www.bis.org/publications/working-paper-1087-crypto-carry), [Makarov–Schoar](https://www.fmg.ac.uk/sites/default/files/publications/DP782.pdf)

## One immediate next task and conditional branches

**Task:** Complete and interpret the already approved matched PPO CLOSE comparison.

**Objective:** Determine whether learned discretionary closing improves the whole sequential strategy, including changed later entries, and whether any improvement clears the unchanged absolute economic gates.

**Priority:** High. **Thinking Level:** High for this registered readout; Extra High is appropriate if subsequently designing a new causal comparison across economics, adaptation and optimization. **Training required:** Only the already approved running fits. **Code changes:** None proposed by this synthesis. **Approval:** Existing approval covers completion; no new launch permission is requested.

The [current protocol](../ppo_close_comparison/protocol.md) and [evaluation implementation](../ppo_close_comparison/evaluation.py) already preserve the evidence needed: per-seed/block/cost/mode net, DD, fees, signed funding, turnover, eligibility, occupied state, requested versus executed CLOSE, actions, probabilities, equity and trade ledgers. Read these first. Do not repeat model inference to answer questions recoverable from saved outputs.

| Fixed result | Next decision supported by it |
|---|---|
| Invalid / incomplete | Diagnose the concrete integrity or execution failure. No scientific verdict and no automatic recovery chain |
| Insufficient support | Report what was unavailable. Do not extend steps after seeing outcomes or turn lack of evidence into a profitability claim |
| NO_CONSISTENT_CLOSE_IMPROVEMENT | Close this exact capability/recipe/budget. Do not escalate to TP extension/cancellation or rewrite PPO as an assumed cure. Require a distinct economic-information hypothesis before another fit |
| IMPROVEMENT_WITHOUT_PROFITABILITY | Preserve useful relative evidence but do not promote. Use saved costs/exposure/timing to decide whether the residual problem warrants one new study |
| EXPLORATORY_DEVELOPMENT_CANDIDATE_REQUIRES_CONFIRMATION | Freeze the candidate and define independent confirmation under existing access gates; no live deployment or protected-data release follows automatically |

If additional description is genuinely needed after reading those tables, the smallest follow-on is a **saved-only time/exposure concentration summary of this new comparison**, without new models or market replay. Fixed native-step chronology and action/account fields are available. The traces do **not** contain the complete market feature vectors; a causal volatility/trend regime analysis cannot be invented from them. No profitable month/seed filter should be selected. Such a summary could localize loss and intervention effects, but cannot establish concept drift, missed counterfactual trades or the benefit of adaptation. Do not run it if the fixed readout already answers the decision.

Only after that decision should a new narrow context/cost experiment be specified, if justified. A change must name the new economic hypothesis, the old experiments it does not duplicate, one treatment, matched comparison, measurable rejection criterion and feasible chronological evidence. The present report deliberately does not authorize or queue a matrix of alternative algorithms.

## Research continuation without an endless search loop

Continue the economically relevant reading branches and preserve negative evidence. Before each new study ask: what decision changes if it passes or fails, what assumption makes this method relevant here, and what existing artifact cannot already answer it? A rejected hypothesis is useful only if it changes the subsequent allocation of work.

Retire a tested recipe when its registered question is answered negatively; require changed evidence for reopening it. Do not search until some posthoc slice becomes positive. If no credible accessible economic mechanism survives, the correct conclusion is that this recipe has no established case for further compute, even though profitable trading in general is not proven impossible.

## Scope and review status

This synthesis has primary-agent source and arithmetic checks, **not an independent scientific replication or independent review**. Earlier independently reviewed results retain their original scope. No new performance numbers were generated. Literature abstracts were used only for the high-level claims marked in the matrix. Failed full-text access and differences between paper versions are disclosed. Source-specific citation links and local evidence links support the conclusions; the numerical illustrations are saved in [arithmetic.json](arithmetic.json).

# Matched PPO CLOSE comparison — completed readout

28 October 2026. All six registered fits and 96 evaluation passes completed. Last worker parent receipt: 21:42:48 Asia/Colombo. No owned Python controller/worker remained when checked; the user-visible monitor was left open. The completion-check automation was deleted after readout completion.

**Registered decision: NO_CONSISTENT_CLOSE_IMPROVEMENT.** Training and evaluation support gates pass. Only seed42 passes the relative improvement gate; seeds43/44 fail. Absolute profitability gate fails. This closes the exact capability/recipe/budget comparison, not the possibility of profitable trading in general.

Sources: [saved result](../run_after_io_fix/result.json), [protocol](../protocol.md), [primary saved verification](verification.json), [execution/resource checks](execution_checks.json). Original run outputs and source bytes are unchanged. This is primary verification, not an independent reviewer verdict or independent model replay. The protocol requires saved-result verification and explicitly does not presume a broader independent review; that optional scope is not claimed as passed.

## Primary economic comparison

Each cell below sums three separately initialized 10,000-USDT development accounts, deterministic/base-cost evaluation. These are sums of account PnL, **not one compounded return**. Differences are descriptive; arithmetic allowances are not confidence intervals.

| Seed | CLOSE OFF net | CLOSE ON net | ON minus OFF | Relative gate |
|---|---:|---:|---:|---|
|42|-4,479.38|-2,407.56|+2,071.81|Pass|
|43|-3,706.46|-3,592.23|+114.23|Fail: only one block improves beyond allowance; block1 DD worsens too much|
|44|-3,190.75|-3,449.04|-258.29|Fail: aggregate worse, only one block improves beyond allowance; block1 DD worsens too much|

All **72/72 policy streams have negative net**, including both action modes and both cost levels. All **72/72 executed-price gross** values are negative too. This gross quantity is net plus fees plus signed funding and already embeds execution-price friction; it is not a frictionless price forecast test. Fees matter, but commissions alone do not explain these evaluated losses. No seed/window or gate was selected after observing results.

| Seed/arm | Primary trades | Executed discretionary CLOSE | Fees | Signed funding paid | Worst primary block DD |
|---|---:|---:|---:|---:|---:|
|42 OFF|774|0|1,569.16|19.14|19.71%|
|42 ON|501|3|1,075.73|-50.80|11.48%|
|43 OFF|785|0|1,631.02|-3.21|17.35%|
|43 ON|816|155|1,724.15|28.50|14.94%|
|44 OFF|526|0|1,121.31|-32.17|13.58%|
|44 ON|801|152|1,680.64|5.88|14.43%|

Negative funding means a receipt. Drawdown maxima are per block, not a combined account curve.

Seed42 improves while executing only three discretionary closes, with fewer entries and lower fees. This **cannot isolate good exit timing as the cause**. Enabling CLOSE changes training trajectories, learned entry behavior, action aliases and future account states. The comparison intentionally tests the whole capability package; it does not hold entries or recurrent states fixed after treatment.

Across all three seeds/blocks at base costs, deterministic OFF totals -11,376.59 on2,085trades; deterministic ON -9,448.84 on2,118trades/310closes. Sampled OFF totals -11,386.02 on2,337trades; sampled ON -17,868.27 on3,445trades/3,075closes. Each total sums nine separately reset accounts. One sampled path per stream is not the expected stochastic-policy return. The sampled behavior is consistent with costly frequent management, but does not identify entropy as the causal fault or justify repeating closed entropy sweeps.

## Learning support and verification

Six exact1,048,576-step endpoints,64updates each,5,120Adam calls each:6,291,456retained/current fit transitions and30,720Adam calls in the scientific comparison. ON training has31,380–32,216eligible and54,148–55,927occupied transitions; OFF has24,021–24,681eligible and272,805–280,494occupied. All exceed fixed4,096floors. Frequent ON training closes establish that the action was exercised; they do not establish correct market decisions.

Verified 72unique policy streams,18exact reload repeats and6HOLD references; all reach their registered full horizons. Saved traces, ledgers, rewards/equity, fees/funding/turnover/drawdown, entry and CLOSE alignment reconcile under unchanged tolerances. All model/normalizer file identities, job contracts, initial-weight digests and common reset-ordinal prefixes check. The verifier checks24,281trade records including repeats; repeats are not independent economic observations. It reuses the registered pure accounting/classification functions and adds endpoint, receipt, resource, lineage and conservation checks. It does not import models, instantiate an environment or re-run inference.

Two retained seed42 fits keep their original contract; four new fits use the current contract. Saved source/runtime hashes pass. Earlier three failure inventories remain unchanged (11/14/46files). All13,964saved resource observations satisfy recorded limits. Artifact footprint at verification~136.5MB, below4GiB. Actual comparison work8,186,656transitions; carried-work transition/Adam caps also reconcile. Final recorded execution clock37,278.94active seconds includes prior attempt debit; cooling2,400seconds, memory wait60seconds. No elapsed-time termination or additional attempt was introduced by readout.

Frozen tensor/RNG behavior and initial tensor equality retain authenticated runtime assertion/digest scope; this saved-only check is not an independent tensor reload. Raw market payload was not reopened. Reserved TEST/September remain untouched. Current run status retains its original `complete_pending_final_review` bytes; this successor report/receipt records the now completed primary final verification without modifying completed artifacts.

## Research conclusion and one next task

The synthetic supplied-cue success remains valid, but it did not translate into consistent market improvement for this registered CLOSE treatment. This adds market evidence against “missing CLOSE is the sufficient fix.” It does not prove all discretionary exits are useless or identify a single PPO bug. Earlier frontend, neural-transfer, reward/optimizer and recency findings retain their scopes.

**Do not launch a larger PPO run, expand to seven actions, or tune cooldown/SL/TP from this result.** No evaluated candidate is ready for confirmation or deployment. The fixed readout already distinguishes costs, trade support and behavior sufficiently for this decision, so another generic saved-trade audit is not queued.

**Recommended next task: a narrow decision-value feasibility design, with no new fit or market replay.** Determine whether a useful cost-inclusive entry/continuation target can be specified and evaluated without repeating v17/v53–73 or the recent age1 CLOSE screen. Use the [focused literature review](../../strategy_synthesis_20261028/focused_review.md) and those original artifacts. Specify one observable decision, horizon, matured target, incremental costs, and how future opportunity/account effects are handled. Require a matched comparator and an explicit REJECT outcome if available data/contracts cannot answer a genuinely new question. A simple rule/forecaster, direct decision learner or RL can then be selected by that question; preserving PPO is not a requirement.

Priority High; Thinking Level Extra High because the design must separate information from sequential control and avoid invalid counterfactual targets. Training required: No. Production changes: No. Expected evidence: one implementable nonredundant hypothesis/comparison, or a documented rejection before spending compute. This report proposes that single design task; it starts no follow-up experiment or training.

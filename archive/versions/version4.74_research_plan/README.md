# Consolidated research decision — 2026-10-07

## Outcome and scope

The objective remains a demonstrably useful, potentially profitable Binance
BTCUSDT USDT-M Futures strategy, preferably using RL where sequential control
adds value. No currently accepted candidate meets the project's promotion
requirements. There is no demonstrated single code fix that will make it profitable.

This version consolidates source inspection, prior experiments and review
receipts. It is a planning audit: no new fitting, market replay, protected-outcome
access, collector restart or production change. Historical tests quoted here
were not rerun. The latest implementation suite previously passed 374 tests
(v4.73); that establishes tested behavior, not trading profitability.

Read the detailed [RL audit](rl_audit.md), [data/execution audit](data_audit.md),
[experiment/review ledger](evidence_audit.md), and the
[implementation plan](../../docs/superpowers/plans/2026-10-07-research-recovery.md).

## What the evidence actually says

| Question | Evidence | Conclusion and limit |
|---|---|---|
| Did real implementation defects exist? | v4.6–4.11 corrected transition/settlement behavior, account normalization, episode boundaries, instrument and funding contracts. | Yes. These historical repairs did not establish profitability; do not describe them as still unfixed. |
| Is the current reward/PPO arithmetic broken? | v4.68 joins economic rewards, normalization, GAE, recurrent losses and actual Adam steps, including independent calculations and injected-error checks. | No new defect on covered paths. This is not an exhaustive proof or a successful learning test. |
| Are costs important? | Earlier matched economic diagnostics show small gross edge consumed by fees/crossing; v4.11 scheduled 2M evaluation was -17.45% with execution costs, +6.16% without them (funding retained). | Costs materially affect these recipes. Different counterfactual trajectories are not an additive cost decomposition; removing real costs is not a fix. |
| Did tuning entropy, masking, or critic weight rescue PPO? | v4.12 three paired seeds give mixed changes and all negative final returns; v4.13/v4.14 pilots worsen their baseline. | Those tested interventions have no promotion case. They do not rule out every RL formulation. |
| Can the current neural learner learn a simple signal reliably? | v4.33 immediate-cue PPO fails its gate; correct-action probabilities remain near 1/3. v4.37 direct labels improve discrimination but not the confidence gate. | A meaningful sampled-policy learning control remains missing. Connected gradients and moving weights are insufficient. |
| Do current supervised forecasts transfer? | v4.73 all 12 frozen mean trees have positive apparent-fit skill but negative later calibration and outer skill. Pooled outer skill is -3.21% at 1h and -6.43% at 4h versus the fitted-label mean. | This tree recipe fails to transfer. It does not diagnose neural capacity or distinguish weak signal, overfitting, temporal change and sampling effects. |
| Were positive observations robust enough? | v4.65 4h positive pooled net fails fold support; v4.66 removing five winners loses money; v4.71 state continuation reverses the calibrated 4h result. | A few profitable cells cannot establish robust economics. Constant-notional bps sums are not account percentage returns. |
| Is more L2 data the missing proven fix? | Short live sample fails its quality/support gate; old historical band-depth experiments did not pass economic screens. | Insufficient data for those L2 claims, not proof that all order flow is useless. No new collection is needed for the next synthetic/code work. |
| Does later research describe the production agent? | Main config remains v4.11 with maker1/taker4 bps; user-reported account rates are maker2/taker5. Later studies use delayed entry, different horizons/actions and costs. | There is no completed bridge from research to a deployable RL candidate. Lower old fees are optimistic, so correcting them is not a likely profit rescue. |

## Ranked remaining explanations

1. **Weak useful forecasting outside fitted periods**, strongly supported for
   the tested trees and consistent with failed economic screens. Whether the
   neural representation learns a better signal remains untested fairly.
2. **Trading costs exceed the useful gross edge** in many tested policies.
   Both prediction quality and trade selection/holding behavior matter.
3. **Insufficient useful PPO learning**, a credible unresolved design problem:
   weak easy-cue confidence, sparse eligible entries, delayed rewards and
   policy/value interactions. The local optimizer checks do not prove a cure.
4. **Task and deployment mismatch**: same-close fills, simplified TP execution,
   offline end-of-session information, entry-only actions, changing cost/target
   definitions and a partly hidden stop state. These require explicit contracts;
   this audit has not reproduced each as a causal source of losses.
5. **Data support, temporal change and model complexity** remain plausible.
   Neither “too few features” nor “too many layers” has been isolated as the cause.

This ranking is an assessment of evidence and decision value, not probabilities
or mutually exclusive causal shares. Multiple causes can coexist.

## What was missed, and what was already closed

- The original `version4.34_gradient_attribution` has a protocol but no executed
  full/clipped, full/unclipped, actor+entropy/clipped counterfactual study. The
  separately named synthetic gradient report and v4.68 do not complete it.
- v4.57–60 scoped reviews **are complete** in v4.62's
  `prior_review_resolution.md`. v4.62 itself is closed by the later v4.63 review.
  v4.73's inherited wording about v4.60 is superseded by this correction;
  pinned history is preserved.
- Other genuine missing review receipts are listed in `evidence_audit.md`.
  Record them as outstanding until their precise scope is checked; do not
  silently treat a usage-limit interruption as a review pass. Review only the
  dependencies of the next claim first, then close the remaining ledger.
- Root `README.md` still advertises the already completed entropy comparison
  and a routine 2M/evaluate workflow. `evaluate.py` can open the reserved test
  without the later research eligibility gate. Correct this launch guidance and
  enforce prospective data-access policy before new market work.

## Chosen sequence and finite boundaries

**First work package: integrity and the unresolved learning control.**

1. Publish current research/data-use status and enforce protected-data gates.
   Reconcile pending review receipts without changing pinned historical reports.
2. Complete the one unexecuted v4.34 clone-only experiment: six saved models,
   four minibatches, two modes and three variants = **144 discarded clone steps**.
   No market training and no hyperparameter choice based on displacement alone.
3. Run one registered immediate-cue learning-curve study: existing custom and
   flat signal arms plus custom-null, seeds42/43/44, exactly65,536 transitions
   each, **589,824 total**. Preserve the v4.33 reduced-batch recipe; this tests
   a bounded learning-budget extension, not the full production configuration.
   Final signal gates: accuracy>=90% and mean correct-action probability>=0.8
   on fresh generated streams for every seed. Null accuracy/probability must
   stay<=0.38. These are engineering controls, not market significance tests.
   Maximum six active compute hours for this learning study including its
   evaluations/replay; stop at a completed update or evaluation vector step. Incomplete
   runs are inconclusive, not failed algorithms. Preserve5h/20min cooling.

The default action after a failed gate is to close that recipe and explain the
result. Do not extend the budget, add layers, change seeds or relax thresholds
automatically. If both signal policies fail, the common learning setup is the
next question; if only custom fails, the custom recipe is the narrower suspect.
If both pass, it establishes immediate-cue learning only.

**Conditional subsequent milestones, each with a separate frozen protocol:**

4. Pass a production-aligned delayed/entry-sparse economic positive control.
   Define timing, available state, fees, funding, actions and boundaries first.
   Compare rule/oracle, HOLD/null, simple recurrent and custom policies on the
   same fixtures. Future data-end information must not enter a live observation.
5. Do a matched neural fit-versus-chronological-development comparison, then
   one bounded RL economic comparison only for a coherent candidate. Use the
   same features, target, opportunity grid and costs across relevant baselines.
   Supervised tree success is not a universal prerequisite for RL; each route
   must supply its own evidence. Adding layers is a conditional capacity test,
   not the current recommended intervention.
6. If a frozen candidate passes its declared development criteria, establish
   independent interval eligibility, dependence-aware uncertainty and realistic
   paper execution. No test/September release is implied by this plan. A
   failed confirmation retires the exact candidate rather than becoming tuning data.

An optional single smaller-tree experiment (2-leaf versus frozen7-leaf,
other choices unchanged) is lower priority. It is a different hypothesis from
RL learning and must not start an unlimited threshold/window/depth search.
It needs its own budget and economic gate; lower MSE or all-HOLD alone is no win.

## Definition of progress and stopping

Progress means eliminating a decision-relevant uncertainty, reproducing and
fixing a defect, or passing a preregistered learning/economic gate. It is not the
number of versions or training hours. The first package has a finite endpoint;
later work is conditional and is not an automatic commitment to more runs.

A usable final output would include a frozen model/normalizer pair, causal
feature builder, realistic execution/accounting contract, reproducible report,
independent evaluation and paper-operational evidence. None currently exists as
a demonstrated profitable whole. There is no supported “one month” or fixed
number-of-implementations guarantee.

**No user training command is required now.** This turn completes the requested
audit and plan. The implementation plan's future commands are not yet available.

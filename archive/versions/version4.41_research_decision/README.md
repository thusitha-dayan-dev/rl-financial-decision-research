# v4.41 — research evidence synthesis and next implementation decision

This is a read-only evidence review and a prepared next-comparison design.
No model was fit, optimizer ablation run, trading configuration changed, or
new data stream started in this version. The live collector remains separate.
The objective remains a model with reproducible, costs-adjusted trading value.

## Decision

There are optimizer questions still untested. Do not say the optimizer audit
is exhaustive or that the original RL failure has one established cause.
However, the current evidence does not make another optimizer sweep the next
best implementation. Supervised and fixed-rule market diagnostics also fail
to show stable costs-adjusted performance, without using PPO's optimizer at all.

The selected next implementation is a **paired target/execution alignment
comparison** on existing TRAIN data: fit the same fixed-horizon predictors
to the price interval that the delayed trading simulation actually executes,
against a newly fitted original-target baseline with identical purged rows.
The limited design is in `next_comparison.md`. It is prepared, not run.

This is motivated by a concrete mismatch in the previous diagnostic, not by
choosing a favorable result: v4.27 fits return from close[t] to close[t+h], but
its execution payoff is from close[t+1] to close[t+1+h]. Its README already
disclosed this limitation. It is not a newly discovered hidden production bug,
nor proof that alignment will produce positive returns. The older undelayed
gross forecast results were weak too, so expectations must remain restrained.

## Optimizer coverage: completed versus missing

| Question | Existing evidence | Remaining limitation / priority |
|---|---|---|
| Reward/GAE sign, terminal masks, recurrent padding and actual updates | v4.13 entry-credit audit on market TRAIN; v4.38 synthetic arithmetic and exact update replays | Tested paths/endpoints only; not every historical training step |
| Actor gradient connectivity and actual Adam movement | v4.34 synthetic decomposition; v4.38–40 exact parameter/optimizer replays | Does not imply useful or sufficiently fast learning over a full run |
| Entropy coefficient | v4.12 three paired training seeds; mean validation delta -.170 pp, mixed signs | Lower entropy did not resolve losses; not a complete entropy schedule search |
| Dropout | v4.8 one market seed; v4.37 two paired synthetic seeds | No stable remedy demonstrated; early/long-run dynamics remain limited |
| Action-irrelevant actor samples | v4.13 mask pilot and entry-credit checks | Masking works mechanically but pilot return worsened7.299 pp; one training seed |
| Entry-focused critic weighting | v4.14 pilot: critic metrics improved, return worsened6.960 pp | Better target fit did not translate into better net return |
| Critic route into shared extractor | v4.39 paired local intervention | Small probability gain, mixed accuracy; not separate-extractor full training |
| Shared Adam memory | v4.40 same clipped gradients, fresh shared state | One-step combined moments+age reset; first/second moments and step age not isolated |
| Full loss with versus without global norm clipping | **Not completed as the earlier protocol specified** | `version4.34_gradient_attribution` contains only `protocol.md`; the completed similarly named synthetic study is a different, narrower experiment |
| Actor+entropy-only versus full-loss cloned Adam step | Proposed in the same unexecuted protocol | v4.39 only blocks the shared critic route, retaining critic-exclusive gradients/clipping; not equivalent |
| Learning rate, Adam epsilon/betas, weight decay, minibatch size/epochs | No completed controlled sweeps established by this review | Possible sensitivities, not demonstrated bugs. Current PPO uses configured constant LR3e-5 and weight_decay1e-4; unused schedule helper functions are not evidence of an active schedule bug |
| Early-training trajectories, learning budget, full shared/unshared architecture | Final synthetic checkpoints and short/full market comparisons provide partial coverage | Two synthetic seeds and endpoint-local probes cannot rule out early learning problems or slow convergence |
| GPU/CPU numerical behavior and restart equivalence | Existing artifact/runtime and resume checks, synthetic probes on CPU | No broad numerical-platform equivalence proof; resumed environment/RNG paths may differ |

The unfinished protocol is a real coverage gap, not a completed result. It is
lower priority now because v4.13's96 market minibatch/mode decompositions had
no global clipping, and the older full-project market probe clipped only1/8
windows mildly. Synthetic clipping observations cannot replace those market
measurements. Revisit a bounded clipping/Adam comparison if a relevant new
market recipe exhibits sustained clipping or fails an easy learning control.
Do not infer that clipping can never matter earlier in training.

No confirmed optimizer correctness defect requiring a production patch was
found in this review. "Further optimizer experiments exist" and "they must all
be completed before market research can progress" are different claims; only
the first is supported.

## Combined market evidence

Each row preserves its own units and scope. These are not mutually comparable
estimates of one strategy, and cannot be averaged into an expected profit.

| Evidence | Result | Implication for the next decision |
|---|---|---|
| v4.15–16 current60/history/risk features, native exits | Fixed Ridge and Tree recipes negative across scoring folds; extra context did not pass screen | No demonstrated stable net edge for these recipes; this does not prove all features/history useless |
| v4.17 frozen-signal exit/cost changes | Ridge no-execution-cost returns +1.68/+1.82/+3.11%; native -10.72/-9.20/-7.21%. Cap48/no-trailing did not rescue it | Execution costs matter, but free execution is not a production solution. Exits/costs also alter subsequent paths |
| v4.21 observed displayed liquidity | Ordinary USD2400 immediate book-walk median .00597bps/side; taker fee5bps/side; 1s adverse-move p99 about1.9bps before fees | Native crossing may be conservative in that day; achieved fills, stress gaps and maker fills remain unmeasured |
| v4.22 zero crossing but retained fees/funding | Ridge -1.24/-2.29/-.56% folds; Tree +1.41/-5.92/+.97% | Lower crossing alone did not establish stable net profitability |
| v4.23 optimistic-cost relabel/refit | All real model/fold matched-cost cases negative at0x and0.1x crossing | Refit under cheaper execution did not solve tested native-exit signals |
| v4.24–26 fixed horizons, denser phase-balanced samples | Density improved MSE17/18 and fee-only hurdle13/18; no model/horizon positive after fees in every fold | Sampling matters, but improvement is not demonstrated edge; v4.25 stride4 was confounded and superseded |
| v4.27 nested Trade/HOLD | 13/18 real outer cases HOLD; all5 trading cases lose | Limited threshold filtering failed, with a documented label/execution timing mismatch still unresolved |
| v4.28–29 breakout/volume | Pooled +4.43bps/trade at1bp crossing, -3.57 at5bps; two losing folds; low-cost sign reverses without largest winner | Not a stable promoted candidate; volume ablation executed identical trades, so it was not an independent positive component |
| v4.30–32 settled funding timing | Pooled +17.38/+9.37bps at1/5bps crossing,95 trades; first fold loses; tail-sensitive and failed gate | Preserve as unconfirmed separate research lead. Positive PnL largely price movement, not net funding receipts |
| v4.35–36 new L2 data pipeline | Timing/quality defects corrected; frozen62-bar export too small for model evidence | Genuine new diagnostic input fixes, not explanation of original PPO loss. Collection can continue independently |

Fees remain the user-reported maker2bps/taker5bps per leg. Taker-only delayed
comparisons must not silently use maker fees; displayed spread is not total
trading cost. No claimed historical fee-tier authentication or fill calibration.

## Findings that must not be overstated

- Confirmed old code/data defects and later diagnostic defects have different
  scopes. Fixing the L2 reader or phase sampling does not establish why the
  original RL model lost money.
- Synthetic cue learnability does not establish a market-predictive signal.
  Correct retrospective advantage/PnL correlation is not forecast skill.
- These TRAIN folds have been repeatedly examined. Validation was used by
  earlier PPO comparisons; it is not untouched. Protected test and gated
  September confirmation remain unopened in this work.
- A conservative all-fold-positive screen is a research rule, not a law that
  all viable strategies must satisfy. Its failure does not prove no edge exists.
- Three or four days of live15-minute snapshots provide operational and initial
  feature evidence; overlapping long-horizon labels and sparse funding events
  do not become a large independent profitability sample.

## Provenance and current work status

`scratch/v441_evidence_inventory.py` checked1,031 saved completion-artifact
hashes across13 accepted runs (v4.22–40 selected above), all matched. It also
records report/code fingerprints and confirms the old unexecuted optimizer
directory contains only its protocol. This is output-integrity verification,
not a fresh refit, metric recomputation or historical source-pin revalidation.

Older preparation READMEs can be stale: for example v4.12 still says training
has not begun, while its completed six-cell comparison is present. This review
uses completed comparison evidence, not that preparation sentence. No prior
artifact was rewritten to hide the historical discrepancy.

No model/production edits require a new test run in this version. The prior
code suite passed225 tests; this turn only adds an inventory and research
documents. Fresh collector status/recipe evidence is in `collector_check.json`.

Completed now: optimizer coverage inventory, evidence synthesis, next-comparison
design. Not performed: delayed-target fitting, new optimizer experiments,
holdout evaluation, L2 profitability fitting or any live trading.

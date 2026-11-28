# Synthetic candle-order prototype

**8 November 2026. Fixture and native execution checks passed. The 64-update budget and explicit-order-cue comparisons are complete. Both recipes selected WAIT on every evaluated first decision.**
[Generator](fixture.py) · [Prototype](prototype.py) · [Checked measurements](verified.json).

The earlier [categorical cue](../../versions/version4.33_ppo_positive_control/README.md) gave the actor a direct signal. The current [BTC history runner](../ppo_quarter_hour_detail/README.md) already exercised future-price mutations and checkpoint reloads. This prototype puts the signal in the order of four actual generated candles and measures the consequence of a wrong direction through that runner's reward and execution path.

Each independent background provides 28 completed UTC days of synthetic OHLCV. In the penultimate hour before the decision, the path dips and then rises, or rises and then dips. Both paths end the hour at the same price, with identical aggregated hourly OHLCV and daily summaries. The last hour is common. At midnight the policy may request LONG, SHORT or WAIT. A request is due at the following close. The planted move comes one bar later. Settlement occurs at the third step. Technical channels are controlled placeholders and funding is zero. Entry, exit, base/stress friction, normalization, account state and log-equity reward use the project's native implementations. Each case begins flat with 10,000 simulated USDT and reset recurrent state.

The build bank uses three backgrounds and the check bank eight with independent generator seeds and disjoint dates. In each check background both cue directions are crossed with two possible outcome assignments (32 cases total). In signal, the cue fixes direction so the two assignments are duplicates. In null each direction occurs once with each cue within the background. The calendar features and pre-move execution rows are equal between signal and null. Raw lookup keys address a table; the extractor never consumes the key as a numeric feature.

| Fixed decision rule | Correct directions / 32 | Base mean net USDT | Stress mean net USDT |
|---|---:|---:|---:|
| Read the order, signal | 32 | +42.57 | +36.09 |
| Reverse it, signal | 0 | -60.33 | -66.81 |
| Always WAIT | 0 (32 WAIT) | 0 | 0 |
| Read the same order, null | 16 | -8.88 | -15.36 |

Both mirror directions were recovered in 8/8 backgrounds. Reset and pending/fill-time base observations matched between mirrored cases, as did hourly tables. Native action traces and trade ledgers reconciled; the largest difference between step reward and 100 times the change in log recorded equity was below 0.000000027. This tests the reward on these paths. It does not reconstruct all simulator accounting independently from raw prices. No stop, funding or long-delay conclusion follows from this three-step mandate.

Eight vector environments fed the actual custom extractor and recurrent PPO. A fresh untrained policy/scaler was saved to temporary storage, reloaded, bound to the independent check calendar, and run for 32 mandates on CPU. Optimizer updates: zero. These checks are local, and the fixed-rule net values are not PPO results. The prototype check bank is consumed for engineering. A learning comparison should use fresh, independently generated build/evaluation backgrounds, frozen train-only normalization, fixed seed budgets and predeclared success criteria, then measure correct direction including WAIT in the denominator, WAIT rate, paired cue flips, and net versus HOLD under both costs. The user requested an immediate generated test while the BTC comparison continued. See the short GPU pilot below.

Reproduce the prototype from the project root with:

    python -B -m research.ppo_candle_pattern.prototype

## Short GPU learning pilot

[Fixed criteria and budget](pilot.md) · [Implementation](learning.py) · [All three seed outcomes](learning_pilot/result.json) · [Exploratory paired probabilities](learning_pilot/descriptive_probabilities.json).

All three fresh policies completed 4,096 generated transitions and eight PPO updates each. In independent evaluation, each chose WAIT on 96/96 first requests, had 0/24 correctly flipped backgrounds and zero mean net at both costs in signal and null. Before fitting, with the identical final fit scaler, seed 42 always chose SHORT and 43/44 always chose LONG. Saved checkpoint hashes and first-action counts were checked against the generated balanced assignments. All three failed the original pilot gate.

A subsequent descriptive frozen-policy check reproduced all first-action argmaxes. Mean WAIT probability was 34.27–34.64%. Within each mirror pair the correct signed change in LONG-minus-SHORT preference (half the difference between the two cues) was positive on all 24 backgrounds in each seed, averaging only 0.00012–0.00031 percentage points across seeds. This tiny input sensitivity never flipped a decision. The result concerns the shorter rollout/batch and eight updates; it does not identify a reward bug or establish full-budget incapacity. The subsequently approved fixed-budget extension below follows this pilot. [Prior document bytes](pilot_baseline/mapping.json).

## Eight versus 64 PPO updates

[Fixed comparison](extension.md) · [Endpoint results](budget_extension/result.json) · [Frozen-feature check](budget_extension/feature_probe.json) · [Previous documents](extension_baseline/mapping.json).

Three uninterrupted seeded rebuilds reached 32,768 generated transitions each. At update eight, all three policy tensor hashes and scaler moments/counts exactly matched the pilot endpoints. Update 32 was descriptive, and update 64 was the fixed final endpoint. Only the training duration changed. The 24 development backgrounds were reused for this matched duration comparison.

| Seed | Mean first-request WAIT probability at update 8 | Update 32 | Update 64 | Correctly mirrored backgrounds at update 64 |
|---|---:|---:|---:|---:|
| 42 | 34.27% | 80.43% | 99.28% | 0/24 |
| 43 | 34.64% | 83.07% | 98.68% | 0/24 |
| 44 | 34.61% | 86.60% | 99.05% | 0/24 |

Every checkpoint selected WAIT on all 96 first requests for each seed. Net was zero under both costs in signal and null for every extended checkpoint. A separate saved-record check reproduced all endpoint hashes, action counts and the registered gate from the balanced design. No seed passed. Added updates reinforced abstention over this measured range.

In the conditional frozen-feature check, every seed's extractor responded to the cue on all 24 paired backgrounds. A linear projection derived from fit-background class means put each LONG member above its SHORT twin on 24/24 pairs. Applied to one episode at a time using a midpoint fixed on fitting data, that projection scored 48/96; the actor's preferred direction after excluding WAIT also scored 48/96. Pair ordering requires seeing both histories. The probe measures one linear direction and does not establish a network bug or general absence of decodable signal.

Decision: close the budget-only extension. Finish the separately active BTC comparison. If further synthetic attribution is pursued, the decision-relevant control is to expose the same order through a single explicit causal input on the same fixture and economic schedule, comparing with these retained candle-only endpoints. Prior cue studies used other tasks. The subsequently approved explicit-input comparison is recorded below.

## Explicit order cue

[Fixed comparison](explicit_cue.md) · [Implementation](explicit_cue.py) · [Seed results](explicit_run/result.json) · [Previous document bytes](explicit_baseline/mapping.json).

Three fresh 32,768-transition CUDA fits used the same initial tensor identities, fixture, training schedules and held-out paths as the candle-only controls. One previously zero component in the daily summary of the calendar table contained +1 or -1, calculated exclusively from the two past quarter-hour closes. Checks verified that only this column changed and signal and null had identical observation tables. Data outcomes and action labels were excluded from constructing the cue.

| Seed | WAIT probability at update 64, candle only | Explicit cue | Explicit pairs correct | First WAIT | Signal / null net at each cost |
|---|---:|---:|---:|---:|---:|
| 42 | 99.28% | 99.28% | 0/24 | 96/96 | 0 / 0 |
| 43 | 98.68% | 98.44% | 0/24 | 96/96 | 0 / 0 |
| 44 | 99.05% | 99.02% | 0/24 | 96/96 | 0 / 0 |

Both update 32 and the primary endpoint at 64 failed the unchanged action and return gate for all seeds. The signed shift in LONG versus SHORT preference was positive on every mirrored background with the explicit input at update 64; even the largest seed-mean shift was only 0.0021 percentage points. The development backgrounds were reused for matched comparison.

In the first training rollout, the mean raw PPO advantage on sampled correct trades exceeded that on opposite trades for both cues in every seed. Across the three seeds, correct first actions were sampled 175 times among 528 first requests in rollout 1 and only 3 among 528 in rollout 64. WAIT was sampled 519 times in rollout 64. These are sampled training actions; deterministic final first actions were all WAIT. The aggregates do not establish why the preference arose, nor identify a general reward or optimizer bug. Post-run saved-record checks reconstructed the balanced assignments and original gate, checked endpoint hashes, reward-error bounds and paired null actions.

Decision: the explicit scalar through this projection is insufficient by itself at 64 updates. If further work is needed on this fixture, focus on whether early policy updates change LONG versus SHORT preference conditionally on the cue, relative to the common shift toward WAIT. The known past cue and informative sampled advantages make this more specific than another feature or budget variation. The separately active BTC run continues toward its registered readout.

## Early policy updates

The [eight-update diagnostic](early_updates.md) is complete for seeds 42, 43 and 44. It matched the retained rollout 1 and 8 summaries, recorded directional improvement pressure in every update and found zero completely correct mirrored pairs at update eight. The [saved traces](early_run/result.json) and [readout](early_readout.py) support the numerical result. A direct cue-to-action control would distinguish whether this objective can learn a short cue path on the fixture. The BTC history study retains its own decision. [Prior document bytes](early_baseline/mapping.json).

## Direct cue coefficient

The [single-weight comparison](direct_plan.md) completed three CUDA fits of 32,768 synthetic transitions. Shared initial weights and first-rollout action/advantage summaries matched the explicit controls in all seeds. A positive weight puts the cue in the rewarding direction on this deliberately structured fixture. Every coefficient started at zero.

| Seed | Learned weight | Signed directional shift (percentage points), control → direct | Mean WAIT probability, control → direct | Correct mirror pairs | Executed trades |
|---|---:|---:|---:|---:|---:|
| 42 | +0.02318 | 0.000004 → 0.046985 | 99.28% → 97.97% | 0/24 | 0 |
| 43 | +0.02626 | 0.002074 → 0.048610 | 98.44% → 98.19% | 0/24 | 0 |
| 44 | +0.02484 | 0.000442 → 0.035570 | 99.02% → 98.59% | 0/24 | 0 |

**Decision: zero of three seeds passed.** The direct path strengthened the response to flipping the prior candle order on all 24 development backgrounds in the sense that each final directional contrast was positive; the seed means exceeded the retained control means. Every policy still requested WAIT on all 96 deterministic first decisions, with no executed trades and zero net in signal and null under base and stress costs. The actor can learn the sign when the LONG/SHORT structure is supplied; the fitted magnitude was insufficient to alter the selected action under this budget. The experiment does not establish the source of the BTC losses. Close this unit-scale synthetic comparison and use the scheduled BTC history readout for the next market decision.

[Results](direct_run/result.json) · [Saved verification](direct_readout.py) · [Previous document bytes](direct_baseline/mapping.json). Saved checks reproduced the decision from action lists and the original design, verified source and final checkpoint/normalizer identities and reconciled the first-rollout summaries. Runtime checks covered training, prediction, padding and null equivalence. These are internal checks.

## Single-chart direction readout

The [two-layer frozen-policy test](layer_probe_report.md) is complete. Across three original candle-only policies, extractor accuracy on 192 fresh charts was 86.5–94.8%; actor-vector accuracy was 59.4–63.0%. Both layers retained correct within-background ordering, but the policy selected WAIT in every case. This localizes a difference in single-chart linear readability across the recurrent/actor path on the generated fixture. Internal saved-array checks reproduced all six score vectors. [Prior document bytes](layer_probe_baseline/mapping.json).

## Recurrent tap and BTC comparison

[Completed readout](localization/report.md). Both the LSTM and actor MLP reduced single-chart linear readability on the synthetic fixture. The three completed hourly BTC models did not consistently reproduce an extractor advantage for a cost-inclusive flat-start direction target in the three later development blocks. The diagnostic does not assign a causal share of market losses.

## BTC entry decisions with recurrent memory

The [completed replay and economic readout](stateful_run/report.md) found negative extractor, recurrent and actor means in all later seed/block comparisons, with mixed relative differences. All 171 mandates matched their saved evaluation. Close the diagnostic.

## Cash split for losing entries

The [saved-entry loss audit](entry_loss_split/report.md) reconciled the 155 and 229 bounded losses in USDT. Neither side profitable was the larger loss pool in four of six seed/block cells. Decision remains descriptive pending a predictive premise. [Prior document bytes](entry_loss_split/baseline/mapping.json).

## Pre-entry no-trade readout

The [saved-only test](no_trade_readout/report.md) assessed the joint downside target on all 861 later decisions. The actor filter missed most of the 229 no-trade cases among original entries and its net remained negative in all six later cells. Close this filter. [Prior document bytes](no_trade_readout/baseline/mapping.json).

## Ranking actual entries

The [saved readout](entry_ranking/report.md) tested 540 native entries. All actor top thirds and prior-block cutoff selections were negative. Seed 42’s relative extractor gain was more concentrated in block 2 than block 3. Close this filter. [Prior documents](entry_ranking/baseline/mapping.json).

## What stopped the correct action in the direct-cue fixture?

The direct coefficient was 0.02318, 0.02626 and 0.02484 for seeds 42/43/44. With all other fitted weights fixed, the median coefficients needed for the correct first action to outrank both alternatives on the 96 evaluation cases per seed were 4.572, 4.800 and 4.965. WAIT was the binding alternative in every case. The threshold is the fitted coefficient plus the larger of the WAIT-minus-correct logit gap and half the opposite-minus-correct gap. On in-memory copies, increasing the coefficient just above the largest per-seed threshold made all first actions correct. The weights were restored and verified. This is a retrospective endpoint mechanism on the synthetic signal bank; thresholds use known cue direction and depend on freezing the rest of the network. It does not identify the training cause of WAIT dominance or give a usable market parameter. The approved cross-market run continues independently. [Measurement](cue_margin.json) · [Code](cue_margin.py) · [Prior documents](cue_margin_baseline/mapping.json).

## Early WAIT pressure by episode position

[Saved gradient decomposition](wait_pressure_split.md) found contributions from both first and later decisions, with a seed-dependent balance after accounting for position counts. Close the local readout; longer-term causal attribution remains open. [Previous documents](wait_pressure_baseline/mapping.json).

## Later WAIT derivative intervention

The [completed comparison](later_wait_report.md) removed only the later-row WAIT derivative in three matched synthetic fits. Final WAIT probabilities were 95.48%, 97.93% and 98.52%; all first decisions remained WAIT and zero seeds passed. Saved-only internal verification passed. Close this intervention and complete the active cross-market study.

## Code path and learning audit

[Completed audit](code_path_audit/report.md) reconciled six saved optimizer states and 36 training snapshots. The known-cue direction has favorable sampled advantages but first-action support collapses as WAIT dominates. The later WAIT-logit intervention preserves some relative WAIT pressure through LONG/SHORT derivatives. No new code defect explaining BTC loss was proved. Internal saved/tensor checks passed, with no new fit or inference. [Previous documents](code_path_audit/baseline/mapping.json).

## Frozen actor/critic and Adam attribution

[Completed diagnostic](gradient_route/report.md). Six explicit-cue checkpoints supplied 3,072 fresh generated transitions with zero policy updates. The local decomposition found persistent carried WAIT pressure, mixed directional updates and no consistent dominant critic cancellation. All saved checks passed internally. No optimizer reset or model change follows from this local diagnostic. Complete the active market comparison.

## Complete synthetic reward tree

[Completed reward-pressure audit](reward_pressure/report.md) enumerated 41,472 generated transitions with zero model calls or optimizer updates. Correctly timed cue entries remain rewarded under both costs; the ideal uniform policy also has a positive local WAIT-bias derivative. All tested reward/cash identities and 3,024 internal GAE rows passed. No reward rewrite or market repair is justified by this result.

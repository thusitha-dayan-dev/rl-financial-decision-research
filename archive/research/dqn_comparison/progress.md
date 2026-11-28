# Recurrent Double DQN synthetic comparison

10 November 2026. GPU training launched for seeds 42, 43 and 44 after branch, replay, legal-action and terminal-target checks passed. New held-out signal and null futures share their pre-decision inputs. [Protocol and budget](README.md) · [Live log](double_dqn/training.log) · [Launch receipt](double_dqn/run/launch.json) · [Predecessor bytes](baseline/mapping.json).

## Completed results

All three models finished 327,680 transitions and 4,065 updates apiece. All 18 bank-by-cost evaluations completed on 72 common held-forward synthetic backgrounds. Each signal evaluation has a shuffled-future counterpart on identical observations. Each background counts once and requires all four rows correct.

| Seed | Profitable direction | WAIT | Mean signal net base / stress (USDT) | Mean shuffled net base / stress (USDT) | All criteria |
|---|---|---|---|---|---|
| 42 | 29/29 | 36/43 | +16.54 / +13.34 | -4.38 / -7.57 | Fail |
| 43 | 29/29 | 37/43 | +16.60 / +13.45 | -4.32 / -7.47 | Pass |
| 44 | 29/29 | 0/43 | +12.04 / +5.56 | -8.88 / -15.36 | Fail |

Seed 42 achieved 9/13 WAIT in bank 2, below the required 75% per bank. Seed 44 missed every WAIT group. All three learners handled profitable direction and had positive mean net on signal and negative net on null at each cost and in each bank. The full three-seed gate failed; keep market fitting paused. The fixed training bank contained 64 independent backgrounds repeatedly sampled. This result isolates synthetic action learning and cannot establish market profitability or superiority to a matched PPO.

The saved checkpoints, input hashes, action choices, grouped accuracy, net and gate classifications were verified. CUDA reload scores differed at float32 rounding scale (maximum under 0.000001); greedy actions matched exactly for every chart. The original full gate was retained. [Completion](double_dqn/run/result.json) · [Verification code](double_dqn/verify.py) · [Grouped choices](double_dqn/action_results.png).

## Frozen WAIT readout on the original fit rows

Each final checkpoint matched its fit hash. On the 27 training backgrounds where both trades lose at base costs, correct WAIT groups for seeds 42/43/44 were 26/27, 27/27 and 0/27. Individual correct rows were 106/108, 108/108 and 0/108. On the 172 comparable held-forward rows these counts were 146, 148 and 0 respectively. Each background contains mirrored orders and twins; row counts are descriptive.

Seed 44's fit-row decision Q averaged +0.0264 for WAIT and +0.1106 for the best predicted trade. Exact realized rewards were zero for WAIT and averaged -0.0887 for the best available trade (100 log equity-return units). In data collection seed 44 actually selected WAIT 9,432 times, LONG 2,136 and SHORT 2,186 across these 108 rows. Every row was visited with every action. Visits count collections, not optimizer samples. The overvaluation is present on seen inputs; its training-time cause is unresolved. The next useful check compares frozen decision and forced-WAIT settlement estimates for the same chosen entry with the known terminal reward. Preserve the original failed gate. [Preceding documents](baseline/before_wait_readout/mapping.json).

## Settlement comparison complete

[Matched losing-entry traces](double_dqn/settlement_trace/report.md) show that seed 44 still predicted a positive return immediately before settlement on 70/108 fit rows and 118/172 held-forward rows. Seed 43 did so on 0/108 and 10/172 for the same entries. Entry overvaluation was larger. The onset during optimization remains unresolved. Keep the failed gate and market pause.

## Frozen boundary comparison complete

Seed 44 predicted positive final Q on the losing side of all eight nearest same-direction pairs, and on every cue-aligned far-WAIT SHORT chart across 15 training and 18 held-forward backgrounds. Far-WAIT LONG was near zero. On the original chosen entries in the far region final Q was positive in 20/30 training and 25/36 held-forward directional cases. Seed 43 assigned negative Q to both directions on every far-WAIT background. This closes the boundary-only explanation. The onset during training remains unidentified. Retain the failed gate and market pause. [Report and figure](double_dqn/boundary_trace/report.md).

## BTC market study

The user selected a separate BTC test with three 1,000,000-step fits. See the [current ledger](double_dqn/btc/progress.md). The failed synthetic gate remains recorded.

## BTC native WAIT margin complete

All three final BTC models and 18 original streams passed action and ledger parity. Both counterfactual entries were valued on 2,547 of 2,804 executed entries. Of the 1,677 later eligible cases, the block-1 lower-third filter produced negative remaining cash in every seed/block/cost combination. High-margin trade mean was negative in 11/12. Close this Q-margin filter with mixed ranking and failed economics. Reused development, conditional branch payoffs and the difference from full-policy Q limit attribution. [Verified readout](double_dqn/btc/wait_audit/report.md).

## One-bar WAIT continuation complete

On 182 selected BTC entries, the frozen policy opened the same side one bar later in 152 cases. The low Q-margin rule flagged 67 entries. It passed 4/12 later seed/block/cost cells, all in block 2. Final net after applying the rule stayed negative in 12/12. Close this rule. Results apply to one deferred late request per selected mandate on reused development periods. Native parity and saved arithmetic checks passed. [Result](double_dqn/btc/wait_continuation/report.md) and [prior document bytes](double_dqn/btc/wait_continuation/previous_documents/mapping.json).

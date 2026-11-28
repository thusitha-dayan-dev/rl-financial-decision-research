# Matched BTC hourly versus 15-minute candle comparison

8 November 2026. **Matched runner integrated and tested. Next decision is the market launch.** Market fits launched in this stage: zero. [Previous result](../ppo_hourly_detail/final_readout.md) · [input and GPU measurements](feasibility_result.json).

### Decision

Within exactly the same 28 completed UTC days, does the sequence of four 15-minute bars per hour improve after-cost PPO decisions over hourly OHLCV? The earlier hourly treatment reduced losses at both cost levels for seeds 42 and 44, and increased losses for seed 43. The earlier eight-hour study tested 32 recent observations.

Use the same 82 base features, pending-action state and daily summary in both arms. Place 2,688 ordered five-field slots in both networks. In the hourly control repeat that hour's OHLC in each of its four slots and assign one quarter of the recorded volume to each slot. The treatment gets the four observed bars. Anchor prices to each completed day's close and volumes to the day's mean 15-minute volume on the log1p scale. The common extractor has 2,227,364 trainable policy parameters in either arm. The extra within-hour variation is the treatment; the repeated control observations intrinsically contain fewer distinct values. This control measures the value of finer resolution under the new architecture and timing. The older hourly policies serve as historical context.

### Information available at a decision

The index is the close time. At 23:45 the current UTC day is ongoing. At 00:00 the bar just closed completes the previous UTC day. The 28-day path ends at that midnight for the entire next day. A missing bar makes that window unavailable to both arms. The key stored in the rollout only retrieves the day row. Its numeric value never enters a network layer. Padding maps to an all-zero row. Build fit history from the fitting prefix only. For each later block bind history from a prefix ending at that block, using only rows available by each decision. Save and check the arm, timestamps and table identity when loading checkpoints. Fit the base normalizer only on the fitting slice and freeze it for subsequent evaluation. Funding settlement fields stay outside the policy inputs.

The legacy simulator observes row t and fills a new entry at that same close plus execution costs. This allows an optimistic execution assumption at the observed price. For this new comparison a request made at close t becomes due at close t+1. The engine uses its usual execution costs and eligibility at that future close. The intercepting wrapper passes only the previously committed request into the engine. It exposes the pending request to both policies, defaults to WAIT at reset, and discards outstanding requests at termination. The terminal reward settles the ledger. Log requested, due and filled actions separately; exclude requests with no remaining executable close from entry-opportunity attribution. This is a simulated one-bar execution delay. Observable market features and account values at t can affect the next request, but subsequent prices cannot affect the already committed request.

### Checks performed

- Rebuilt views from admitted TRAIN (132,938 rows), with full table and truncated prefix agreeing at a cut in each of the four chronological partitions. The complete calendar covers 70,445 of 73,133 fit rows and all 19,736 / 19,736 / 19,756 evaluation rows. On rows whose latest closed higher-timeframe bar could be reconstructed from the 15-minute file, the persisted OHLC matched independent aggregation at 132,934 hourly, 132,922 four-hour and 132,842 daily observations.
- Six regression tests covered future-price mutation at 23:45/midnight/intraday decisions, missing-bar masks, an interior bar swap invisible to the hourly control, equality of generated base indicators on truncated input at all four timeframes, day keys across auto-reset/terminal observations, two possible next prices producing identical decision observations but different later fills, and unchanged fitted normalization statistics across evaluation price branches. These checks cover the specified feature/timing path; they do not recreate the historical data vendor's publication timestamps.
- Each stored day has 13,580 calendar values; the TRAIN table measured 71.75 MiB per arm. The rollout stores 86 floats per observation (82 base, three pending-action flags, one key). For 16,384 transitions its observation storage is 5.38 MiB, compared with about 854 MiB for storing every full observation. During training a minibatch projects the distinct days it uses and routes the vectors to their rows; weights are recomputed on every forward pass.
- Both arms completed a full production-size PPO rollout on generated data with one PPO update each, using eight environments, 16,384 transitions per arm, batch 2,048, ten configured epochs, 1,024-step mandates and a synthetic table sized to the full 1,385-day TRAIN calendar. Initial weight digests matched; save/reload/rebind reproduced the deterministic action. In this process CUDA peak reserved was 434 MiB in both arms and process peak working set was up to 2.64 GiB. A complete 64-update market fit can have different memory use and episode boundaries.

### Proposed market work

Run six fresh paired fits, seeds 42, 43 and 44, interleave arm order across seeds, verify paired initialization and common reset prefixes. Use 1,048,576 steps and 64 updates per fit, eight environments and the prior PPO objective, batch, optimizer and costs. Use the same three consumed chronological development blocks with 19 separately reset 1,024-bar mandates in each base/stress stream. The combined work cap is 6,291,456 fit plus 700,416 evaluation steps. Use five active hours followed by 20 minutes of cooling.

Apply the existing calendar-study gate with 15-minute minus hourly as the paired difference. Require at least 4,096 eligible training steps in each arm and at least 30 trades plus full horizons in every stream. Every seed at each cost must average over 0.0001 paired log growth, exceed that margin on at least two of three blocks and add at most 0.01 worst-mandate drawdown in each block. Absolute promotion additionally requires net above its cash allowance, mean log growth above 0.0001 and drawdown at most 10% in every treatment stream. Report achieved trades, executed gross/trade, fees, funding, slippage, net and drawdown. Scope is reused development and the registered budget.

### Runner integration and next decision

The [controller](experiment.py) runs a fresh GPU worker for each fit and each six-stream evaluation. An existing output directory stops a duplicate launch. A failed worker leaves its logs and completed mandates in place. Cell order is hourly42, quarter42, quarter43, hourly43, hourly44, quarter44. Each checkpoint binds its fit timeline, calendar values, model, scaler and source identities. Every evaluation checks its own block timeline and calendar, reloads the checkpoint, and uses the frozen fit scaler. Every saved mandate records the requested action, prior request due, entry opened, and eligibility at execution. The initial forced WAIT is excluded from eligible opportunities. The final unexecuted request is retained as a request. The saved-only readout checks actual fills against entry steps and directions, reconciles fees/funding and executed gross against net, and applies the original gate to all six cells.

Both arms completed the actual fit/save/load/evaluate code on generated prices with a shortened 64-transition GPU fit each. The regression suite also evaluated separate base and stress mandates, rejected an exchanged arm table and corrupted action timing, and verified saved stream arithmetic. At a 23:45 decision, doubling all subsequent OHLCV and rebuilding the table left the fitted policy probabilities, action, value and recurrent states exactly equal in both arms. The real TRAIN preflight checks the ordered base schema and eight arm/partition identities. These are implementation checks. The relative after-cost benefit of quarter-hour detail still requires the six market fits.

From the project root:

    python -B -m unittest research.ppo_quarter_hour_detail.test_causality research.ppo_quarter_hour_detail.test_jobs
    python -B -m research.ppo_quarter_hour_detail.experiment check

Market launch command after the launch decision:

    python -B -u -m research.ppo_quarter_hour_detail.experiment run

The controller writes progress to `research/ppo_quarter_hour_detail/run/status.json` and cell logs in the same folder. ETH/SOL remains after the BTC history decision. [Preserved pre-integration documents](runner_baseline/mapping.json).

Run the focused checks from the project root:

    python -B -m research.ppo_quarter_hour_detail.test_causality
    python -B -m research.ppo_quarter_hour_detail.feasibility

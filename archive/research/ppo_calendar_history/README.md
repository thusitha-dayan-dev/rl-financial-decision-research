# PPO calendar history inputs

Implementation started during the eight-hour study. The agreed next comparison is current PPO observation versus current observation plus the last 28 completed UTC daily OHLCV candles. The user's hourly idea adds one candidate contrast: keep the same daily input, then expose the 672 individual hourly candles inside those same days. That contrast measures the additional value of intraday order. Rolling hours up to the latest 15-minute decision would also introduce fresher data and would answer a different question.

The development factory builds all three arms with one 82-feature base and equally sized, initially zero residual projections. The VecEnv wrapper controls which slots are visible. Daily prices are expressed relative to the most recent completed daily close and volume as within-window centered log volume. Hourly OHLC is relative to its own completed day's close and volume relative to that day's mean hourly volume on the log1p scale. All anchors are known before their first use. The extra path carries relative price and volume structure. A denser path may add noise and capacity as well as information.

Build the calendar once on the admitted close-labelled TRAIN timeline before taking chronological block slices. Pass the same history object and the aligned block frame to both arms. At midnight the 23:45–00:00 candle completes the previous day. At 23:45 that candle is still unavailable. Require 96 aligned 15-minute candles for every complete day. During warm-up or a gap in the 28 days, all calendar slots are zero, preserving the evaluation windows. The common scalar normalization remains on the base 82 entries before concatenation. Persist the arm identity with every future checkpoint since the three observation shapes are identical.

Verified on 5 November 2026 with four synthetic CPU tests covering calendar boundaries, daily and hourly values/order, future invariance, gaps and warm-up, arm equality, automatic reset and terminal observations, gradient availability, and a PPO/normalizer save-load inference round trip. Run from the repository root:

    python -B -m research.ppo_calendar_history.test_calendar
    python -B -m research.ppo_calendar_history.check_inputs

The read-only TRAIN audit checked the admitted source hash, close-time convention and the independently merged daily OHLCV columns across 1,384 complete days. Fit coverage was 70,445 of 73,133 rows. Later block coverage was 19,736/19,736, 19,736/19,736 and 19,756/19,756. These are input checks. The launch entry below records the subsequent market study.

## Daily-only execution

The user approved the daily comparison on 5 November. The [eight-hour readout](../ppo_history_comparison/final_readout.md) selected current-only short-term inputs. [Protocol](protocol.md) fixes six fits, 36 streams, objective gates, work budget and cooling before launch. [Execution module](experiment.py) runs serial GPU fit and evaluation workers. The generated CUDA round-trip passed both matched arms, projection updates, arm mismatch rejection, pair reload and published mandate data. A first synthetic attempt found a missing test fixture directory; it was corrected before passing. [Test](test_execution.py).

Completed 7 November 2026. Six fits and 36 evaluation streams passed saved-result verification. Only seed 43 passed both cost comparisons. The decision is NO_CONSISTENT_IMPROVEMENT. [Full readout](final_readout.md) and [preserved prior documents](final_readout_baseline/mapping.json).

## Same-window BTC hourly detail

The [hourly readout](../ppo_hourly_detail/final_readout.md) is complete. Seeds 42 and 44 improved over daily controls at both costs, while seed 43 lost more. Next design: fifteen-minute detail within the same 28 days. ETH/SOL follows the BTC history decision.

<a id="step-3"></a>

## Step 3 — ETH and SOL with the same PPO recipe

The user selected this study after the BTC daily and optional hourly history experiments and before the DQN series. The question is whether the same learning method earns a repeatable return after costs when trained and evaluated separately on Binance USDT-M ETHUSDT and SOLUSDT perpetuals, with BTCUSDT as the reference. Each market gets its own newly fitted PPO weights and training-only observation normalizer. Applying frozen BTC weights to ETH/SOL would answer a separate transfer question.

Freeze the history recipe before examining ETH/SOL outcomes. Align usable UTC fitting and later development dates across all three instruments after indicator warm-up and gaps. Match architecture, observation definitions, seeds, interactions, reset schedules where feasible, action/exit rules, leverage and equity sizing. Use each contract's own causal OHLCV and historical funding. Verify fee and execution assumptions and report both base and stressed costs. Reuse a BTC result only if its dates and full comparison contract match, otherwise plan a matched BTC reference.

Report net return versus HOLD, trade support and drawdown per market, seed and chronological block, including losing cases. ETH and SOL share market shocks with BTC, so agreement is descriptive evidence across these contracts. Before execution, register instrument-specific input permissions, common dates, costs, compute budget and promotion rules. This update records the study order.

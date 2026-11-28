# Hourly detail within the last 28 completed UTC days

Prepared 5 November 2026 for a later launch decision after the daily PPO readout. The question is whether the intraday path improves after-cost performance beyond 28 daily candles. Both arms see the same 82 base features and the same daily OHLCV. The additional 672 hourly candles end at the same UTC midnight and cover the same days. Incomplete history uses the existing zero mask. This design can compare path detail at equal data age.

Reuse all three completed daily-arm fits and six deterministic evaluation streams per fit from the registered daily comparison. Verify their completed controller result, source pins, endpoints, model/normalizer hashes, and all three blocks at both costs. Train only daily_hourly for seeds 42, 43 and 44. Verify paired initial weight digests and common reset-ordinal prefixes against the matching retained daily fit. Both arms have identical model width, feature layout, normalization and zero-initialized calendar projection. Save the trained hourly projection norm. A distinct output directory holds the new evidence.

Each fresh GPU fit uses 1,048,576 steps, 64 updates, <=5,120 Adam steps, eight environments and batch 2,048. Evaluate on the same 19 x 1,024 mandates per block/cost. New work ceiling is 3,145,728 training transitions and 350,208 evaluation transitions, total 3,495,936. Cooling uses the five-hour/20-minute arrangement. Use only the existing authorized TRAIN loader and transform. An incomplete or mismatched predecessor stops the launch before any new market fit.

For the paired gate use hourly minus daily. Both arms must satisfy the daily protocol's training opportunity and per-stream trade support floors, complete horizons, paired mean log gain and drawdown requirements. The same absolute net/log/drawdown criteria apply to the hourly arm. Publish all paired block/cost/seed metrics including fees, funding, trades and worst mandate drawdown. Reusing development blocks limits generalization. A relative reduction in losses and positive absolute economics are reported separately.

From the project root:

    python -B -m research.ppo_hourly_detail.test_runner
    python -B -m research.ppo_hourly_detail.experiment check

The first command uses generated CPU data only. The second is a read-only readiness check requiring the completed daily study. After its readout and an explicit launch decision, the operator command is:

    python -B -u -m research.ppo_hourly_detail.experiment run

A successful operator launch writes to research/ppo_hourly_detail/run. Failures retain partial evidence. Preparation does not schedule or automatically start this run.

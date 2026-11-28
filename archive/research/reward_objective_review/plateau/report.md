# Why the training reward can rise and then level off

The user identified the chart as `rollout/ep_rew_mean`. Each of the three archived baseline model ZIPs specifies a 100-episode statistics window. This scalar averages the summed environment rewards of recently completed sampled training episodes. Early values use the episodes available at that point. Consecutive points share episodes, and episode lengths and market windows vary. For these baselines the Monitor wraps the raw environment before VecNormalize. The plotted reward and the scaled reward seen by the historical optimizer can differ. A model version's reward definition is needed before relating this scalar to account return. See the [earlier logging audit](../../../versions/project_audit_20260929/forensic/training_analysis.md).

| Baseline | Through 0.5M | 0.5–1M | 1–1.5M | 1.5M through final update |
|---|---:|---:|---:|---:|
| v4.0 | −2.091 | −1.721 | −0.866 | −0.267 |
| v4.7 | −1.018 | −1.094 | −1.058 | −0.930 |
| v4.11 | −1.011 | −1.082 | −1.085 | −1.100 |

Each cell averages the logged rolling means in that fixed step interval. The last window includes the final rollout past 2M. These are descriptive within-version trends. Differences in reward and evaluation contracts across versions limit direct comparisons.

In v4.0 the final logged reward reached −0.076. Across the same four intervals mean policy entropy fell from 0.967 to 0.101. Full-cost deterministic evaluations went from 505 trades and 82.3% flat at 250k to 7 trades and 99.92% flat at 2M. Net return improved from −31.34% to −0.66%. This is strong evidence for avoiding trades as an explanation of the near-zero reward in this version. It measures training entropy and evaluation participation on different trajectories. Training action frequencies for the samples behind each rolling point were not logged. [250k evaluation](../../../models/version4.0/eval_results/step_250000/real_friction_summary.json) · [2M evaluation](../../../models/version4.0/eval_results/step_2000000/real_friction_summary.json).

In v4.11 the reward stayed near −1.1 across the last three windows. The learning rate remained 0.00003. Mean approximate KL rose from 0.00057 in the first window to 0.00197 in the last, and mean policy entropy remained 1.066 in the last. Full-cost evaluations recorded 346 trades at 1M and 522 at 2M. This rules out a zero learning rate or a persistently inactive policy as a general explanation here. The sampled returns showed no sustained improvement even while the policy changed. The logs do not isolate the economic or optimization cause. [1M evaluation](../../../models/version4.11/eval_results/step_1000000/real_friction_summary.json) · [2M evaluation](../../../models/version4.11/eval_results/step_2000000/real_friction_summary.json).

One older unversioned event ending at 3,743,744 steps shows a particularly clear rise and plateau. Four equal-count groups of logged rewards averaged −14.10, −8.69, −8.13 and −8.11. Its last-quarter mean approximate KL was 0.01476 and its learning rate was 0.0001 throughout. The exact event identity is in the measurements. We cannot identify the user's run from the metric name alone.

The current hourly versus quarter-hour runner saves update statistics and cumulative entry counts. Its monitor displays progress, eligible steps, entries and Adam steps. The available training update files contained no episode-reward series. Evaluation reward arrays cannot locate a change point on the missing training curve. No market data or new fitting was needed for this audit. To attribute a future plateau directly, record raw episode reward and duration together with eligible WAIT/entries, exposure, gross PnL, fees, slippage and funding in the same training windows. Pair them with policy entropy and approximate KL. Evaluation participation is currently a proxy when only checkpoint results survive.

[Curves](reward_curves.png) · [TensorBoard event identities and measurements](measurements.json) · [Prior root documents](baseline/mapping.json).

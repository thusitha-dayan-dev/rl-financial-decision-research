# BTCUSDT RL research

**Current priority: current-contract random-entry benchmark, design complete; implementation/replay pending.**

[Current status](research_status.md) · [Decision, comparison design and ledger](research/post_gamma_priorities/null_reference_decision.md) · [Previous evidence synthesis](research/post_gamma_priorities/plan.md)

The revised benchmark includes20 uniform random paths, policy/block entry-propensity-adjusted secondaries and always-long/short references under the same finite-mandate rules. It requires no training or policy inference. Adjusted entry probabilities do not guarantee equal trade counts/occupancy. The amended design is852 streams /16,576,512 market transitions; no replay has started. Exact ideal-barrier arithmetic and generated native parity are separate checks. The historical normalizer diagnostic is optional time-boxed work, not a prerequisite.

The completed gamma comparison remains **NO_CONSISTENT_DISCOUNT_IMPROVEMENT**; no profitable model is selected and its launcher should not be rerun. [Results](research/reward_alignment_execution/final_readout/report.md) · [Verification](research/reward_alignment_execution/final_readout/verification.json)

No new experiment or production change was performed in this planning revision. [Root predecessor mapping](research/post_gamma_priorities/null_reference_baseline_mapping.json)

[Preserved pre-revision documents](research/post_gamma_priorities/participation_revision_baseline_mapping.json)

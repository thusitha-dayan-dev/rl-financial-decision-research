# BTCUSDT RL research

**GPU training running:1/6 fits complete (D42); second fit U42 running. Do not launch another copy.**

Original launch command (already running):

```powershell
cd D:\Project\Final-ml
python -B -u -m research.reward_alignment_execution.launch
```

Runs six registered fits followed by evaluations. Logs/update counts/RAM/GPU usage appear in the same terminal. The launcher temporarily stops the authorized recurring read-only Git diffs during the run, then ends that helper. Keep the terminal running; do not launch a second copy. Existing failed attempts remain preserved; the new run is fresh in run_memory_fixed.

[Current status](research_status.md) · [Diagnosis and checks](research/reward_alignment_execution/memory_fix_report.md) · [Ledger](research/reward_alignment_execution/progress.md) · [Original protocol](research/reward_alignment_design/protocol.md)

Native CUDA replaces the installed cuDNN reset-LSTM backend that reproduced host-memory growth. GPU, network, rewards and PPO comparison settings retained. Generated checks passed; first full fit completed with stable private memory; remaining runs and economic results are pending. No collector restart, protected data or live orders.

External custom-network audit reviewed: [findings](research/custom_network_external_audit_review.md). Dropout likelihood mismatch is real but already tested with no consistent benefit from removal; stacked-account averaging and singleton attention concerns are inactive in this PPO configuration, and account width is explicitly matched. No scientific source changes or new experiment; current comparison/readout remains the priority. This audit did not refresh runtime status.

External feature/normalization audit reviewed: [findings](research/normalization_external_audit_review.md). Centering moves engineered zero thresholds but is invertible before clipping; current reward RMS is disabled and inherited SB3 shape checks reject ordinary stacked reload mismatch. Proposed patch still centers trend inputs and does not override root explicit reward=True. Existing v110 saturation/v119 negative comparison retained; no production or experiment change. Runtime status not refreshed by this review.

External dialogue round2: [evidence and response](research/external_audit_dialogue_round2.md). Proposed age49 exit check overlaps completed v175; corrected false-gap surcharge is already inherited through ExecutionBase. Trailing-contract changes remain hypotheses; GAE/normalization overclaims corrected. No new experiment or source changes; finish current comparison/readout. Runtime not rechecked in this dialogue review.

External dialogue round3: [response](research/external_audit_dialogue_round3.md). No new trailing test selected. Age counts do not establish pre-trailing PnL attribution or absent entry edge; numeric null/break-even claims uncalibrated. Decision-value comparison already COMPLETE/INSUFFICIENT_SUPPORT, not a new queued task. Current comparison/readout priority unchanged; no runtime refresh.

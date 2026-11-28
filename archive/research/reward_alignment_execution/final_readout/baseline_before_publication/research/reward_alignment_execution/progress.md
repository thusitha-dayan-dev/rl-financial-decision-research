# Current execution ledger

**RUNNING: D42 finished exactly1,048,576steps/64updates/5120Adam; model/normalizer and completion hashes verified. U42 active.**

Completed: saved memory phase analysis; fixed-weight fused-cudnn control; reset-aware SB3 LSTM cudnn/native comparison; native CUDA PPO/GAE/common-initial/save/RNG/reload/repeat checks; full-policy generated output and gradient comparison; launcher duplicate refusal and read-only Git command matching; source/runtime/predecessor inventory verification. See memory_fix_report.md and memory_diagnosis.json. Tensor-only checks268backward calls, no optimizer/market activity. Cumulative generated transitions1726/2048,Adam40/64.

Finding: approximately243MiB/update growth localized to optimizer phase. cuDNN reset-aware path gained76.285MiB after warmup in fixed-weight probe, native1.871MiB then plateau. GC/empty_cache did not release the growing host memory. Native CUDA disabled cuDNN for both arms/evaluations. Same architecture, objective, economics, seeds and endpoints. Cross-backend float32 arithmetic is not bitwise identical: output max2.563e-6 and gradient max4.470e-7. atol1e-6 attempts failed near-zero outputs; retained explicitly, final engineering tolerance1e-5/rtol1e-4. No scientific/economic gate relaxed.

User launched python -B -u -m research.reward_alignment_execution.launch; controller37208 and worker38312 identities confirmed with psutil. It runs in the foreground, prints progress/memory, suppresses only authorized background read-only diffs for this repository, and ends that helper at exit. No fit launched by repair task. The old completion-check automation remains paused. No recurring check promised.

One fit complete, five fits and96eval passes pending; full saved verification still required. Carry prior clock4430.583268200004active seconds,683008charged transitions including inferred failure callback,3280Adam upper bound. Combined new+old ceiling8842240transitions/34000Adam. Original failures/pins unchanged and verified; no trained partial checkpoint reused. memory_fix_baseline_mapping.json preserves changed source/root predecessor bytes. memory_fix_approval.json binds readiness/source/origin.

No independent new implementation review claimed. Prior scoped reviews and negative gates unchanged. Long-run native memory stability and economics remain empirical. No protected data, collector or live orders.

Operational evidence: first-fit private memory first4.9745GiB, last4.9679GiB, peak4.9745GiB across64updates. Original linear memory growth did not recur in this completed fit. This does not establish profitability or guarantee future runtime stability. See first_completed_fit_verification.json.

External environment audit reviewed read-only: see research/environment_external_audit_review.md. Confirmed direction-streak semantic issue; global fractional preprocessing inactive in current schema; configured entry shaping zero and funding not double-charged. Pasted quick patch not applied. Current frozen comparison and next saved-readout priority unchanged.

External custom-network audit reviewed: [findings](../custom_network_external_audit_review.md). Dropout likelihood mismatch is real but already tested with no consistent benefit from removal; stacked-account averaging and singleton attention concerns are inactive in this PPO configuration, and account width is explicitly matched. No scientific source changes or new experiment; current comparison/readout remains the priority. This audit did not refresh runtime status.

External feature/normalization audit reviewed: [findings](../normalization_external_audit_review.md). Centering moves engineered zero thresholds but is invertible before clipping; current reward RMS is disabled and inherited SB3 shape checks reject ordinary stacked reload mismatch. Proposed patch still centers trend inputs and does not override root explicit reward=True. Existing v110 saturation/v119 negative comparison retained; no production or experiment change. Runtime status not refreshed by this review.

External dialogue round2: [evidence and response](../external_audit_dialogue_round2.md). Proposed age49 exit check overlaps completed v175; corrected false-gap surcharge is already inherited through ExecutionBase. Trailing-contract changes remain hypotheses; GAE/normalization overclaims corrected. No new experiment or source changes; finish current comparison/readout. Runtime not rechecked in this dialogue review.

External dialogue round3: [response](../external_audit_dialogue_round3.md). No new trailing test selected. Age counts do not establish pre-trailing PnL attribution or absent entry edge; numeric null/break-even claims uncalibrated. Decision-value comparison already COMPLETE/INSUFFICIENT_SUPPORT, not a new queued task. Current comparison/readout priority unchanged; no runtime refresh.

# v146 saved recurrent-context coverage audit

Selected under the user's request to choose and perform the most suitable next work. This is a bounded arithmetic readout of existing metadata, not a new learning experiment. Thinking recommendation: High. v145's rejection of direct method adoption remains valid; no new market fit or repair is selected.

## New question and decision

How often do entry-eligible training rows occur near a recurrent sequence boundary, and how much episode history precedes that boundary? Distinguish true episode resets from arbitrary minibatch cuts and rollout/environment boundaries. Prior v142 verification reconstructed valid masks and sampler identities. v78 reset memory every step; v76/v86 inspected local updates; v145 inspected runtime source. None of those reports provides the present entry-conditioned context distribution. This audit supplies its missing geometry using saved artifacts alone.

The output can locate a missing/misaligned state path, rule out an alleged lack of unrolled context in the recorded geometry, or quantify where detached collector state is used. It CANNOT measure actual hidden-state staleness, gradient influence, effective memory, prediction accuracy or PnL causality. In particular, a detached initial state can retain information about preceding observations; short unroll is not proof of absent memory. An integer exposure threshold is not an economic success gate.

Decision order, fixed before calculation: (1) integrity/chronology discrepancy => stop with saved failure evidence and scope the discrepancy; (2) internally consistent geometry => report all six cells and leave v142's gate unchanged; (3) do not automatically implement burn-in or launch training regardless of the measured percentages. Any future dynamic diagnostic requires a separate decision and authorization. No outcome-selected cell, epoch or cutoff.

## Fixed inputs and coverage

Only `versions/version4.141_market_timeout_recovery/run` metadata for control/treatment seeds 42, 43, 44, all 64 completed rollouts per cell. Source pairs and input history are already preserved by the v142 review. Each rollout contains 2,048 steps x eight environments; all ten optimizer epochs and 80 saved minibatches must be present. Six exact 1,048,576-transition fits are the descriptive population, not six independent datasets.

Read only completion/training-summary receipts and per-rollout `transitions.npz`, `entries.npy`, `episode_starts.npy`, `minibatches.json.gz`, `sampler_rng.json`, `receipt.json`, `metrics.json`. Market step numbers are identifiers, not market prices/features. No model ZIP, normalizer, parquet, policy evaluation array, raw price series, reserved TEST/September, torch/SB3 import, model call or environment execution. Read the data-use registry first. Hash every consumed input against the existing completion manifest before parsing.

## Measurements

- UNIQUE transitions: reconstruct episode age from reset flags and verify ordinal/step progression, done-to-reset continuity across rollouts, and environment rank. Count eligible entries and executed entries separately.
- OPTIMIZER exposures: native environment-major indices, sequence lengths, mask hashes, eligible masks, cyclic shuffle and once-per-epoch coverage must reconstruct exactly. Counts include repeated use in ten epochs; do not call them independent opportunities.
- For each valid row define `unrolled_prefix = position within current sampled sequence` (excluding current observation). `episode_prefix = prior transitions since the true reset`. `detached_prefix = episode_prefix - unrolled_prefix`; require nonnegative values and constant detached prefix per sequence. For a cut, this is history represented by its initial stored state, not missing observations.
- Boundary classes: true episode reset; otherwise rollout/environment boundary; otherwise minibatch cut. Every internal boundary must be justified by a reset or environment boundary. Record all-valid and eligible exposures by boundary class.
- Fixed descriptive prefix bands: 0, 1–7, 8–31, 32–127, 128–511, >=512. Save full integer histograms and quantiles plus fractions `<32`, `<128`, and `detached_prefix > 0`, with epoch and cell denominators. These are descriptive choices, not fitted materiality criteria.
- Cross-check per-cell unique totals with saved training summaries and update metrics; compare occurrence-weighted exposures with exact unique eligible rows times ten. Do not infer matched recurrent/account states across arms.

## Execution and checks

New isolated analysis code only. Standard library plus NumPy; one foreground process, no training process or collector. Before launch: hand-calculated reset, mid-episode split, environment-boundary and invalid-topology fixtures; verify predecessor roots preserved and selected source/runtime identities. Execution cap 900 seconds, at most 512 MiB selected input bytes in the first pass and 32 MiB new analysis output. A second read of the same selected files verifies unchanged bytes; it does not enlarge the selected input population. Individual compressed JSON expansion <=16 MiB; input paths allowlisted. Write results once; preserve a failure receipt on failure. The cap is below the five-hour cooling boundary and does not reopen any previous study budget.

Final closure checks consumed-input hashes again, arithmetic conservation and local links; preserve exact predecessor root bytes, then update root status/README and ledger. Primary-agent numerical verification is not an independent external review. No independent review has been commissioned for this descriptive stage; previous required reviews remain complete within scope.

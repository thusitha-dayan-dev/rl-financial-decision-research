# v146 — Entry-conditioned recurrent context coverage

**Complete.** The saved training geometry is internally consistent, and most entry-loss exposures have a substantial unrolled prefix. No missing or misaligned recurrent sequence path was found in this scope. This does not measure effective memory, prove adequate context for prediction, or exclude recurrent-state staleness. No training correction is selected from these counts.

## Why this work was selected

The user asked to select and perform the most suitable next work. [v145](../version4.145_external_evidence_review/report.md) identified a concrete sequence-start uncertainty but correctly rejected treating it as a demonstrated fix. This successor takes the cheapest measurable part: existing row/reset/sampler records can describe entry context without fitting or loading a model. It is a saved-artifact analysis, not a reversal of the no-new-training decision.

The [v142 independent review](../version4.142_market_entry_readout/independent_saved_evidence.json) already verified masks, chronology and endpoints. The new contribution is the **entry-conditioned distribution of unrolled and detached episode prefixes**, compared with all rows and counted across all optimizer epochs. Prior every-step reset and local gradient probes do not provide this distribution. [Protocol](protocol.md) fixes the six cells, measurements and interpretation before calculation.

## Population and definitions

All six completed v141 cells, all 384 rollouts and 6,291,456 unique training transitions were included. There are **145,615 unique eligible transitions**, used ten times each: **1,456,150 eligible optimizer exposures** among 62,914,560 total valid exposures. Reuse is not additional independent market evidence. All 30,720 minibatches reconstructed, with masks, row identities and saved RNG cyclic splits matching exactly.

`Unrolled prefix` counts earlier observations in the current sampled recurrent sequence, excluding the current observation. `Detached prefix` counts earlier episode transitions represented by the initial stored recurrent state. Detached does not mean absent information: that initial state still carries a summary of prior observations. A true episode reset initializes a new sequence; a minibatch cut can start inside an episode. The test does not evaluate what the representation remembers or which history predicts a return.

## Results for every cell

Percentages below use eligible optimizer exposures, not unique transitions or executed trades. The median is the number of preceding observations unrolled in the current sequence.

| Cell | Unique eligible rows | Sequence began at true reset | Sequence began at minibatch cut | Prefix median | Prefix <32 | Prefix <128 |
|---|---:|---:|---:|---:|---:|---:|
| control 42 | 24,037 | 76.29% | 23.71% | 376 | 7.80% | 20.68% |
| treatment 42 | 24,058 | 76.33% | 23.67% | 379 | 7.79% | 20.80% |
| control 43 | 24,286 | 74.68% | 25.32% | 375 | 7.78% | 21.05% |
| treatment 43 | 24,408 | 74.82% | 25.18% | 376 | 7.82% | 21.09% |
| control 44 | 24,554 | 76.28% | 23.72% | 373 | 7.68% | 20.95% |
| treatment 44 | 24,272 | 76.28% | 23.72% | 373 | 7.70% | 20.94% |

All reset masks match the fixed 1,024-step episode pattern, including continuation across saved rollout records. Each cell has 1,024 true resets. No sequence began at a non-reset rollout/environment boundary in these fits: rollout boundaries align with episode resets. Nonzero detached prefixes therefore arise from minibatch cuts here, not an unreset hidden state carried across a rollout boundary.

Across all cells, 352,701 eligible exposures (**24.22%**) begin their sequence from a cut inside an episode. For all valid rows the corresponding fraction is 24.50–26.27% per cell, slightly higher than the entry-conditioned 23.67–25.32%. There is no observed concentration of eligible rows on these cuts relative to all rows. This is descriptive, not a significance test or proof of equal gradient effects.

**Every unique eligible transition has at least one of its ten exposures in a sequence starting at the true episode reset.** None is cut from that earlier episode prefix in all ten epochs. Conversely, 114,435 unique eligible rows (78.59%) encounter a cut in at least one epoch. These two facts use a unique-row denominator and must not be confused with the 24.22% occurrence-weighted exposure fraction.

The <32/<128 bands were fixed descriptive cutoffs, not empirically established memory requirements. About 92.2% of eligible exposures have at least 32 preceding observations in the same unroll; this does not establish that 32 is sufficient for market prediction. Full histograms, per-epoch summaries and all 64 update summaries per cell are saved, not just the displayed medians. [Result](result.json), for example [control 42 detail](control_42.json).

## Implementation decision and limits

The existing sequence implementation supplies a long unrolled prefix for many entry exposures and is consistent with its saved masks and resets. The evidence does not justify changing batch size, resetting memory at each entry, adding layers or implementing burn-in as a presumed repair. It also does not justify reopening the already completed prefix-PnL, dropout, entropy or reward tests.

The remaining recurrent question is **whether the different sequence-start states change outputs or updates materially under identical current weights**. The present metadata cannot calculate that. A quarter of exposures using stored state is not itself a measured stale-state error, and the three quarters starting at a reset do not mathematically rule out indirect effects on shared weights. Dropout, history-dependent normalization and detached-gradient semantics would need control in any future dynamic comparison. No such comparison is launched or automatically selected here.

v142 remains **NO_CONSISTENT_MARKET_TRANSPORT**; every prior failed economic gate remains unchanged. No newly measured profitable strategy, predictive improvement or single primary cause is claimed. This audit narrows one concrete implementation question and is now closed. The objective remains open, with economic information/transfer and actual learning effects still unresolved. A follow-up needs its own specific justification and, for training/production changes, separate user approval.

## Verification and preservation

- Four hand-calculated arithmetic tests passed: true reset, mid-episode cut, non-reset environment boundary, cyclic wrap and invalid topology/chronology rejection.
- First analyzer verified 2,694 selected files against the hash-bound v141 completion inventory and rechecked unchanged bytes afterward. It reconstructed source identities, reset chronology, sequence masks, ten-epoch coverage and unique/exposure totals. Selected input size: 221,617,373 bytes, below 512 MiB.
- A separate arithmetic implementation used reset/env markers and cumulative row positions, without the saved sequence lengths. All per-cell context histograms and unique cut-exposure counts matched exactly. [Verification receipt](numerical_verification.json). This is a **same-agent numerical cross-check**, not an independent external review.
- Analysis took 43.19 seconds and numerical cross-check 11.00 seconds, combined 54.19 seconds, below the fixed 900-second cap. Four arithmetic unit checks took 0.098 seconds. No five-hour cooling boundary was approached; no old study budget was reopened.
- No torch/SB3 import, model deserialization, policy inference, optimizer update, environment step, market-price/feature payload, protected holdout, production change, collector restart, live order or automation change. Selected source/runtime pins stayed unchanged. Previous complete independent reviews were reused within scope and not reclassified.

Exact previous root bytes are retained in [baseline_mapping.json](baseline_mapping.json). [Progress](progress.md), source pins, consumed-input hashes and final completion manifest preserve the readout. Final closure also rechecks v145 predecessor hashes through this mapping.

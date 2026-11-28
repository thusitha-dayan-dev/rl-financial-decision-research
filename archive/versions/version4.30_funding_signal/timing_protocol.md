# Post-result diagnostic of degenerate direction controls

Original run20261002T042209Z is complete and its gate failed. All95 scheduled
entries are LONG. Direction-count-preserving permutations and always-LONG at
those same times are necessarily identical to the candidate. They cannot test
whether negative funding picks useful entry times. This limitation was noticed
after the original outcomes and is documented before computing timing controls.
Do not describe the supplemental test as originally preregistered confirmation.

No changes to primary calibration, entries, direction, cost or failed gate.
No extra candidate strategies. Create100 descriptive timing placebo schedules,
seed0..99 plus1000*fold, within each original TRAIN fold. Eligible decisions are
one bar after any actual settlement with entry t+1 and exit t+97 inside the fold.
Match the candidate's exact count of entries by UTC decision hour in each fold.
All controls are LONG, have the same24h holding and no overlapping positions.

Sampling: shuffle the requested hour-label multiset, then choose uniformly among
currently available eligible indices in that hour; remove all remaining indices
with distance<97. Retry with the same advancing seeded RNG up to100 times if a
requested hour has no eligible slots. Fail rather than change the count/hour
constraint. This is a sequential constrained sampler, NOT uniform over all
possible nonoverlapping schedules and not an exchangeable permutation test.

Report all100 controls per fold and both costs, candidate mean, placebo median,
5th/95th percentile and empirical fraction strictly below candidate. Aggregate
matching seed across folds. No p-values, confidence claim or relaxed promotion.
These controls test entry timing conditional on fold, counts, hours and LONG
exposure. They do not isolate causation, remove all market-state confounding or
constitute fresh held-out evidence. Reserved confirmation remains unopened.

Test count/hour/nonoverlap/boundary/deterministic sampling and impossible-input
rejection; full suite. Pin source/test/protocol and original completion hash.
Save sampled indices and reproduce cost totals from frozen schedules. Preserve
original run and record conclusion in v4.30 README.

# Matched random thinning of original-model trades

Approved question: did v4.65 calibration select a better subset than randomly
retaining the same number of the original model's trades? Freeze before draws.
Both h4/h16, all three chronological TRAIN folds, unchanged original/corrected
model actions. Source v4.66 selected-union ledger plus full parent counts. No
fits, recalibration, new trade rule, raw pages, protected data or live collection.

Single reference family: random_thinning,2000 draws, seed20261005. Within EACH
fold x UTC entry month x ORIGINAL side, uniformly select without replacement
exactly as many original trades as calibration retained in that stratum. Keep
the selected original direction. Sampling population is original active trades,
NOT every market opportunity. Assert corrected is a same-direction subset;
otherwise fail, do not invent an adaptation. Zero-corrected strata stay HOLD;
fully retained strata are immobile. Report capacities, kept counts, movable
retained counts and mean changed labels. No-trade folds stay explicitly present.
Independent deterministic streams SeedSequence([seed,horizon,fold]); keep all
identity/duplicate draws, never reject unfavorable controls or resample seeds.

Counts/direction/durations/costs/entry months exactly matched, but within-month
volatility/regime exposure, intertrade spacing and serial clustering are not.
These are conditional descriptive reference ranks, NOT calibrated p-values,
probability of skill or future profitability.2000 draws are NOT2000new market
samples. Candidate and hypothesis selected after repeated TRAIN investigation.

Both crossing1/5bps per leg use the SAME sampled actions, taker5bps/leg and
historical funding, original horizon/delay. Use frozen ledger both-side costs.
Report per fold and pooled observed/control p05,median,p95, fraction >=observed
(ties included) and fraction positive for net, top5-winner-omitted net; also
closed-trade drawdown p05/median/p95 and fraction <=observed (lower is better).
Compute pooled drawdown on chronological concatenated values with initial0;
top5 globally over all folds, not five per fold. All HOLD values are zero.
Report top5removal as sensitivity, not a newly invented profitability gate.

Frozen descriptive interpretation: stronger_subset_evidence only if observed
net >max(0,control p95) BOTHcosts, each active fold has movable retained trades
and observed net >its control median BOTHcosts. Inactive folds explicitly NA
for selection comparisons. This does NOT override failed v4.65 trade-count gate.
Parent gates remain false and no model is promoted regardless of reference rank.
Failure closes this bounded diagnostic; no further seeds/strata/threshold search.

Persist all control actions, indices, original/corrected actions and stratum
labels, all draw metrics, source/parent pins, result/report and manifest. Compare
observed distribution/accounting to v4.66. Synthetic tests: literal capacities,
determinism/no replacement/directions, immobility/zero, invalid subset, exact
drawdown/top5, ranks with ties, pooled cross-fold drawdown, immutable full replay
and overwrite refusal. Full suite and scoped independent pre/post reviews;
retry unavailable reviews and track pending status. Do not alter parent sources.

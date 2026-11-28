# Longer-budget EMA design decision

The design selects1048576steps per cell:64 complete16384-transition rollouts, four times the completed v114 budget. Six fresh cells retain control/soft and seeds42/43/44; total6291456transitions. This is a finite-budget test of the user's unresolved concern, not a claim that1M is sufficient or profitable.

Existing262144checkpoints cannot safely stand in for an uninterrupted continuation because full environment/RNG state was not saved. The chosen design therefore restarts fresh, requires scientific-prefix reproduction at262144, then continues to the fixed endpoint. All recipe, source, data, transform, economic and architecture choices stay fixed. Old v114 INSUFFICIENT_SUPPORT remains unchanged.

The prefix check itself could perturb continuation if it constructs a reference model and consumes/reseeds RNG. Independent review identified this before implementation. The corrected protocol requires observational archive/state comparisons and a synthetic uninterrupted-versus-instrumented continuation test covering all RNG and live recurrent/environment/optimizer/normalizer state. Equality only at262144 is insufficient.

Evaluate524288 for descriptive progression only and1048576 for the fixed primary decision; all model fitting precedes evaluation.108new unique streams,18additional final reload repeats,384saved checkpoint pairs. No best-checkpoint selection or performance-based early stopping. The original primary economic gates stay intact; temporal improvement within each arm is a separately labelled secondary assessment that cannot override primary failure.

Saved timing metadata project approximately14hours including two20minute breaks; communicate14-18hours, with24activehour and4GiB hard-budget intentions enforced cooperatively. Pair storage estimate2.306GB before diagnostics; require6GiB free before any approved launch. Timing metadata are approximate and implementation may add overhead. See resource_estimate.json for arithmetic, protocol.md for limits and design_review.json for review status/scope.

No new market payload, policy inference, fit or production/experiment implementation was performed in this design task. Only research documents, preserved root snapshots and metadata-derived evidence were written. Installed source inspection supported the constant-schedule hypothesis; it does not replace implementation tests or actualprefix checks.

Next: isolated implementation and synthetic readiness verification of this exact protocol, only after user approval. A later marketrun requires separate explicit approval after code/runtime/artifact readiness and updated ETA. There is no runnable new training command at this stage. Protected outcomes, collector and live orders remain untouched.

# v152 — Recurrent sequence-start sensitivity completed

The registered result is **LOW_EFFECT_AT_TESTED_ANCHORS**. All six initial/final policy anchors completed and passed the predefined support and numerical checks. Replacing stored sequence-start recurrent states with states regenerated from the true episode reset under the same current weights produced effects below both registered screens in every measured trace. Close this bounded hypothesis branch; these results do not justify implementing burn-in or recurrent-state refresh as a repair for the negative BTC returns.

This is a local policy-output/PPO-surrogate diagnostic, not a profitability comparison or proof that recurrent state can never matter. It does not establish the single primary cause of the original model's losses. The prior **NO_CONSISTENT_MARKET_TRANSPORT** economic gate remains unchanged.

## What was tested

The original v147 design was retained: ordinary control policies for seeds42/43/44 at initial and final1,048,576-step checkpoints, with their corresponding saved Adam and normalizer states. Each disposable anchor collected one native2048x8=16,384-transition TRAIN-fit rollout and completed10epochs/80Adam calls. At epochs0/1/5/10, the probe compared stored versus regenerated sequence-start states at identical current weights, fixed observations/actions/advantages and all ten registered cyclic layouts. Eval mode and two paired train-mode dropout traces were retained. The suffix starts were detached in both branches; this did not compare longer-gradient training against the native optimizer.

Initial42 was retained unchanged from its completed v150 run through32 verified hardlinks and its original source contract. Only the other five anchors were run in v152. All six anchors contain all four probe points; no KL early stop or insufficient-support exception was used. No extra rollout, seed, epoch or favorable checkpoint was selected after observing results.

## Measurements and registered decision

The table reports the maximum cut-eligible mean total variation and clipping-flip fraction over all post-update points and all three traces for each anchor. These are maxima of trace means, not maximum per-row differences. Repeated exposures are not independent market observations.

| Anchor | Unique eligible rows | Unique cut-eligible rows | Cut-eligible exposures per trace | Max mean TV | Max clipping-flip fraction |
|---|---:|---:|---:|---:|---:|
| initial42 |350|312|1133|0.0000004462|0|
| initial43 |385|324|1164|0.0000012319|0|
| initial44 |382|323|882|0.0000009844|0|
| final42 |360|322|1199|0.0000842003|0.0016681|
| final43 |382|324|1145|0.0000964003|0|
| final44 |360|307|851|0.0003492996|0|

The prospective support floors were128unique eligible rows and32unique cut-eligible rows per anchor; all passed. The descriptive effect screen was meanTV>=0.01 OR clipping flips>=0.05. Every post-update trace stayed below both. The largest meanTV was0.0003492995641, about28.6times below0.01. The largest clipping-flip fraction was0.0016680567 (0.1668%), compared with the5% screen. These engineering screens are not confidence intervals or economic significance thresholds.

Clipping flips use the sign of the normalized advantage and exclude rows within1e-4of the relevant clipping boundary from the flip numerator; the denominator remains all cut-eligible exposures. Zero-update and reset-aligned numerical controls passed at the fixed1e-5tolerance. The original all-valid surrogate denominator was preserved. The maximum absolute cut-eligible surrogate delta with that denominator was1.66744167e-6. Full all-row/eligible/cut-eligible metrics, including ambiguity fractions and denominators, are retained in readout.json and the per-point arrays; the table is a summary only.

There are24registered anchor/epoch points and72mode traces, each with163,840saved sampled exposures plus separately asserted reset-aligned controls. All six complete anchors contribute98,304scientific transitions and480Adam calls. Cumulative charged reservations are110,160 because all failed and pending reservations from earlier attempts remain counted; the excess is not additional completed usable data.

## What this adds to the previous evidence

v146 measured24.22%of eligible optimizer exposures starting their sequence at a mid-episode cut, but could not determine the numerical effect of that stored state. This study directly measured that missing effect at six fixed initial/final anchors and successive update points. The effect is low in this tested scope. A cut frequency by itself should no longer be presented as evidence that burn-in will solve these losses.

The result does not cover every historical intermediate weight, every trajectory, other seeds/recipes or all possible indirect cumulative effects. It measures output and surrogate sensitivity under fixed current weights, not the return of a separately trained corrected policy. Small local effects cannot prove global causal irrelevance. Nevertheless, the preregistered rule explicitly closes this branch when all six sufficient anchors stay below the screen, and that rule is retained.

v142's matched market study remains the direct economic evidence: all72unique policy streams had negative net and negative gross PnL at actual execution prices, and the entry-only actor treatment failed consistent improvement across seeds. Those gross outcomes already include execution-price friction; they are not a frictionless counterfactual. v96forecast transfer and v126fit-chronology probes remain relevant, scoped negative evidence. This diagnostic neither repeats nor overturns those findings and does not establish absent market signal as the unique cause.

## Integrity, recovery and resources

The five fresh anchors completed at2026-10-19 11:05:23 Asia/Colombo,1169.1488865seconds after the new controller entered execution. Combined scientific charge, including earlier failed attempts, was1450.085088seconds against3600. Current run completion charged44,720.9273495whole-task seconds against48,795.5552541; the large carried debit includes the disclosed earlier chat interruption and is not represented as compute time. Final readout/review/closure continues to be charged separately through closure_budget.json.

No failure receipt is present; fresh process inventory found no owned controller/worker. There were2370resource samples with no recorded guard violations. Maximum sampled private memory was2,707,947,520bytes; reported OS lifetime private peak2,710,601,728bytes. Minimum sampled host available was3,346,595,840bytes and commit headroom24,936,779,776bytes, above the3GiBfloors. Completion physical artifact usage was671,576,387bytes against1GiB across all attempts with hardlinks counted once. Sampling does not certify every instantaneous condition. No I/O retry transaction was recorded in this execution; successful completion does not identify the originalv150locker or prove future OS errors impossible.

The readout reverified completion-file identities and196source/input plus1807runtime pins. Independent verification additionally reconstructs exposure geometry and arithmetic, retained provenance and predecessor inventories, clocks, quotas and the unchanged classification. See independent_result_review.json and independent_saved_checks.json for exact final verification status and scope. The readout's original PENDING review marker is preserved; the separate final receipt supersedes it without rewriting the saved scientific output.

Frozen weights, RNG/mode restoration, exact optimizer trajectory and unpersisted reset-control suffix outputs retain their source/runtime/mechanical-test scope. Saved probability/geometry/arithmetic verification is independent; it is not a fresh frozen-model replay. No protected TEST/September/VAL, collector restart, production change or live order was used. Original artifacts and failed attempts remain preserved.

## Decision

**Close the recurrent-state sensitivity diagnostic. No new experiment or production change is selected.** Do not rerun this comparison, add recurrent burn-in, deepen the network or launch2Msteps merely because the overall profit objective remains unresolved. Current evidence supports narrowing this hypothesis, not promising a new fix.

See next_decision.md for the evidence-linked disposition of remaining candidates. A new task needs a genuinely new discriminator tied to the original PPO and a decision that would change adoption; no such intervention is prescribed by this readout. The profitability objective remains open. There is no command for the user to run from this completed diagnostic.

References: original147/proposal.md; readout.json; saved_summary.json; run/completion.json; retained_anchor.json; independent_saved_checks.json; independent_result_review.json; v146/report.md; v142/report.md; v143/decision.md; v144/report.md; v145/report.md. Paths to predecessor reports are recorded in next_decision.md.

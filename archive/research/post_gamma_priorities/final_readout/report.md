# Current-contract random-reference readout

1 November2026. **COMPLETE â€” primary saved verification and separate primary gate review passed. Descriptive outcome: MIXED; neither D nor U meets the unchanged all-seed/all-block above-range or below-range rule. No profitable candidate selected.**

[Verification](verification.json), [primary review](review.json), [all base/stress block and pooled tables](tables.md), [machine-readable comparisons](comparison.json), [original design](../null_reference_decision.md).

## What the benchmark adds

All six PPO policies have better pooled base-cost mean log growth than all20 uniform random paths. That broad comparison alone is misleading for low-participation seed43: much of its apparent advantage disappears against its propensity-adjusted reference. Seeds42/44 retain some descriptive relative advantage at base costs with similar activity, but superiority is not uniform across blocks/seeds and stress results are mixed. This is evidence of heterogeneous policy performance, not proof of profitable predictive alpha, a single root-cause bug or universal inability to learn.

The original D/U gamma result stays NO_CONSISTENT_DISCOUNT_IMPROVEMENT. Benchmark ranks do not revise that gate or select a favorable model. No additional fit is justified by this result alone.

## Primary results â€” each training seed retained

All cash values below sum57 separately funded10,000USDT mandates. They are NOT returns from one10,000USDT account. Rank21 means above all20 references on mean log growth; rank1 means below all. Rank is descriptive, not a p-value. Random seeds reuse the same market history.

| Policy | PPO net | Adjusted random mean | Adjusted net range | Adjusted rank /21 | PPO / adjusted mean trades |
|---|---:|---:|---|---:|---:|
| D42 | -3,342.93 | -4,886.05 | -6,433.28 .. -3,557.55 | 21 | 773 / 785.6 |
| U42 | -3,637.04 | -4,849.78 | -6,020.37 .. -3,436.10 | 20 | 789 / 797.8 |
| D43 | -822.25 | -1,129.71 | -1,754.97 .. -652.35 | 15 | 179 / 180.4 |
| U43 | -1,374.38 | -1,329.49 | -1,830.77 .. -841.01 | 12 | 210 / 210.9 |
| D44 | -3,173.01 | -4,587.41 | -5,978.10 .. -2,988.54 | 20 | 790 / 799.2 |
| U44 | -3,610.97 | -4,587.41 | -5,978.10 .. -2,988.54 | 17 | 790 / 799.2 |

Common base-cost context on the same57mandates: **HOLD0**, always-LONG -4,488.44, always-SHORT -4,791.38, uniform random mean -4,916.25 USDT (range -5,904.63..-3,978.85). The [full tables](tables.md) put HOLD, constants, uniform, every PPO policy and its adjusted reference in the SAME table for every block/cost and pooled result.

- **Seed42:** D's pooled adjusted rank is21/21, but block ranks are21,11,19; U's are21,19,12, pooled20. This does not satisfy all-block/all-seed superiority. D and U have773/789trades versus adjusted means785.6/797.8, so the pooled base advantage is not accompanied by the large activity reduction seen in43. Occupancy and direction remain imperfectly matched.
- **Seed43:** D has179trades versus adjusted180.4; U210 versus210.9. Adjusted net SDs are329.87/281.25 USDT, with nonzero risk and activity, not HOLD-equivalence. Both pooled uniform ranks21 fall to adjusted15/12. D block ranks8,20,15; U10,1,17. U43/block2 is below the adjusted range, but that single result cannot establish consistent anti-selection. U43 traded SHORT exclusively in the saved paths; the balanced adjusted reference is not a direction-matched control.
- **Seed44:** q=1 in both arms gives identical adjusted random paths for D44 and U44; those are duplicated benchmarks, not40independent paths. D pooled rank20; U17. Block ranks18,14,21 and11,18,19 do not meet the consistency gate. Always-enter policy direction changes future eligibility, so this remains an end-to-end comparison, not isolated directional prediction at fixed entry timestamps.

## Participation, costs and HOLD

Uniform base mean participation is792.7trades and fees1,765.36USDT. D43's adjusted reference has180.4trades and fees402.56; U43's has210.9trades and fees470.40. PPO D43/U43 fees are395.36/467.20. Reducing random entry propensity substantially improves the random benchmark's net result, explaining why the uniform comparison overstated the apparent advantage. It does NOT identify the sole causal contribution of participation: durations, exposure, direction, prices and account paths also change.

HOLD is0cost/0return/0trades. Every PPO's pooled base and pooled stress result is negative, and every20-path pooled random result is negative; none beats HOLD economically at the pooled level. Across the852individual reference streams,851net values are negative; the sole positive is adjusted D43/block2/base/RNG2026110106 at+103.46. It is disclosed, not selected. The earlier PPO D43/block2/base +47.77 remains the isolated positive PPO block. Neither exception establishes robustness.

For seed43 the adjusted trade ranges across57mandates are164â€“205(D) and198â€“231(U), not a nearly flat reference. Mean occupied-bar proportions differ too: PPO D43 7.18% versus adjusted8.08%; PPO U43 8.36% versus9.24%. All block-level achieved-minus-target trade/occupancy gaps, turnover, gross, fees, funding, side proportions, drawdowns and paired uniform/adjusted differences are disclosed in the full tables and arrays. q*E reasoning must use the random path's endogenous eligible opportunities; calibration q*E_PPO=N_PPO is an identity, not a guaranteed expected random trade count.

## Stress and consistency

Stress changes spread/slippage while retaining fees and the frozen base-derived q values. Pooled adjusted ranks under stress are D42=17, U42=7, D43=14, U43=9, D44=19, U44=11. All pooled nets remain negative. Stress is reported separately and cannot rescue a base gate. Neither D nor U is consistently above or below either reference under the fixed all-three-seed/all-three-block rule. **Keep the mixed result; no extra seeds or relaxed gate.**

## Integrity and measured scope

-852exact job identities:120uniform,720adjusted,12constant-direction. Each has19mandates:16,188reference mandates and16,576,512transitions. Calibration18jobs/342mandates/350,208transitions gives combined16,926,720. All required horizons complete; no failure file or surviving owned reference worker at completion inspection.
-All852JSON hashes bind to completion; each JSON binds its NPZ. Every saved q equals its frozen policy/block value. Launch and completion both bind the frozen q/RNG identity and unchanged code. Per-output JSON does not repeat every freeze hash; provenance is transitive through the launch/completion bindings. An independently written SHA-256 counter implementation reproduced every saved reference action using fixed keys and eligible flags, providing stronger direct evidence than a hash label alone.
-Saved-array checks recomputed equity/reward/log growth/DD, executions, ledger cash/gross/fees/funding, counts, side/exits/holding/turnover and reconstructed occupancy/eligibility from trade timing. All19-mandate denominators verified BEFORE rank calculations.42retained deterministic PPO/HOLD passes were verified without model replay; base participation reconciles to frozen calibration.
-62original source files and5runtime sources verified; original TRAIN/transform byte hashes match (no market rows decoded during readout). Complete saved-source/model artifacts remain untouched. Generated environment quota512 was not repeated.
-Reference execution4,634.475active seconds (77.24minutes), zero cooling because five hours was not reached; about194.09MiB reference artifacts. Calibration54.15seconds is separately recorded. Final saved verifier21.56seconds. Two earlier verifier attempts are retained: they used overly strict float64 sum comparisons against JSON containing native float32 accumulated values. Corrected verifier preserves original0.005per-trade accounting tolerance and checks accumulated float32 rounding separately; no output, policy or economic threshold changed. Exact action/calibration equity identities remain exact.
-Verification and saved gate review are by the primary agent, not an independent reviewer or a fresh market simulator replication. Economic assertions cannot establish unseen-data performance or live fill accuracy. Small arithmetic tolerances are not statistical confidence intervals.

## Decision and next work

**Close this exact random benchmark. Do not restart it, expand the random seeds, selectD42 as profitable, or launch another long PPO run.** The new evidence prioritizes the economic-signal question and cautions against interpreting uniform-random superiority as learning success, especially for seed43. It does not establish that PPO is actively anti-selecting everywhere or that execution explains all losses.

The highest-value next task is **design-only selection of one economically motivated entry-signal hypothesis**, explicitly mapped against the completed one-hour finite-class, neural/tree transfer and regime studies. PriorityHigh / ThinkingHigh. No training, new feature collection or production changes in that design. It must state the tradable mechanism, causal inputs, appropriate target and matched cost/participation null, what is genuinely new, and a PROCEED/REJECT decision. A48-bar horizon is not justified solely by the existing trailing threshold. If no new premise survives that mapping, pause this baseline's tuning rather than manufacture another test. This is a next decision, not a newly started experiment or profitability promise.

The one-time completion monitor is no longer needed and is removed. Root status/README/current ledger are updated; prior bytes retained in the publication baseline mapping.

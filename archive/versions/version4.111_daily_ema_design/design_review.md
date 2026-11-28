# Independent design review

**APPROVED FOR IMPLEMENTATION DESIGN**, 2026-10-14. No unresolved design blocker remains. This receipt does not provide implementation readiness, source-preflight verification, training launch clearance or promotion approval.

Reviewer: independent `daily_ppo_review` agent. Reviewed current root decision/default registry, v4.110 completed ledger and previously reviewed conclusion, the v4.111 protocol/progress, and inherited v4.109 recipe/gates. Independently verified all 31 entries of v4.110's final manifest using v4.111's exact root-baseline mapping. No market payload, raw archive, policy inference or fit was accessed or executed for this review.

Exact protocol SHA256: `5118768ca832cd26b9708cd8df437fe7ba45a8ca27b7e7ea868f49022612c95c`.

## Analytic suitability and isolation

For finite real z, g(z)=5z/(5+|z|) is odd, continuous, strictly increasing, sign-preserving, bounded strictly between -5 and 5, with derivative 25/(5+|z|)^2 and derivative 1 at zero. The fixed coefficient derives from the existing bound. This is a defensible single preregistered nonlinear compression candidate without a fitted threshold or empirical performance search.

The protocol correctly limits its interpretation: g changes values inside the old bounds too (for example z=5 maps to 2.5), compresses local sensitivity increasingly at larger magnitudes, and preserves standardized-z ordering rather than raw-gap ordering when the rolling denominator changes. Centering in MarketVecNormalize can change sign. Float32 and subsequent clipping can still merge distinct inputs. Therefore this is a whole-channel representation comparison, not a pure identification of the effect of recovering hard-clipped magnitudes, and it is not lossless. A decline or improvement would not uniquely establish clipping as the cause.

Only the daily ema_cross channel changes. Keeping the rolling volatility denominator, all other raw feature/execution inputs, observation width, architecture and economics fixed makes this narrower than raw-gap replacement, a daily-family ablation or broad rescaling. Different target-channel running statistics and downstream LayerNorm/trajectory effects are legitimate consequences of the intervention. Actual policy-dependent account observations need not match across freely acting arms; bitwise non-target equality is correctly required under scripted matching actions.

Prior evidence supports investigating this channel: v4.110 established current-lineage upstream magnitude collapse, while dist_EMA_50 showed much lower saturation. Neither that audit nor the failed v4.109 whole-family removal establishes that this transform will improve learning. The protocol preserves that uncertainty and keeps older gates closed.

## Access, controls and decision rules

The design reuses the exact bounded v4.110 source contract, original initialization, timestamp-first numeric cutoff and causal reconstruction helpers. Full-container hashing permission is distinguished from parsing excluded future numeric rows. Requiring current TRAIN hard-clip reproduction at the unchanged tolerance, prefix/availability checks and immutable aligned z/g artifacts before fits is appropriate. The existing builder-byte mismatch remains a limitation on full-pipeline provenance. Explicit version-module loading prevents accidental use of the wrong generic core module.

Fresh matched controls are required rather than treating historical v4.109 models as new matched controls. Six cells, the same seeds/order structure, fixed recipe/chronological partitions, final-only endpoints, economics, numerical margins, support/drawdown/profitability gates and runtime/cooling limits preserve the prospective comparison. Reused consumed-development blocks are explicitly not fresh confirmation evidence. The design is informed by earlier results, but the formula is selected before fresh outcome access and no search among transforms, new seeds or longer runs is permitted after viewing results.

HOLD summaries are now explicitly persisted; post-load evaluation reseeding, legitimate adverse early terminals, exact endpoint replay and full-horizon requirements retain the previously reviewed corrections. Relative improvement, inactivity and a positive exploratory engineering screen remain distinct from profitability confirmation or executable-live performance.

## Required implementation and preflight checks

These remain pending and do not become passed by design approval:

- Load only the pinned inherited helpers through explicit module identities, with the inherited access contract, registry, runtime and normalizer/source/data checks intact. Do not import a legacy runner or broaden raw scope.
- Compute g from reconstructed preclip z, never from the stored plateau. Use numerically safe float64 evaluation and reject nonfinite outputs before float32 conversion. A naive finite-input multiplication by 5 can overflow near float64 extremes; synthetic tests should cover extreme finite inputs or enforce an explicit safe-domain/output check without changing the registered mathematical transform.
- Verify control reproduction and exact index/row/schema alignment; prove only the target stored feature changes and scripted raw economics remain equal. The immutable transform identity must travel with checkpoint/pair/reload metadata, including terminal observations.
- Quantify float32 collisions and final-normalizer clipping using the fixed formula; do not repair them by changing its coefficient after inspection. Preserve reconstruction/provenance limits and distinguish offline frozen normalization from online training exposure.
- Prove paired initialized tensors, reset schedules, finite training budget/cooling, completed-update checkpoints, interruption/no-overwrite behavior, evaluation seeds and exact unchanged gates with synthetic tests and a six-cell smoke before the required independent implementation-readiness receipt.
- Perform current process inspection and verify immutable source/data/transform/runtime/readiness bindings before any market fit. Any unsuccessful numerical/data preflight stops before fit and preserves its evidence.

**Unresolved design findings: none.** Design approval is limited to the exact protocol hash above. A protocol change requires revalidation. Implementation readiness and final-result review remain separate pending gates; no further human reconfirmation is inferred for work already authorized.

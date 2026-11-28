# Conditional entropy comparison — conclusion

All six65536step fits completed. Original gate FAILS for all three signal seeds;
null controls valid. Entropy0 is not adopted. Frozen v487entropy0.03 remains the
stronger research baseline, not a market-ready or fully passing candidate.
Registered2929.032s; combined independent2938.234s (~48min58s), below7200s.

| Arm | Seed | Deterministic mean net | Sampled mean net | Deterministic DD% | Sampled DD% | Trades det/sample |
|---|---:|---:|---:|---:|---:|---:|
| signal | 42 | 0.00000 | -1.14373 | 0.00000 | 0.41790 | 0/17 |
| null | 42 | 0.00000 | -2.97891 | 0.00000 | 0.41490 | 0/5 |
| signal | 43 | 94.49640 | 41.30441 | 0.06714 | 1.24549 | 43/57 |
| null | 43 | 0.00000 | -1.17477 | 0.00000 | 0.82808 | 0/9 |
| signal | 44 | 130.28905 | 81.73687 | 0.06714 | 1.30954 | 59/72 |
| null | 44 | 0.00000 | -6.05732 | 0.00000 | 0.83405 | 0/10 |

Seed42 deterministic all-HOLD earns0 with0trades; sampled mean is negative with
17trades (<32). Seed43 has positive returns/capture/trades but sampledDD1.2455%
exceeds1%. Seed44 also positive but sampledDD1.3095% exceeds1%. No gate relaxed.
All fits had2048Adam steps and1024entry opportunities, so differences are not
explained by different total optimizer-step counts. All initial weights and
exogenous training paths match the historical arms.

Compared with v487, entropy removal lowers signal mean returns for seeds42/43
in both modes; seed44 improves modestly in both modes, but still fails risk.
Matched diagnostics show seed42 argmax accuracy50.78125% (the NONE proportion)
and deterministic0trades. Seeds43/44 argmax accuracy90.625%/100%; sampled mean
net39.39/64.30, while seed42 is-0.38. Fewer NONE entries alone cannot establish
success: avoiding all trades also removes profitable opportunities.

This rejects the claim that removing entropy alone reliably repairs the new
actor objective at the registered budget. It does not show entropy is universally
required or that a decaying coefficient will succeed. The original v489 result
(85of88NONE entries against HOLDargmax) remains valid; broad probabilities can
coexist with a need for exploration during learning. This total recipe comparison
does not isolate an entropy-gradient mechanism.

The completed2x2 descriptive interaction(v490-v487)-(v485-v483) is mixed.
Signal sampled mean-net interactions are-55.4324,-24.0055,+3.8286 byseed42/43/44;
deterministic-128.0894,-14.9812,-7.8510. Three synthetic seeds do not establish
population significance. Reported conditional/difference-in-differences values
are independently reconciled from raw ledgers, not cherry-picked.

## Decision and next boundary

Do not adopt constantentropy0, launch2Mtraining, or promote a market model.
Keep v487 fixed as research baseline; no production file changed. Before another
fit, consolidate this completed2x2 against the production-aligned control gate.
A possible next bounded hypothesis is preserving initial exploration and then
reducing it with a preregistered schedule, rather than removing it from step0.
That is a proposed test, not an implemented fix or diagnosed cure; no schedule,
new training or additional market evaluation has been started. It would need
one fixed schedule, same seeds/paths/costs/gates, equal budget and independent
review. Avoid an open-ended sweep of coefficients or thresholds.

## Verification

Six model/normalizer pairs,94artifact hashes,12baseline replays,12zero matches,
12final reload streams and48same-environment causal replays complete. Independent
saved-numeric audit reconciles48new ledgers,12conditional matched baselines,
18references and24historical factorial final streams, all gates, conditional and
interaction deltas, checkpoint recipes/support and original pairings. Pre-run
review interrupted by usage limit was recovered; no review skipped. Fresh33
related tests and3launch-specific tests passed. See [receipt](independent_review.json)
and [pre-run review](pre_run_review.md). No independent OHLC execution reconstruction
or policy forward audit; saved arithmetic/metadata verification is scoped as stated.

No market rows, protected-test/September evaluation, collector restart, live
orders or Oracle actions. Passing any synthetic test would not prove BTCprofit.

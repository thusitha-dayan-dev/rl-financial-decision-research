# Entropy removal alone is insufficient

The registered comparison completed all six treatment fits at exactly 65,536
transitions each. Training and registered checks finished at approximately
22:29 Asia/Colombo on 2026-10-08. Independent numeric review was completed during
the subsequent user status check. All three treatment signal seeds fail the
unchanged original gate; null controls remain valid. No candidate is promoted.

Only ent_coef changed from 0.03 to 0.0. Initial weights, initial evaluation traces
and exogenous training paths matched the baseline. The original baseline was
reloaded and replayed exactly. This supports a paired comparison for these seeds
and this fixed synthetic budget, not a general conclusion about entropy settings.

## Results that determine the decision

Original-set deterministic signal mean net changed as follows (simulated USDT
per 256-step episode): seed42 +41.7187 to +30.7454; seed43 +6.5827 to zero;
seed44 +107.9918 to +117.1763. Participation fell from19to14trades for42 and
from3to0for43. Seed44 improved and still passes the deterministic component.

All original sampled signal means remain negative: -5.8648, -19.0930 and
-7.1982 for42/43/44. Drawdowns remain above1% for all three. This fails the
registered gate regardless of the seed44 deterministic improvement.

On the separately declared matched paths, sampled means are +0.2811, -20.9279,
and -19.1391. The small seed42 matched-path positive is descriptive only: it
does not replace the original sampled gate or establish robustness.

Removing the entropy bonus reduced entry entropy for signal42/43 (about1.0822
to1.0636 and1.0758to1.0312 nats on sampled histories), but signal44 remained
almost unchanged at1.0932, near ln(3)=1.0986. The mean probability of the correct
class is still only39.2%,42.0%,36.5% respectively. Reduced entropy does not mean
the correct action has become reliably preferred: seed43 chooses HOLD on every
deterministic opportunity, missing all55directional cues. Seed42 misses49of63.

Seed44's identical sampled returns are not proof of identical model weights or
probabilities. Its distributions changed slightly without changing the observed
selected-action outcomes under these fixed random draws. Null controls also
change, with mixed return deltas, while remaining nonpositive on the gate sets.

## Interpretation and next bounded diagnostic

The entropy coefficient has observable effects but removing it alone does not
solve this fixed-budget learning task. Do not adopt entropy0.0 in production,
increase layers, lengthen this batch, or claim entropy was the sole root cause.
No new reward/accounting or action-sampler defect was found by the scoped checks.
The result is compatible with remaining weak/sparse policy learning and biased
participation; it does not identify the mechanism by itself.

Next, measure decision-specific policy learning before another full training
comparison. In a separately registered bounded diagnostic, instrument a fixed
rollout and discarded optimizer updates to split eligible entry transitions from
non-entry transitions. Measure raw/normalized advantages by cue and chosen action,
policy/entropy/value gradient contributions, clipping and target-KL stopping,
and before/after cue-action probabilities. Keep the original and zero-entropy
checkpoints paired, handle recurrent padding and masks explicitly, and record
the sampling density (one entry opportunity per64steps). Reconstructed optimizer
state or fresh rollout conditions must be disclosed; do not claim replay of the
historical updates without the original rollout and RNG state.

This can distinguish whether useful decisions have weak/misdirected advantages
or their contribution is overwhelmed by other rollout rows, and whether value
updates interfere. Those are questions for measurement, not findings yet. Freeze
probe seeds, update counts and active-time cap before execution, discard changed
weights, preserve all trained artifacts, and retain independent review. Only
then choose one intervention if supported. No such new diagnostic or fit was
launched in this completion step. BTC profitability remains unproven.

See [complete tables](README.md), [review closure](review.md) and
[independent numeric receipt](independent_review.json).

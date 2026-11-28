# Removing recurrent actor input did not recover WAIT

Completed 10 November 2026. Three local-only synthetic fits and all six-policy evaluations completed successfully. **Zero of three new actors passed the fixed combined gate.** All six policies selected the profitable direction on every trade-worthy group in the three fresh banks, but none abstained on a complete both-losing group.

| Final policies | Fresh correct trade groups | Fresh correct skip groups | Signal net, base / stress, USDT per episode | Null net, base / stress | Banks passed |
|---|---:|---:|---:|---:|---:|
| Retained direct-close + recurrent actors, each seed | 44/44 | 0/28 | +23.19 / +16.71 | −8.88 / −15.36 | 0/3 |
| Local-only actors, each seed | 44/44 | 0/28 | +23.19 / +16.71 | −8.88 / −15.36 | 0/3 |
| Fixed raw-close neighbour reference | 44/44 | 25/28 | +26.27 / +22.04 | −5.80 / −10.03 | 3/3 |

These banks contain a different fixed mix of trade-worthy and no-edge groups from the preceding comparison. Compare arms within this table. Changes in average cash between studies are not evidence of a new improvement. Group counts pool banks for display, while the gate remains per bank and per cost.

![Final comparison](comparison.png)

## What this adds to the preceding diagnostic

The preceding direct-close actors correctly abstained on all 108 both-losing fit charts but only 2–4 of 140 fresh charts. With the recurrent input removed during fitting, the three new actors now abstain on **0/108 fit charts**, while correctly choosing the profitable side on all 148 trade-worthy fit charts. Thus excluding recurrent context did not force the desired generalizable decision. It removed the fit-specific abstention without teaching a replacement in this budget.

The input intervention keeps the critic and its recurrent computation. It removes the recurrent term from the first actor MLP, retaining its bias, eight direct closes, later layers and action head. It therefore also removes the actor gradient route through that recurrent representation. Shared initial parameter digests match exactly, but initial actions/rollouts are not claimed equal. No saved numerical initial-action comparison was produced. Both arms retain the same auxiliary soft cash targets, native PPO losses, costs, sampling settings and 32,768 transitions per seed.

## Saved midpoint check

Before proposing more training, we checked the saved midpoint on the same fit charts, without fitting. The signed margin is log P(WAIT) minus log max(P(LONG), P(SHORT)). A positive margin would select WAIT.

| Seed | Mean both-losing margin at update 32 | At update 64 | WAIT probability, 32 → 64 |
|---|---:|---:|---:|
| 42 | −1.187 | −1.337 | 21.75% → 19.73% |
| 43 | −1.145 | −1.280 | 22.35% → 20.50% |
| 44 | −1.151 | −1.268 | 22.26% → 20.64% |

Both-losing soft-target cross entropy also worsened from approximately 1.49–1.52 to 1.57–1.62. All midpoint and final decisions entered. These two checkpoints weaken the specific argument that the failed WAIT action is already moving toward its boundary and just needs a little longer. They do not establish that longer training could never work, identify the entire learning trajectory, or prove a reward-sign/optimizer bug.

## Verification and completed ledger

- Three fresh fits, 98,304 total transitions, each at 64 updates. No retries or extensions.
- Six retained/new endpoints and twelve intermediate/final model-normalizer pairs verified against saved hashes. The unchanged parent evaluator was reused on three preregistered new banks.
- 6,912 full policy episodes, same economic gates, plus the original fixed reference. Runtime assertions checked frozen weights/scalers, first-action agreement and reward arithmetic. Saved-only checks reconstructed group counts and gates from saved actions, cash arrays and evaluation aggregates.
- The midpoint follow-up made 768 frozen first-observation calls, zero environment steps and zero training. Its readout remains descriptive, with no checkpoint selection.
- Previous artifacts and root baseline bytes are preserved. Review is internal verification and source inspection. No separate independent reviewer is claimed.

## Current decision

Close the local-only intervention as insufficient under the fixed budget. Preserve the real directional improvement from direct closes and all previous failed full gates. Do not apply this actor change to BTC or automatically extend the fit.

The unresolved action question is now more specific. Why does learning the profitable-direction examples suppress WAIT on both-losing examples, despite their saved auxiliary targets favoring WAIT? The next useful analysis is to measure the contributions of the two example classes to the saved local actor's auxiliary gradient and its WAIT margin. This would test interference in the current small input path before choosing any loss reweighting or new fit. It must distinguish an actor-only local derivative from the actual historical PPO/Adam update. No such optimizer claim has been established by the present work.

[Fixed plan](plan.md) · [Results](summary.json) · [Saved checks](readout.py) · [Midpoint scope](margin_plan.md) · [Midpoint results](margins/summary.json) · [Preceding WAIT diagnostic](../wait_fit_scope/report.md)

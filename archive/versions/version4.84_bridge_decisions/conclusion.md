# What the frozen decision diagnostic establishes

All six saved policies and their reconstructed initial baselines were evaluated
without fitting, on the same exogenous paths for both action-selection modes.
The 12 deterministic streams exactly reproduce their original arrays and
normalized-observation hashes. The new matched-path sampled signal means are
-0.5225, -29.1526 and -19.1391 USDT per episode for seeds 42, 43 and 44.
Deterministic means remain +41.7187, +6.5827 and +107.9918 respectively.
Thus using different market paths in v4.83 was not sufficient to explain the
observed sampled failures; this conclusion concerns these fixed realizations.

## The concrete failure pattern

All three policies retain diffuse categorical probabilities at opportunities.
Seed 44 illustrates the distinction between a useful ranking and a reliably
chosen action: on deterministic histories it takes all 59 correct directional
opportunities, but averages only 37.5% LONG probability on LONG cues and 40.5%
SHORT probability on SHORT cues. On NONE cues, average HOLD probability is
34.2%, leaving about 65.8% probability for an unnecessary entry. Its mean entry
entropy is 1.0934 nats, close to the three-action maximum ln(3)=1.0986 nats.

On matched sampled histories, seed 44 actually enters 45 NONE blocks and takes
12 wrong directions; 22 directional opportunities are missed. Correct selected
directional trades total +1757.8191 net USDT, NONE entries -1871.2866 and wrong
directions -498.9830, summing to -612.4505 over 32 episodes. These are realized
selected-action categories, not counterfactual returns. Account histories and
sizes differ after actions diverge. They explain the accounting of this trace,
not a population estimate or a causal attribution to a training hyperparameter.

Seeds 42 and 43 also show a separate participation problem: deterministic
selection misses 44/63 and 52/55 directional cues respectively. Their chosen
directions are correct, but HOLD often outranks the cue action by a small margin.
They are not rescued simply by turning sampling off. Their sampled traces enter
43 and 37 NONE blocks and take 8 and 14 wrong directions respectively.

The null controls have deterministic zero trading/return and negative sampled
returns. They are consistent with uninformative cues under these conditions.
The signal models' cue-sensitive rankings show partial learning, but their
probabilities and participation are not yet reliable across seeds.

## What this does not establish

The three-action sampler is consistent with its saved probabilities and the
declared random draws. No new action-selection, recurrent reset, normalization
mutation or reward arithmetic defect was found in the covered checks. Independent
review scope is described in its receipt. This is not proof that all production
code is bug-free. It also does not establish that three actions are intrinsically
too many, that more layers would fix learning, or that real BTC features have edge.

High entropy is an observed property. Its cause could involve entropy pressure,
weak/sparse policy updates, useful sample count or their interaction. This frozen
probe does not manipulate any of those, so it cannot decide among them.

## Next bounded comparison

The narrowest next intervention supported by the probability evidence is a
registered entropy-coefficient comparison on this same production-shaped fixture:
the pinned 0.03 baseline versus 0.0. Keep the model, all three actions, costs,
paths, optimizer settings, useful opportunities and exact 65,536-step budget
fixed. Do not increase layers or training length at the same time.

Use all three seeds with signal/null arms and matching initial weights/training
paths. Preserve the original v4.83 gate on its original evaluation sets, and add
the predeclared v4.84 matched-path probability summaries as diagnostic endpoints.
Require independent artifact/ledger checks. This is a test of one coefficient,
not a decision that zero entropy is the production setting. No adaptive grid,
temperature tuning, checkpoint selection or favorable-seed selection.

If probabilities sharpen without reliable cue participation/positive control
performance, entropy alone is insufficient. If they remain diffuse, investigate
decision-specific policy updates and useful-opportunity sparsity next. If all
signal seeds pass with valid nulls, proceed to the separately specified next
bridge stage; BTC profitability remains unproven. No new fit has been launched
as part of this frozen diagnostic.

See [full tables](README.md), [fixed protocol](protocol.md) and
[independent review receipt](independent_review.json).

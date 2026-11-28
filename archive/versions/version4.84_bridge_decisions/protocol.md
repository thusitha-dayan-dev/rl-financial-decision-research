# Frozen bridge decision diagnostic

Authorized follow-up to v4.83; no fit, optimizer step, market input or production
change. Question: does a learned argmax map supplied cues correctly while its
categorical distribution retains harmful actions? Also measure missed signals.
This is descriptive diagnosis, not a causal attribution to entropy or a new
promotion gate. No temperature, seed, checkpoint or threshold selection.

Six v4.83 cells, signal/null x seeds42/43/44, initial and final policies. Rebuild
initial policies from their original constructor and require the stored initial
weight digest; no learning. Initial normalization is the original untouched RMS.
Final models use their own saved normalizers. All observations/RMS frozen during
evaluation, true256step episode resets and recurrent state propagated each step.
Policy tensor digest and normalization digest must be unchanged by evaluation.

For each policy evaluate deterministic and sampled on the SAME original v4.83
deterministic path roots83,100,000+seed*100,8env x1024steps. Sampling RNG is root
+7919. Exactly24streams, each32episodes/128opportunities. Deterministic streams
must exactly reproduce the original12zero/final ledgers and observation hashes.
Common paths do not imply common account/recurrent histories after actions differ.
No additional reference simulations needed: original matched rule/HOLD/null
ledgers already verified. All mode/arm/initial/final exogenous hashes must agree.

Save raw requested/effective actions and economic ledger, probabilities every
step, observed cue and hidden class at each phase0decision. Hidden class is
diagnostic ground truth only, never policy input or selection/filter condition.
Check feature cue equals generated visible cue before inference; recurrent starts
align true episodes; probabilities finite/nonnegative/sum1; argmax or registered
uniform draws reproduce requested actions. Validate existing economic identities.

Summarize by hidden/visible class: counts, mean probability vector, entropy,
argmax and selected-action confusion. For signal, class0expects HOLD, class1LONG,
class2SHORT. Report missed directional cues, wrong directions and NONE entries,
their probability mass and realized64step block net/gross/fees/funding totals.
Block outcomes are observed selected-action outcomes, not counterfactual prices.
Block sums must reconcile episode net and total costs. Null cue agreement is not
predictive accuracy; report hidden and visible tables separately. Compare zero
to final, and matched deterministic to sampled, for all seeds without selection.

Up to1800active seconds for run and independent numeric review. Pin source,
protocol, tests, parent evidence and pairs before any policy evaluation; check
again at end. Preserve raw output; no overwrite or automatic retry. No larger
custom network, real data, collector or training. A5h/20mincooling arrangement
does not trigger within this cap. Independent reviewer checks implementation
before run and recomputes summaries from saved evidence after run. Finish report
and next evidence-supported recommendation; do not automatically start a fit.

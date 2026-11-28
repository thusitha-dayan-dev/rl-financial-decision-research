# v4.80 — entry clock eligibility comparison (registered before fitting)

Question: does restricting entry timing improve learning of the known synthetic
after-cost edge from v4.79? This is not market confirmation. No production
source, collector, market file, protected test or reserved September data changes.

Treatment: new entry is allowed only when flat AND the pre-action clock t%16=0.
HOLD/LONG/SHORT remain unmasked. Off-clock entry requests have no execution and
are counted separately from occupied-position requests. Phase0 with NONE cue
still allows both directions. No filtering on truth or future returns. Prices,
observations, cue/noise RNG, fees, slippage, funding, four-transition hold,
reward and termination are inherited unchanged from the pinned v4.79 fixture.
Account observations and reward normalization may consequently differ: these
are downstream effects, not separately manipulated variables. This intervention
changes feasible entries, cost exposure and position blocking together; it does
not isolate one of those mediators or remove redundant policy decisions.

Control: reuse all six verified v4.79 final pairs/results. Before new fitting,
verify their source/runtime/artifact fingerprints and numerically replay all
12 saved final evaluation streams in the original environment. Compare every
old reference array and score to the new rule/HOLD references (ignoring only
new telemetry keys). They must be exactly identical. Old artifacts are read-only.
No redundant baseline refitting; this is a paired-seed comparison against the
preserved run, not a newly randomized concurrent trial.

Six fresh flat recurrent policies: signal/null x seeds42/43/44. Exactly65,536
transitions each,393,216 new total. Same model, RNG seeds, training/evaluation
paths, hyperparameters, normalization, CPU1thread, rule/null/HOLD controls and
all absolute gate thresholds as v4.79/protocol.md. Record initial policy-state
digest; reconstruct the same baseline initial model to assert equality. Training
path digests must equal the same parent cell. No mask, action-count change,
learning-rate change, additional steps, selected checkpoint or seed sweep.

Evaluation: unchanged deterministic and sampled separate32episode streams per
cell. Original signal gate: positive mean net in both; >=50% deterministic and
>=25% sampled rule capture; max episode drawdown<=1%; >=32closed trades in each.
All three seeds required; all null means<=0. Full gate failure is reported even
if paired returns improve. Differences in mean net, drawdown, fees, funding,
trade counts and clock/occupied request telemetry are descriptive; no post-hoc
relaxation or significance claims. Different deterministic/sample paths preclude
attributing their raw difference solely to sampling.

Save requested/effective actions, pre-action eligibility, clock-blocked and
occupied requests per step alongside the complete inherited ledger. Independently
reconstruct eligibility from clock and prior position, then validate causal
ledger accounting. Save/reload every final pair and exactly reproduce both
evaluation arrays/metrics. Verify all six exact endpoints and complete hashes.
Baseline replay, references, fitting and reload fit within7200 active seconds;
independent numeric review time is added to that same cap. Existing5h/20min
cooling policy retained, though this cap is below its first break. No overwrite,
automatic resume or budget extension; incomplete work cannot pass. Preserve
pre-change guidance bytes before updating current research status.

Decision: full pass supports a separate production-semantics bridge design;
partial improvement supports only a narrower learning diagnosis. Failure with
valid controls leaves delayed credit/reward scaling/cue learning unresolved and
does not prove that real features lack edge. No automatic2M batch or trading
deployment follows either outcome. Record the next decision from all seeds.

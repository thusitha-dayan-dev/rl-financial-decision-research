# Fixed longer-budget EMA comparison — design only

## Question and scope

User approved design after v115. Does the control/soft EMA comparison at262144steps change at1048576steps with all other scientific settings fixed? v114 failed support; v115 explains mode-dependent activity but cannot establish training-budget adequacy. We test finite-budget response, not asymptotic learnability, primary historical failure causality or profitability guarantees. This document does not authorize implementation or a market fit.

Reuse v113/protocol.md and actual runner.recipe/policy_kwargs/core as the scientific baseline, v112 unit correction (1024-step episodes), v114 reliable reporting I/O, v114/v115 verified outcomes. No entropy, reward, architecture, learning-rate, feature formula, action-space, cost, seed or calendar change. No repetition of completed generic optimizer/probability investigations.

## Fixed six-cell training matrix

Fresh from zero: control42,soft42,soft43,control43,control44,soft44, in that order. Each1048576steps =64rollouts of8envs*2048steps; total6291456transitions. Same seed init, paired tensors, 1024-step episodes and SeedSequence([seed,rank,ordinal]) reset scheduling. No silent resume from v114 because full live environment/RNG continuation state was not saved. No extra seed or outcome-based extension.

Inherit exact constant LR3e-5, clip.15, entropy.03, vf.5, gamma.999, GAE.95,2048batch,10epochs,maxgrad.5,targetKL.05,Adamweightdecay1e-4,77inputs, extractor128/noattention/time4, separate128x1actor/criticLSTM and128/128heads. MarketVecNormalize settings and fresh initial RMS unchanged. The only study extension is the training endpoint; soft versus hardclip remains the same pre-existing paired intervention.

Before fit, implementation must prove with synthetic tests that changing total_timesteps from262144 to1048576 changes no learning schedule in the first16rollouts. LR/clip are constant, but progress_remaining metadata differs: audit all consumers, do not assume equivalence. Actual original runtime/package/source hashes required. No adapting pins after observing market outcomes.

At completed update262144 for EACH cell, compare actual policy tensors, optimizer state, normalization RMS/count/settings and all visited reset schedules to its corresponding v114 snapshot. Compare scientific content, not ZIP timestamps or total-budget bookkeeping. On any mismatch stop the whole study as an integrity failure; investigate, do not quietly waive equality. No market replay at262144: successful exact scientific-state reproduction permits reference to existing v114 scores, with no newly claimed independent evaluation. First-cell prefix failure avoids wasting the rest of the batch.

The prefix verifier and all checkpoint/diagnostic machinery run inside a continuing fit and MUST be observational. Preserve live environment state, recurrent hidden state, rollout-buffer state, optimizer/normalizer state and Python/NumPy/torchCPU/allCUDA RNG states. Prefer direct archive tensor/optimizer and detached normalizer-content inspection; do not construct/load another RecurrentPPO in the live fitting process merely to compare it. If any necessary reference operation can consume RNG, isolate it or restore all RNG states in a finally block and prove no other live state changes. Mandatory synthetic uninterrupted-versus-instrumented continuation equality must cover the actual verifier/checkpoint path and subsequent rollout/actions/weights/RMS/optimizer, not just equality at the check instant. A successful prefix tensor comparison alone does not prove continuation was unperturbed.

Save all completed-update model/normalizer pairs every16384steps (64percell,384total), including524288 and1048576. Retain weights/optimizer metadata, observation+return RMS, reset schedules, source/runtime/data/transform identities and per-update telemetry. All fitting completes before milestone scoring, so evaluation RNG cannot perturb a training continuation. At cell boundaries constructor seed initialization must remain original. No partial checkpoint continuation after interruption; preserve artifacts and request recovery decision. Completed cells may only be reused under an explicitly reviewed recovery plan, never a default hidden resume.

## Data and economics remain fixed

Only consumed current v4.11 TRAIN, require_access before future hash/read. Exact original TRAIN and immutable reconstructed transform digests; no raw rebuild or new dataset. Fit[0,73133), score blocks[73325,93061),[93253,112989),[113181,132937). Existing chronological embargoes and available completed daily observations unchanged. Protected TEST/September, collector and live orders excluded. Design itself reads only code/reports/metadata.

Both arms preserve fees maker.0002/taker.0005, native3xleverage/.08margin,oneposition,48bartrailingfreeze/cooldown,SLTP1.5/3,zeroentryshaping/partialfill,historicalfunding. Stressfriction_mult2 keeps original fee handling. Native same-close/OHLCbarrier assumptions remain limitations; do not add slippage back to native gross as a new counterfactual.

## Evaluation milestones and endpoint decision

262144: reference the original72streams only after scientific-prefix equality. Original INSUFFICIENT_SUPPORT never changes retrospectively.
524288: six cells (three paired seeds)*3blocks*basecost*2modes=36unique diagnostic streams. No intermediate model selection, threshold tuning, branch promotion or performance-based early stop.
1048576: six cells*3blocks*2costs*2modes=72unique streams; deterministicbase primary, sampled and stress secondary. Repeat each of18final deterministicbase streams from loaded pair for exact action/equity/reward/summary equality. Total108new unique streams,126policy evaluation passes. Reuse original6zeroHOLD summaries if unchanged source/data/economics verified; do not miscount them as fresh passes.

Use original CPU evaluation path, one torchthread, zero recurrent state, flat10000/block, frozenRMS/normrewardfalse. Original seed formula12390000+trainseed*100+block*10+cost*2+mode re-applied afterload at each milestone; same random seed does not imply matched histories across budgets. Save all original traces/ledgers/costs/termination and RNGdigest. Capture eligible-state probabilities via the reviewed single-distribution-call method within evaluation (no extra forward pass) so the same completed probability question need not be replayed later; instrumented/uninstrumented synthetic identity and native eligibility checks required. Do not alter probabilities or evaluation modes.

Net is sum of three independently capitalized blocks, not compoundedreturn. DD starts from10000peak. Horizons19735/19735/19755; legitimate insolvency/liquidation is adverse evidence, never discarded; other unexpected termination is integrity failure. Original accounting allowance B=.005*(1+2closedtrades+nonzerofundingevents) remains unchanged.

PRIMARY: apply exactly v113 screen economic rules at1048576: soft>=30closedtrades in everyseed/blockdetbase; for EACH seed pooledsoft-control gain>sumB, at least2/3blockgains>sumB, and everysoftDD<=controlDD+.01. Stronger gate additionally requires EVERYsoftseed/block/cost/mode net>B,>=30trades,DD<=.10 andfullhorizon. Use original dispositions INCOMPLETE_INTEGRITY_OR_BUDGET, INSUFFICIENT_SUPPORT, NO_CONSISTENT_IMPROVEMENT, IMPROVEMENT_WITHOUT_PROFITABILITY, EXPLORATORY_DEVELOPMENT_CANDIDATE_REQUIRES_CONFIRMATION_DESIGN. No statistical significance claim.

SECONDARY budget response, separately labelled: for each arm and each seed compare finaldetbase against its own262144reference with pooledgain>sumB,>=2/3blockgains>sumB, everyDD<=oldDD+.01 and final>=30trades/block. Report per-seed booleans and all-three-seed conjunction per arm, plus raw deltas/counts/probabilities across all milestones. No secondary result overrides the primary gate; failure to meet this rule does not prove no learning. Equal elapsed steps are not equal useful entry decisions. Preserve trajectories and support limits.

## Resource limits and stopping

resource_estimate.json derives about14hours wall from observed v114 fit/evaluation phases plus v115 replay timings. Communicate14–18hours including estimated40–60minutes cooling; this is not a guarantee. Fixed NEW-study cap24activehours including setup, hashing, fit, diagnostics, evaluations and result verification within the runner; cool20minutes after each5activehours across cells/evaluation. No more than4cooling breaks before24hcap, so maximum cooperative budget roughly25h20m excluding small boundary overruns. No promise of hard real-time kill for blocked I/O. Prior completed studies are historical resource costs, not new cooling debt; failed attempts in this new study carry into the same resource budget.

New artifacts cap4GiB including all384pairs and diagnostic outputs; measuredpair~6.0MB implies~2.31GBpairs before otherartifacts. Reserve>=6GiB free disk before launch, otherwise stop. Existing models are not deleted to make space. Byte checks at checkpoints/evaluation and final writes; finite PermissionError retry inherited114, persistent failures visible. Pin input digests and report current original inventories before/after.

Save safely at completedupdate boundaries; cooling may wait until the currentupdate/evaluation ends and this overshoot must be recorded. Preserve same live process during cooling. Exclusive runpath/lock and actualprocess inspection; no duplicatejob. Schedule requestedfollowup at measuredcompletionETA+10minutes; avoid frequent polling.

No support/PnL-based early stop or manualselection of a winningseed. Numerical/nonfinite/source/prefix/replay/budget failure stops the study and preserves evidence. If finalprimary fails, close this particular longer-budget EMA comparison without another automatic2Mextension; report any separate temporalresponse without implyingprofitability. If primaryimprovement passes but stronger fails, report descriptive improvement only and identify a specific remaining limitation before proposing any nextwork. If stronger passes, propose separately reviewed confirmation; no holdout release/promotion/liveorders automatically.

## Required stages before execution

1. Independent designreview of this exact protocol and arithmetic/resourceevidence.
2. Explicit user authorization for isolated implementation; tests cover constant-schedule prefix equivalence, completed-updatecheckpoint timing, optimizer/RMS/schedule comparisons, evaluation isolation/RNG,108/126matrix, unchanged gates, telemetry observational identity, budget/cooling/I/O failures and nooverwrite/resume. Six-cell synthetic lifecycle only, no market fit.
3. Independent implementationreadiness bound to code/runtime/protocol/input pins, fresh disk/process checks, then present concrete command and currenttimeestimate. Explicit user approval for the actual marketbatch after readiness; current design approval is not that approval.
4. On completion independently review all endpoints/pairs/traces, prefix comparison, economics and probabilityscope; update currentledger/rootdocs with priorbytespreserved. No following study automatically starts.

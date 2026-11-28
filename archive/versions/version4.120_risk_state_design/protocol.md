# Execution-risk observation ON/OFF — prospective design

## Question and authorizations

Does explicitly supplying four causal execution-risk state fields improve the existing RecurrentPPO's cost-inclusive development performance relative to an equal-width zero-field control? Only source/report-based design is currently authorized. This document does not authorize implementation or market training. No production file, protected TEST/September, collector or order is in scope.

Reuse v119 scientific settings with the original hardclip daily representation; softEMA is not promoted. One intervention: risk-field information ON versus OFF. Both arms have the same81input architecture and initialization; all existing77channels are retained unchanged. Effects apply to this field family and encoding, not a proof of the unique historical loss cause or complete state sufficiency.

## Four-field observation contract

Decision observation at close t uses the already exposed `current_step` capped as native `_get_obs` and its completed-bar close P>0. No t+1 open/high/low, future funding, future exit or liquidation outcome. Use current native float32 raw arrays promoted to float64 for arithmetic. Known ATR A must be finite and nonnegative. For one active position direction d in{-1,+1}, active stop S, target T, and favorable stored extremum X (highest for long, lowest for short):

|New channel / absolute slot|Raw dimensionless quantity|Flat state|Purpose|
|---|---|---|---|
|execution_atr_ratio /77|A/P|A/P|Raw spread/volatility context; bracket floor is already fixed at0.005*P. Do not floor this observation because spread uses rawATR.|
|active_stop_distance /78|d*(P-S)/P|0|Distance to stop active for the next candle.|
|active_target_distance /79|d*(T-P)/P|0|Distance to fixed target.|
|favorable_extremum_distance /80|d*(X-P)/P|0|Retained trailing reference; not an extra future-high/low predictor.|

Encode each raw x with g(x)=x/(0.005+abs(x)), g(0)=0. The0.005scale is the existing execution ATR floor, not a fitted/tuned percentile. Numerically use sign(x)/(1+0.005/abs(x)) away from zero, handling very small x in a safe direct branch to avoid division overflow. Compute float64 first, then cast once tofloat32. Do not clip or take absolute values of signed distances. Negative distance or zero can be legal under native state conventions; do not alter orders to force a sign. Reject nonfinite P/A/position fields, invalid P<=0, invalid direction, multiple positions, or absent required position keys; never nan_to_num them into plausible zeros. Real finite observations that round toabs(g)>=1 fail representation readiness/runtime instead of silently saturating. Synthetic extreme cases must test explicit failure. Record float32 collisions and zeros; no claim of exact injectivity after rounding.

At ordinary returned observation t, use positions after native stop/funding/settlement/trailing updates through t; their current barriers apply to the following candle. Before age48, the favorable extremum is still retained. At true termination native holdings may already be settled, so position fields are0; at sampling truncation terminal observation retains the continuing position fields. Fresh reset flat state uses its start-step ATR and zeros for three position fields. Existing direction/occupancy channels disambiguate flat zeros.

Compute the same four raw fields in both arms and apply a final ON/OFF mask only to these four outputs; OFF emits exact zeros. Feature computation must not mutate positions, native arrays, environment history or RNG. Prove parity under identical actions before comparing learned policies. Construct the complete observation inside the version-local native environment subclass, before DummyVecEnv auto-reset, so terminal_observation uses the terminal state rather than the next episode's reset state. Compare first77 outputs against a separately synchronized native environment under scripted actions, not by repeatedly calling the side-effectful native observation builder on one instance.

## Routing and architecture controls

Version-local environment/wrapper exposes n_market_features60,n_account_features21,total81 and the unchanged first77ordered channels. The existing56quant+4time slots stay at0:56 and56:60. Append the new four slots after the17account slots, never into Time2Vec. Configure CryptoSotaFeatureExtractor n_account_features21 for BOTHarms. Its accountGRN is therefore the same size in both; all other layer widths/activations/dropout, extractor128,noattention,LSTM128x1actor/critic and128/128heads remain inherited. Do not alter root custom_networks.py.

MarketVecNormalize normalizes only first60; account21 including newfields stay fixed-scale. Full81RMS serialization remains compatible only with this version's schema. Register dimension/layout, fields, gscale, ON/OFF arm and sources in every pair; reject old77normalizers/models or wrong arm on load. Do not attach81observations to old77policies. Existing DailyMask hardcodes77; reuse its scientific semantics, not that unchecked wrapper. A version-local outer adapter must preserve transform/arm/source metadata and correct terminal-observation handling. Keep `use_soft=False` and the existing hardclip transform identity fixed in both arms. Introduce a separate explicit `risk_on` field; never pass that flag through old `off`/`use_soft` parameters that would also change EMA inputs. Evaluator, pair verification and feature diagnostics must route these distinct flags explicitly.

All tensors at stepzero must be equal within each seed pair. New architecture input width changes parameterization relative tov119, so v119controls and262kstates are historical only: no claimed prefix equality or matched baseline reuse. Use fresh equal-width controls. Exact one-to-one native transition parity uses scripted identical actions, not different learned action trajectories.

## Fixed future fitting matrix and data contract

If separately implemented, independently readiness-reviewed and explicitly approved for market launch: OFF42,ON42,ON43,OFF43,OFF44,ON44, each fresh1048576steps=64rollouts*(8env*2048), total6291456transitions. No partial model continuation or outcome-selected seed. Every16,384completed update saves a pair and reset schedule:384pairs total. Random1024-step episodes and SeedSequence([seed,rank,ordinal]) unchanged. Paired reset plans equal for all ordinals visited in both arms; record unequal counts caused by endogenous termination.

Unchanged recipe: LR3e-5,clip.15,entropy.03,vf.5,gamma.999,GAE.95,batch2048,epochs10,targetKL.05,maxgrad.5,Adamweightdecay1e-4. No dropout/architecture/cost/reward/horizon/entry-mask changes. Oneposition,8%margin,3xleverage,SL/TP1.5/3,48-step trailing freeze and inherited configured cooldown; pin actual config values before execution. Maker.0002/taker.0005, historicalfunding, zeroentryshaping, partialfill0; stress friction_mult2 inherited, including its unchanged fee treatment. Same-close/OHLC barrier assumptions remain limitations. No adoption of v82next-open adapter in this comparison.

Only guarded consumed v4.11TRAIN: fit[0,73133), score blocks[73325,93061),[93253,112989),[113181,132937). Freeze existing TRAIN/transform/source/runtime hashes; no rebuilding/raw downloads or new feature data source. Hardclip daily inputs preserved. No validation/test/September payload. The design stage reads source/report/schema metadata only; implementation preflight may inspect permitted TRAIN only after readiness/access policy is satisfied.

## Evaluations and single decision

Finish all fits before inference. At262144: basecost, bothmodes,3blocks,6cells=36streams diagnostic only. At1048576: bothcosts,bothmodes,3blocks,6cells=72streams. Repeat18finaldeterministicbase streams afterload, comparing summary/actions/equity/rewards/trades/telemetry exactly:108unique/126passes. Save independent repeat digests and runtime equality receipts; do not imply separate repeat arrays unless retained. No524k evaluation or checkpoint selection. All saved weights and normalizers frozen; CPUone-thread evaluation,flat10000/recurrentzero/block, seeds12390000+trainseed*100+block*10+cost*2+mode afterload. Same seeds do not create matched recurrent/account states after trajectories diverge.

Use existing single-forward-call entry telemetry, nativeeligible reasons, executed entries and blocked requests; no new generic probability replay. Capture per-field ranges, nonfinite/saturation checks and float32 collision counts with train/eval scopes separately; diagnostics must be observational and budgeted. Record currentcritic/update metrics descriptively, not as an additional promotion gate. No predictive-correctness labels are invented from actions.

Apply unchanged economic structure with ON as candidate and OFFcontrol: all9ONseed/blockdetbase streams>=30closedtrades. For EACHseed, pooledON-OFFnet gain>sum paired accountingbounds; at least2of3blockgains>pairedbounds; eachONdrawdown<=OFFdrawdown+.01. B=.005*(1+2closedtrades+nonzerofundingevents) perstream. Primary requires all3seeds. Stronger gate also requires ALLcandidatefinalseed/block/cost/mode net>B,trades>=30,DD<=.10,fullhorizon. Failure states retain INCOMPLETE_INTEGRITY_OR_BUDGET / INSUFFICIENT_SUPPORT / NO_CONSISTENT_IMPROVEMENT; passing primary withoutstronger is IMPROVEMENT_WITHOUT_PROFITABILITY; stronger gives only EXPLORATORY_DEVELOPMENT_CANDIDATE_REQUIRES_CONFIRMATION_DESIGN.

Legitimate liquidation/insolvency is adverse evidence, not an excludedstream. Horizons19735/19735/19755 unless such legitimate termination; unexpectedtermination isintegrityfailure. Net is sum across independentlycapitalizedblocks, notcompounded. Slippage alreadyembedded, neverdeducttwice. Funding/tradeledgers and reward identity mustreconcile. PreviouslyverifiedHOLDsummaries canbereused only afterunchangeddata/economicidentity; labelreuse explicitly.

262kcomparison describesbudgetresponse and tradeactivity; no replacementofthefinalgate, bestcheckpointselection or automaticextension. If allstageparity passes butprimaryfails, close THISfixedfamilycomparison. Do notclaim riskstate neverhelps, altergates,tryfieldsubsets/scales,or automaticallystartthearchitecturecandidate. All newwork needs a new evidence-backed decision and userapproval.

## Readiness, resources and recovery

Implementation must be isolated version-local and approved separately. Required new synthetic tests: exactfieldformula/orientation/flatstate forlong/short; known-ATRfloor distinction; extremumretention/trailingage48timing; reset/exit/funding/gap/trueend/samplingterminal observation; future-suffix invariance; noRNG/state mutation; first77exactidentity; native economics/rewards/termination under identicalactions acrossOFF/ON/native; botharms81inputrouting/normalization; wrongschema/armreject; finite/overflow/float32rounding; sameinitialtensors; checkpoint/reload and instrumented/uninstrumented continuation equality; allmatrix/gate/budget/workerownership failure paths. Historicalcollision demos are NOT repeated to re-prove omission; paritytests verify the new wrapper.

No heavyweight new syntheticlearning experiment isrequired merelyforreadiness. Use bounded syntheticfixtures/smokelifecycle toverifyimplementation. Readiness mustbind actualsource/runtime/protocol/datapins; noimplementationclaimbeforetests. NoCPU/GPUfit or marketpreflight inthisdesignstage.

Freshprocessperfit, evaluationitem+repeat, anddiagnostic; shared durablemonotonic budget,5activehours/20mincooling. Oneexclusivecontroller, no duplicateworker or hiddenretry; nopartialunitresume. Fixed24activehours includingpreflight/fit/hash/eval/verification and anyfailedattempts,4GiBuniquephysicalnewartifacts,atleast6GiBfree beforelaunch. Existingmodelsarenotdeleted. Approximate14–18wallhours basedonv119, tobere-estimatedfromactualsynthetic/resourcechecks beforemarketapproval;81inputchanges preclude a guaranteedspeedmatch. No time increase withoutnewapproval. Samefailurepreservation/ownedworkercleanup as reviewed119; do not copyits consumed budget or incidentreceipt intoanewstudy. If a fitfails, preserveandrequesta concrete recoverydecision; completedcellsreuseonlyafterreviewedplan.

Independentdesignreview now; separateimplementationapproval,implementationreadinessreview,andmarketlaunchapproval later. Finishingdesign is notpermissionforanytraining.

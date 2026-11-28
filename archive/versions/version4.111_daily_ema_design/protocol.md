# Daily EMA hard-clip versus soft compression: fixed design

User approved progressing the comparison. This version is DESIGN ONLY; no implementation/data preparation/fits yet. Objective: test whether replacing one upstream hard-clipped standardized daily EMA channel improves the existing PPO at the same bounded budget. Prior109 daily-family removal failed;110 independently matched two currentFutures trend fields and found61.7431% EMA saturation. No repeat generic audit.

## Intervention frozen before new outcome access

Let r=(EMA50-EMA200)/(EMA200+1e-10), using completed daily closes and original2019-12-31 EMA initialization; z=r/(rolling30 sample std(r,min_periods4)+1e-8). CONTROL uses existing clip(z,-5,5) in current TRAIN. SOFT uses **g(z)=5*z/(5+abs(z))**. Compute float64 then existing environment float32 conversion. Reject nonfinite inputs; do not impute. g is odd, sign-preserving, strictly increasing in exact arithmetic, bounded(-5,5), derivative1 atzero and derivative25/(5+abs(z))^2 elsewhere. No learned scale, quantile, fitted threshold or coefficient search;5 is inherited from the existing channel bound, not selected from net results. Apply to reconstructed PRECLIP z, never to storedclippedvalues.

This changes the whole channel response, including values inside±5; it is not a pure recovery-only causal intervention. It preserves ordering of standardized z, NOT raw r ordering across varying rollingstd, and not necessarily sign after centered MarketVecNormalize. Floating-point rounding/final normalization may still merge values; measure that, never promise lossless representation. The remaining14daily fields, dist_EMA_50, other59marketfeatures,17accountfields, source prices/funding, action/reward/exit/network are unchanged. All77inputs retain their slots; daily masking is OFF for BOTH arms. Normalizers train separately; target-channel RMS legitimately differs, unrelated raw observation coordinates must be bitwise equal under scripted matchingactions. SharedLayerNorm effects are part of the intervention.

Alternatives declined before fits: increasinghardclip merely relocates the plateau and changesbound; rawgap substitution also removes volatility scaling; tanh can numerically flatten largez; multiple transforms would create another search. Soft rational compression keeps the existingvolatilityscale andbound while removing the finite hardthreshold. This rationale is mathematical, not an assertion that g predicts returns.

## Data/build contract

Inherit110's exact48localarchive source_access_contract.json including fullcontainerhash permission, timestamp-first numeric cutoff2023-11-10 23:45, originalwarmup2019-12-31, no network/broadrawparquet/legacyreaders. Scope remains consumedcurrentTRAIN only, guarded require_access beforehash/read. Preserve defaultregistry and protectedTEST/September. Reuse reviewed archive_close/daily_trends/align helpers via explicit version-module loading without executing audit.run. Verify their pins and runtime; no importing ambiguous core modules.

Before any fit: reconstruct z and prove clip(z) matches all132938storedEMArows at atol1e-8/rtol0 plus registered110prefix/availability checks. Create immutable version-local transform artifact indexed by the exactTRAIN decisiontimestamps, containing z and g only; hash it and sourcecalendar/provenance manifest. Never overwriteparquet. Replace only1-d_ema_cross in an in-memory copy before environment preprocessing. Assert all othercolumns/index unchanged and prices/funding identical. Same-close/fundingsemantics inherited109. Existing builderbyte mismatch remains disclosed; match onlyverifiedtwofieldrecipe, not fullbuilderprovenance.

Report before/after distinctvalues for exactpositive/negative oldplateau groups, float32 collisions, environmentclip and frozenfinalnormalizer saturation perpartition. No rank/outcome association or transformations selected using score performance. If new numerical collisions occur, quantify; nonfinite/sourcealignment/controlmismatch failsreadiness; do not change formula after inspection.

## Fixed paired training

Reuse109 reviewed recipe and environment exactly except targetfeature. Six FRESH fits: control42,soft42,soft43,control43,control44,soft44. Do not reuse109controlmodels as matchedcontrols; save provenancecomparison but newfits control runtime/order drift. Seeds42/43/44;262144steps each,8env*2048steps,16rollouts;total1572864. Fixed1024episodes with SeedSequence([seed,rank,ordinal]) starts/tradingseeds independentpolicy; pairedinitialtensors exactsame, resetschedules compared byordinal and prematureterminationcountdiff disclosed.

Fit[0,73133), score[73325,93061),[93253,112989),[113181,132937) of currentTRAIN. No modelselection, extraepochs, newseeds or step extension. PPO batch2048,10epochs,LR3e-5,gamma.999,GAE.95,clip.15,entropy.03,vf.5,maxgrad.5,targetKL.05,Adamwd1e-4. Extractor128,noattention,time4; separateactor/criticLSTM128x1;pi/vfMLP128/128. CUDA exactruntimepinned,torchCPUthreads1. MarketVecNormalize normobs/rewardtrue,clipobs5,clipreward10,gamma.999,epsilon1e-8. No previousnormalizer reuse.

Native3xleverage,8%margin,oneposition,48bartrailingfreeze/cooldown,SLTP1.5/3,entryshaping0,partialfill0,historicalfunding. Botharms maker.0002/taker.0005; stress friction_mult=2 directly preservingfees. Native same-close,makerTP,OHLCbarrier assumptions retained, not liveprofitability evidence.

Budget36activehours incldata/training/evaluation,4GiBfitartifacts plus25MiBtransform/preflight,20mincooling after5activehours. Checkscooperative, no blockedIOhardkillclaim. Exclusive rundirectory/PID; inspectprocesses before launch. Save completed-update model/normalizer each16384steps. Noautomaticpartialcellresume because envRNG isn'tfullycaptured. Estimatecompletion from observedtraining+optimizer+evaluation; requestedfollowup ETA+10min, notfrequentpolling.

## Evaluation and unchanged gates

Final262144 endpoints only;3blocks*2costs*2modes=12streams/cell,72total. Deterministicprimary, sampledsecondary. Everyblockflat10000/recurrentzero, frozenRMS/normrewardfalse. Reseed AFTERload with12390000+trainseed*100+blockid*10+costid*2+modeid forenv/NumPy/torch. SaveRNGdigest,actions/equity/rewards/trades/costs/fullhorizon/endcause. Deterministicbase all3blocks repeatloadedpair and comparearrays exactly; synthetic smoke sampledreplay too. Persist HOLD reference summary for everyblock/cost,net0/trades0; native crossing alreadyingross, noaddback attribution.

Net=finalsettledequity-10000; pooled=sumthreeindependentblocks, notcompoundedreturn. DDfrom10000initialpeak. Exactblockhorizons19735,19735,19755transitions. Legitimateliquidation/insolvency retainedasadverse, otherunexpectedterminationintegrityfailure. Accountingallowance B=.005*(1+2*closedtrades+nonzerofundingeventrowsinblock), existingconservativebound notproof. Positive net must exceedB and pairedgain sumarmsB.

Support: SOFT>=30closedtrades forEVERYseed/blockdetbase. Improvement: forEACHseed pooledSOFTdetbasenet-CONTROL>pooledsumB, >=2/3blockgains beyondsumB, EVERYblockSOFTDD<=CONTROLDD+.01. Stronger: improvement AND everySOFTseed/block/cost/mode net>B,>=30trades,DD<=.10,fullhorizon. Keep same dispositions as109: incompleteintegrity/budget,insufficientsupport,noconsistentimprovement,improvementwithoutprofitability,exploratorycandidateconfirmationdesignrequired. No relaxedgate whenHOLD ornegative; no mode/seed/blockcherrypicking; no statisticalsignificanceclaim. Consumeddevelopment+smallpairedseedset only.

## Readiness and stopping

Designreview first; then version-localimplementation with synthetic tests: analyticmapping/oddness/bounds/nearzero/order/float32collisions; reconstructcontrolandprefix; onlytargetcolumn changed; exactscriptedeconomics; schema/index rejection; sourcecontract denial; pairedinitials/schedules; endterminaltransform; checkpoint/normalizer+transformmetadata reload; fixedbudget/cooling/overwrite; evalseed andgatefixtures. Pin inheritedcode/runtime/data/transform/protocol and independentimplementationreadiness BEFORE marketfit. Synthetic sixcellsmoke validateslifecycle, notlearning.

On failed numerical/data gate preserve evidence, stop beforefit and diagnose. On failed economicgate noautomaticformula tweak/2Mextension. On passedgate only separately designedconfirmation; no collector, liveorders orprofitpromise. Final resultreview required before promotiondiscussion. Current authorization permits work without repeatedhumanpermission, but designapproval does not replace implementationreadiness.

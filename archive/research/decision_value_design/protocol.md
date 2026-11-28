# Matched finite-class entry-objective comparison

Design completed 2026-10-28. Principal treatment: **partition selection objective**, MSE versus realized stress-cost decision value. Design authority comes from the user's request to compare previous research and the completed CLOSE result and perform the highest-priority next task. This document does not constitute completed implementation/preflight or authorize an automatic unreviewed market launch.

## 1. One question and exact comparison

Can changing only the objective used to select an observable one-split rule improve later, full-cost entry decisions? Both arms use identical candidate partitions, leaf means, action tie rules, information, samples, labels, transforms, costs and output class. No PPO, critic, neural network, recurrent state, changing horizon, parameter sweep or online adaptation.

Let y_i=(y_LONG,y_SHORT) be realized stress-cost net bps; y_WAIT=0. A partition P is either no split or one feature threshold with two leaves. For each leaf l, estimate the same raw-bps two-component mean mu_l from fit rows only. Choose WAIT if both means <=0; otherwise choose the larger mean, LONG on an exact positive LONG/SHORT tie. This tie rule is frozen for BOTH arms (unlike some historical rules that chose HOLD on a positive tie). It is required to make the action an empirical maximizer.

MSE arm minimizes `SSE(P)=sum_i sum_s (y_i,s-mu_leaf(i),s)^2`.

VALUE arm maximizes `V(P)=sum_l n_l * max(0,mu_l,LONG,mu_l,SHORT)`.

Choose by exact float64 score order; exact objective ties choose the first candidate in the ordering below. Reject nonfinite arithmetic. Generated tests must compare stable grouped sums and brute-force rowwise calculations; verification tolerance is 1e-7 bps per opportunity for economics, not an optimization near-tie band. Save near-tied scores for diagnosis, never pick by outer outcomes.

The VALUE optimum is global only within the frozen grid/class. Its in-sample V is at least MSE's V by construction; that is an implementation identity, NOT evidence for the hypothesis. Failure of that inequality beyond arithmetic tolerance invalidates the run. Only later development outcomes can support an objective improvement.

## 2. Matched information and samples

Use exactly the v93/v94 one-hour h=4 contract, whose [original protocol](../../versions/version4.93_neural_transfer_protocol/protocol.md) specifies execution, features and indices. Only consumed TRAIN, with registry check before any derived/raw access; no VAL, TEST, September, new downloads or collector.

Prefer frozen `versions/version4.94_neural_transfer/registered_run/features.npz`, `arrays.json`, `fold_1.npz` through `fold_3.npz`, after checking their hashes against original preflight/completion receipts. These contain TRAIN-derived data; NPZ suffix is not an access exemption. Explicitly allowlist this ancestry and pin the exact five artifact identities before model selection. Do not import the old neural runner or execute its whole prepare/replay path. Use isolated extraction of the documented transform and membership math; no historic model deserialization needed.

Sixty features over 32 completed frames [t-31,t], flattened oldest-first to 1,920 float32 inputs. Reuse each saved fold's fit-only normalization and deterministic clipping; four time channels unchanged. Do not re-fit scalers or repair clipping within this comparison. Means/objective sums use float64 raw-bps labels without per-side standardization. Earlier quantized/clipped representation remains a limitation.

| Fold | Fit boundary B | Outer start S | Exclusive end E | Fit rows | Diagnostic middle rows | Outer rows |
|---|---:|---:|---:|---:|---:|---:|
|1|58506|73133|93061|11691|3656|4981|
|2|74448|93061|112989|14879|4652|4981|
|3|90391|112989|132937|18068|5649|4986|

Use the exact saved anchor arrays: fit stride5 with t+5<B, middle stride4 with t+5<S, outer stride4 with t+5<E. Label is available only after the exit at t+5. All fit labels therefore mature before selection; features end at t. Middle is diagnostic only: no selection, recalibration, early stopping or gate tuning. Freeze all fold rules before scoring any middle/outer data. Folds have overlapping fitted history and reused development outcomes; they are not independent replications or fresh confirmation.

For each fold construct candidates once from REAL FIT FEATURES ONLY, identically for real/shuffled objectives. Feature order 0..1919; each threshold is the fit-feature quantile k/16, k=1..15, NumPy `method='lower'`, retaining the float32 value. Left branch x<=threshold, right x>threshold. Deduplicate equal thresholds in feature order; reject splits with either leaf <64 fit rows. Do not split identical values by row index. Candidate order: no-split first, then feature index, then ascending threshold. Maximum 28,801 partitions per fold. Constant/invalid split columns are skipped identically. No calibration/outer quantile fitting and no missing-value imputation.

## 3. Economic target and meaning

At decision bar t, enter at close t+1, settle close t+5. Fixed reference quantity 1/p, p=close[t+1], q=close[t+5], side s=+1/-1. At crossing c, executed a=p(1+s*c), b=q(1-s*c):

```
gross_bps    = 10000*s*(q-p)/p
crossing_bps = 10000*s*((a-p)+(q-b))/p
fees_bps     = 10000*0.0005*(a+b)/p
funding_bps  = 10000*s*sum(rate*mark*event at t+2..t+5)/p
net_bps      = gross_bps-crossing_bps-fees_bps-funding_bps
```

Fit to c=.0005 only. Evaluate the same frozen actions at c=.0001 and .0005. Both include user-reported taker5bps/leg. Maker2bps is unused; these crossing assumptions are not live-fill estimates. Funding at entry excluded, exit included. No double slippage or fixed8bps subtraction to fabricate low-cost values. Stress labels must match v94/v63 references to absolute1e-7bps; both-cost components must reconcile literal cash orders before selection.

If lower-cost components are not in saved references, their future reconstruction may read ONLY the registry-approved original TRAIN through an isolated reader, verifying provenance and matching saved stress labels/features first. No production environment stepping and no unknown arbitrary archive paths. A mismatch stops; do not regenerate a baseline under changed semantics.

At each scoring opportunity the account proxy starts flat, uses fixed reference notional, and closes fully. Consecutive outer trades can share an exit/next-entry timestamp; charge separate orders, close first, no netting. WAIT pays zero and uses the same next opportunity time. No compounding, liquidation, native stops, leverage or intratrade account drawdown is simulated. Report sums of fixed-notional bps and per-opportunity value; never label them account returns. This is an entry-information diagnostic, not the full PPO strategy. Continuation after paid entry is deliberately excluded: its sunk costs and future eligibility would require another estimand.

## 4. Controls and fixed work

For each of three folds select MSE and VALUE on real labels and on one jointly shuffled LONG/SHORT label matrix. Reuse the saved v94 permutation (original default_rng(10000+fold)); assert it is a bijection. Do not shuffle features or independently shuffle directions. All evaluations use true later outcomes. This is a negative-control reference, not a calibrated time-series null distribution.

Exactly **12 selected policies**: 3 folds x2 objectives x2 label kinds. Both objectives can share a single scan per fold/label kind; six scans, at most172,806 partition score pairs. Equivalent exhaustive action enumeration is at most1,555,254 leaf-action combinations (9 per two-leaf split, a conservative bound including no-split). No optimizer iterations, Adam steps, PPO fits or trial seeds.

Add fixed zero-fit WAIT, always-LONG, always-SHORT and the REAL fit-only best constant action for each fold. The no-split candidate already includes this last policy; report it separately to expose market-direction effects. No new predictor fits for controls. The MSE control must be newly selected in this exact class; old boosted trees are contextual evidence only.

Fit memberships sum44,638; copied once for real/shuffled yields89,276 labelled memberships, not independent samples. Middle+outer memberships sum28,905; four learned arms yield115,620 scored row/arm decisions, then two costs on identical actions. Save fit diagnostics too. Stream feature columns rather than duplicating every candidate's predictions; output only selected rules, selected predictions/actions, scores and receipts.

One CPU thread, serial folds; no GPU. Scientific ceiling is the finite work above; no arbitrary healthy-fit elapsed timeout. Record actual time, including failed attempts. New output <=256MiB; worker RSS <=2GiB; host available physical/commit >=3GiB and disk >=1GiB before execution. Inspect actual processes and forbid duplicate run/output overwrite. If five active hours accumulate, retain the20minute cooling arrangement, although a small finite scan is intended. No automatic retry, new threshold grid or budget extension. Existing historical failures are not reprocessed or rewritten.

## 5. Readout and decision fixed before implementation

For every arm/fold/cost report trade counts/directions, active UTC epoch weeks and entry span; gross/crossing/fees/signed funding/net, value per all opportunities including WAIT, mean/median trade net, cumulative closed-trade bps drawdown, top-five-winner and leave-one-week sensitivity. Also report fit/middle/outer SSE and V, real/shuffle decisions and selected partitions. No MSE skill gate: the test concerns economics, so an economic pass with worse MSE is allowed prospectively.

Use inherited v97 engineering support floor: real VALUE >=30 trades, >=8 active epoch weeks, >=90days entry span in EACH outer fold. These are not statistical power guarantees. Support failure is reported even with positive totals; do not increase trading to pass it.

An **EXPLORATORY_OBJECTIVE_LEAD** requires all:

1. Complete/integrity checks pass and support floor passes.
2. VALUE net positive in every fold at BOTH costs; pooled net strictly exceeds MSE, both shuffled policies, fit-constant, WAIT, always-LONG and always-SHORT at BOTH costs.
3. VALUE-minus-MSE positive in at least2/3 folds at BOTH costs. Arithmetic equality uses the1e-7bps/op reconciliation tolerance; this is not statistical confidence.
4. Pooled VALUE net remains positive after removing its five largest positive trades and after each individual epoch-week deletion, at BOTH costs. These are conservative research robustness screens, not necessary conditions for all profitable skewed strategies; never use the deletions as trading filters.
5. Fixed2,000 paired weekly resamples give a positive2.5th-percentile pooled per-opportunity difference against MSE and WAIT, at BOTH costs. Use v97 week construction/denominator semantics and seed49701; same draws for all arms/costs, include zero-trade weeks and partial weeks. Save draws. This is descriptive stability under one resampling model, not valid95% confirmatory coverage after repeated development or evidence of independence across weeks/folds.

Decision order: invalid/missing => INCOMPLETE_OR_INVALID; insufficient trade coverage => INSUFFICIENT_SUPPORT; all criteria => EXPLORATORY_OBJECTIVE_LEAD; otherwise NO_TRANSFERABLE_OBJECTIVE_LEAD. Report absolute and relative subcriteria even after earlier failure. A positive absolute result without relative superiority is NOT evidence the objective is the remedy. Similar losses or all-WAIT do not prove the market unlearnable. An in-sample VALUE win is expected by construction and never a pass.

Pass permits only a new confirmation feasibility decision, preserving the data registry. It does not unlock protected TEST/September, promote the rule to production, or identify the original PPO root cause. Failure closes this finite class/horizon/objective comparison without a deeper tree, more thresholds, changed horizon, fee removal, sign flip or recency retry.

## 6. Necessary implementation checks, without a framework project

Generated checks: grouped score versus brute-force enumeration; equal objectives can choose different partitions; all-cost-negative targets choose WAIT; exact positive tie chooses LONG; float32 threshold ties/quantile duplicates;64-row support; real/shuffle candidate equality; only matured fit labels; changing future rows cannot change selected rules; literal fees/funding and no double crossing; saved rules reproduce actions; resource/interruption cannot become scientific completion.

Use one lightweight research module and focused tests. No production changes, watchdog/budget-reconciliation system, inherited full-suite replay, old model inference or new administration-only versions. Save source/runtime/data provenance once for this runner and verify selected output arithmetic after execution. Primary saved verification is required; independent review is not silently presumed or claimed. These checks are not yet implemented by this design.

**Current next action: implement and test this protocol, then perform a no-fit preflight. Market execution remains unstarted and requires a successful readiness decision.**

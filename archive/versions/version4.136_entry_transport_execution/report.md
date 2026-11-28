# v136 registered entry-surrogate comparison — saved-result readout

Readout and independent final saved-result review COMPLETE/PASS for the stated integrity scope. Scientific classification remains partial improvement with unresolved drawdown failures; integrity PASS is not a learning-gate PASS.

## Decision

**PARTIAL_TRANSPORT_WITH_UNRESOLVED_GATE_FAILURE.** The paired improvement criterion and null controls pass. All six treatment signal seed/mode means are positive and meet capture/trade support requirements. Four of six fail the unchanged maximum-episode drawdown limit of1%. No full-gate pass, promotion or BTC profitability claim.

## Fixed results

Each net value is mean terminal net PnL over32scored episodes (40generated including8unacted auto-reset episodes), each starting with10,000simulated account units. Fees/funding are included. Drawdown is the maximum observed within any episode, not a mean.

| Seed | Mode | Control mean net | Treatment mean net | Treatment rule capture | Treatment max DD | Trades | Full stream gate |
|---|---|---:|---:|---:|---:|---:|---|
| 42 | deterministic | 98.207 | 132.435 | 100.00% | 0.0671% | 60 | PASS |
| 42 | sampled | -32.801 | 82.434 | 62.24% | 1.3059% | 82 | FAIL: DD |
| 43 | deterministic | 0.000 | 128.395 | 86.73% | 1.2455% | 82 | FAIL: DD |
| 43 | sampled | -28.256 | 85.254 | 57.59% | 1.2485% | 96 | FAIL: DD |
| 44 | deterministic | 130.406 | 136.621 | 98.10% | 0.4825% | 65 | PASS |
| 44 | sampled | -3.050 | 65.023 | 46.69% | 1.3066% | 90 | FAIL: DD |

Paired sampled capture deltas: seed42 +0.870128, seed43 +0.766740, seed44 +0.488819; each exceeds+0.10. Deterministic deltas +0.258452,+0.867285,+0.044628; each exceeds the-0.05 noninferiority bound. These are rule-normalized differences, not percentage PnL returns or statistical confidence intervals. Null deterministic means remain0; all six control/treatment sampled null means are negative. Three-seed family success requires every mode/seed to pass; treatment does not.

## Economics and entry evidence

Costs below are stream totals over32scored episodes; they must not be subtracted again from mean net above.

| Seed/mode | Control fees | Treatment fees | Control funding | Treatment funding | Eligible visible-cue probability control → treatment | Wrong-direction entries control → treatment |
|---|---:|---:|---:|---:|---|---|
| 42/deterministic | 163.332 | 101.290 | 6.240 | 0.469 | 0.4243 → 0.7581 | 0 → 0 |
| 42/sampled | 174.574 | 158.175 | 4.533 | 2.392 | 0.4239 → 0.7515 | 19 → 2 |
| 43/deterministic | 0.000 | 149.288 | 0.000 | 2.870 | 0.3703 → 0.6509 | 0 → 0 |
| 43/sampled | 138.033 | 187.904 | 0.943 | 3.813 | 0.3702 → 0.6508 | 19 → 2 |
| 44/deterministic | 116.462 | 111.039 | -0.719 | -2.163 | 0.4393 → 0.7076 | 0 → 0 |
| 44/sampled | 160.413 | 178.926 | -0.247 | -1.450 | 0.4386 → 0.7057 | 8 → 3 |

Each fit has4096pre-action eligible transitions out of262144=1.5625%,1280Adam steps over16updates. Each evaluation stream has128eligible states. Both arms share generated paths and market-normalizer evolution; their visited recurrent/account states differ, so probability/error comparisons describe their trajectories and are not matched-state causal mediation. Non-entry requested actions remain frequent but blocked; they are not executed entries. Entropy/value gradients still use all valid rows. No-entry cue errors remain, including sampled34vs28forseed43; better net learning is not error-free policy behavior.

## Interpretation and boundary

This single actor-surrogate change improves this current custom recipe on known-causal-cue synthetic paths at the fixed budget, including all sampled means changing from negative to positive. It supplies evidence that this architecture can learn the fixture more effectively with different actor support; increasing layer count is not required to obtain this observed improvement. It does not establish the original BTC losses are primarily caused by this mechanism, that the market has the same learnable signal, or that longer training is unnecessary.

The exact treatment recipe closes with unresolved risk failures, as preregistered. Do not lower the1%gate, add entropy/risk remedies, extend this study or launch market/2Mtraining automatically. Prior v132/v123/v126 negative gates stay unchanged. This adaptive development comparison reused known control paths and known baseline outcomes; it is not independent out-of-sample confirmation.

## Integrity and scope

Parent saved-result verification:6exact262144 endpoints,16updates/fit,24total initial/final model-normalizer pairs (12new/12inherited),60evaluationpasses,12exact array/ledger/summary reload repeats,48trace-bound action replay receipts,719completionfiles,95source/config/22runtime/198baseline/175readiness hashes. Pure saved-array verification recomputes net/equity/raw log reward/entries/DD, literal fill/trade fees/signed funding/turnover and accounting. Native recurrent mask bytes, common sampler prefixes, per-update market RMS and exogenous path equality pass.

No new inference, fitting or simulator replay was performed for this readout. Runtime frozen-weights/RMS checks and generated replays are supported by pinned code and saved receipts; no independent before/after frozen snapshots or model deserialization are claimed. Initial tensor equality is supported by initial identity receipts/digests and their readiness review. Independent review is complete in independent_final_review.md/json. Training entry support is aggregate runtime telemetry: raw per-transition training eligibility/masks were not saved, so independent full training alignment reconstruction is not claimed. Evaluation eligibility/clock/action alignment was independently checked from saved arrays.

## Runtime

Controller launched2026-10-17 22:10:26Asia/Colombo; computation completion2026-10-17 23:31:04, about80m38s. Saved fit request-to-training-save durations609.883–861.354seconds; all below1800cap. Completion budget snapshot7742.1235active seconds includes carried2914.816debt; final analysis/review/closure continues to accrue from fit_session. No5h cooling was due during computation. Parent observed physical storage778,945,350bytes including execution ledger and reused baseline inputs, below2GiB. Final post-review accounting stop charges8526.576/21600seconds, including180seconds conservative closure reserve; see final_accounting_stop.json.

## Sources

- ../version4.134_entry_transport_design/protocol.md — fixed treatment, budgets and decision order.
- ../version4.135_entry_transport_readiness/run/result.json — all arm/seed/mode results, costs/telemetry and fixed classification.
- ../version4.135_entry_transport_readiness/run/completion.json — immutable computation inventory.
- saved_result_verification.json — parent verification and exact failed stream gates.
- independent_final_review.json/md — completed independent final receipt with explicit verification limits.
- baseline_mapping.json — exact v135 root/stop predecessor preservation.

# v176 isolated false-gap surcharge correction

Status: **COMPLETE; independent final implementation/result review passed with no remaining actionable findings.** [Final review](final_review/revision1/review.json) binds the implementation and all 18 freshly passing tests. Reviewed pre-publication report/decision bytes are preserved in [publication mapping](publication/baseline_mapping.json).

## What changed

The isolated [GapCorrectedEnv](gap_env.py) preserves the parent's inclusive opening-stop trigger, raw-open execution, exit label, stop priority and accounting. Only the extra reason-specific 1.5 slippage factor now requires a strictly adverse change from prior raw close to current raw open. Equality and favorable opening changes retain the protective exit but omit that extra factor. Ordinary stop slippage and the separate absolute-gap-greater-than-prior-ATR multiplier remain intact. Production trading_env.py and config.py are not edited or wired to this candidate.

This implements the [approved contract](protocol.md), not a new market comparison. The parent source and config hashes are checked when importing the candidate. The copied close method has exactly one condition difference under the AST regression; the helper validates its gap context before settlement. All other environment methods are inherited.

## Evidence

- The original parent failed the generated equality regression: per-unit exit slippage was approximately 0.15 rather than 0.10 for raw open = prior close = stop = 100, ATR = 1 and base slippage = 0.0005. [Expected failing baseline](red.log).
- All 18 local tests passed after the review corrections. Long/short expected fills in that fixture are 99.865 and 100.135; the tests separately compute fees, gross/net PnL and the fee-adjusted cash delta. These are synthetic units, not BTC execution-cost estimates. [Current local test receipt](coverage_green.log), [original tests](test_gap.py), [review regressions](test_review_gap.py).
- Native one/two-float32-ULP adverse gaps retain the original surcharge, including open exactly equal to SL. Higher-precision inputs collapsing to equal native float32 values follow represented equality; unrecorded precision cannot be reconstructed.
- Normal stops, true gaps, TP, gap TP, liquidation and data-end paths match parent ledgers/rewards in the generated checks. Signed funding and log-equity reward telescope correctly. The age48 trailing update, age49 exit and 48-bar post-exit cooldown remain under the original timing contract.
- The source review found an important design boundary: initial stops depend on adjusted entry fill. A proposed prior-close/stop-ordering guard would reject reachable high-friction states, so it was removed before implementation. Favorable-open protective exits are explicitly tested and included in the corrected contract. [Supporting review](contract_review.md).
- First green run exposed only a copied docstring indentation mismatch in the AST comparison; the source copy was corrected and all evidence preserved in design_history and green1.log. No failed-test work was removed from the generated usage budget.

- First independent review reproduced a missing disabled-gap guard on direct gap-stop calls. The original candidate and review are preserved; a failing regression preceded the minimal helper guard. The additional invalid-input matrix checks all accounting fields for both directions, including a higher-precision mismatched fill that rounds to the same float32 price. Post-fix independent review passed and resolved both findings. Additional coverage checks missing/index contexts, both-barrier proximity and equal-distance SL priority, a nonflat age47 fixture that catches premature trailing, literal same-close entry fills/quantities, and future close/ATR perturbation invariance.
- Independent supplemental generated evidence checked eight literal accounting combinations (long/short, parent/corrected, friction 1/2), six strictly-below/equal/above-ATR cases with future ATR deliberately different, and two prior-close-equals-stop one-ULP adverse gaps. These checks address unchanged valid-path behavior. [Saved boundary evidence](final_review/boundary_evidence.json).

## Meaning and limits

This closes one local execution-correctness defect for the isolated research class within the reviewed generated-test scope. It does not establish a profitable model, identify the primary cause of PPO losses, or change old experiment outcomes. No model loading, policy inference, market replay, training or protected outcomes were used. No original policy, normalizer, production source, registry or previous report was changed.

The [v175 saved audit](../version4.175_saved_trade_audit/report.md) could not identify exact affected gap events because prior close, raw open and active SL were not saved. Its all-gap direct component envelope covers only 0.31–4.78% of the recorded per-stream losses and is not a learning/trajectory counterfactual. That limitation remains. v174 NO_CONSISTENT_FRONTEND_IMPROVEMENT and previous negative gates are unchanged.

The older two-ULP in-memory prototype in tests/audit_profit_restoration.py is historical. The present strict comparison intentionally avoids removing a real representable adverse gap. That old model/validation probe was not rerun.

## Current decision

Independent review and integrity closure are complete for this artifact. Do not start another market run merely to measure this small correction, tune TP/SL/cooldown from descriptive losses, or adopt the candidate into production. See [next decision](next_decision.md). Any later market comparison must explicitly bind the corrected execution contract and matched controls; old retained economic contracts cannot be silently mixed with this one.

## Closure

The independent reviewer reran all 18 tests (exit0) and checked 23 current input files, 15 preserved first-review inputs, six parent pins, 36 mapped predecessor files and 12 original review artifacts. Total generated usage is 1,792 transitions / 424 settlement attempts, including all failed/local/reviewer attempts, within 4,096 / 512 caps. The primary agent verified the final receipt, test-log and evidence hashes before publication. No broader legacy test suite was run because those probes can access model/market payloads outside this authorization. Scope is local correctness; no production integration or profitable-market conclusion. [Completion receipt](completion.json).

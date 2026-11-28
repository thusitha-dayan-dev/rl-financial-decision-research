# Can a confirmed bug correction restore profitability?

**The tested correction did not restore profitability.** The exact saved final v4.7 model was evaluated over all 43,186 validation transitions after removing only the false gap-stop surcharge. Return improved from **-23.4003% to -23.2530%**, a **$14.73** improvement on the original $10,000 account. Both paths made 523 trades. The result remains a substantial loss.

This answers a narrower, measurable question than whether a bug fix guarantees future profit: does this particular correction turn this particular frozen policy's development-validation loss positive? Here the answer is no. It does not establish the effect of retraining under corrected execution, or imply that other training corrections cannot help.

**What was changed in the experiment**

The production model/data/normalizer contracts were verified before evaluation. A diagnostic-only, in-memory wrapper removes the reason-specific 1.5x `gap_sl` surcharge only when the next open equals the previous close within two float32 representational units. Ordinary stop costs remain; genuine price gaps retain the original fill and surcharge. Synthetic checks confirmed both behaviors. No production source, dataset or saved policy was edited, and no optimizer step was taken. Model weights and saved-pair hashes were verified unchanged after evaluation.

The actor was re-executed at every step with the resulting account observations. This incorporates subsequent changes in decisions and quantities. Therefore its $14.73 improvement differs from the earlier $17.78 attribution holding the observed trade sequence and quantities fixed. The intervention did not reduce legitimate fees, spread or slippage just to make the result look positive.

Evidence: [paired replay results](D:/Project/Final-ml/versions/project_audit_20260929/profit_restoration/evidence.json), [corrected summary](D:/Project/Final-ml/versions/project_audit_20260929/profit_restoration/false_gap_corrected_summary.json), [reproduction script](D:/Project/Final-ml/tests/audit_profit_restoration.py). Run `python tests/audit_profit_restoration.py` from the project root. The baseline is the retained exact-final CPU validation result, with its file hash recorded; it was not retrained or selected from a new search.

**Could the other known execution ambiguities bridge the loss?**

For an intentionally optimistic accounting check, keep all observed entries, quantities and other trades fixed, remove the false-gap surcharge, and assume both candles touching SL and TP exited at the favorable target. Target fills use the environment's maker fee and zero target spread/slippage.

| Adjustment to the observed trades | Net improvement |
|---|---:|
| False-gap surcharge removed | $17.78 |
| Both ambiguous exits assigned favorable TP | $72.65 |
| Combined | **$90.43** |

Even this favorable calculation leaves **-$2,249.60**, or **-22.4960%**. It removes only 3.86% of the original loss. The unknown intrabar ordering is not itself a confirmed adverse bug; using the favorable order is an optimistic sensitivity check, not a tradable strategy, a policy replay, or a global upper bound on any redesigned strategy.

Evidence: `saved_final_path.optimistic_fixed_observed_trade_bound` in [execution evidence](D:/Project/Final-ml/versions/project_audit_20260929/execution_evidence.json).

**What remains unproven**

The audit has found concrete training/evaluation mismatches in account-state normalization and episode/continuation semantics, as well as inefficient action learning. Their financial effects cannot be calculated from code inspection alone: changing the learning problem changes future weights, actions and trajectories. They require controlled fresh training and evaluation, rather than swapping normalization semantics under an already-trained network.

The current frozen observed trades generate only $245.64 before $2,585.66 of costs. Holding those executions fixed, break-even would require approximately 90.5% lower aggregate costs. No identified accounting bug justifies that reduction. The final zero-cost policy replay also lost 5.60%, although it follows a different trajectory and must not be used as an exact cost attribution.

No audited fix has yet been demonstrated to turn this model profitable after configured costs. That conclusion is evidence-limited, not a claim that every possible profitable repair has been ruled out. A successful later controlled run would demonstrate performance on its specified historical data; future market profit still cannot be guaranteed from that result. [SEC investor guidance on performance claims](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-47).

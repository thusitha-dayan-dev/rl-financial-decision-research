# Independent review record

Reviewer: calibration_controls_review. No pinned implementation or result edits
were made by the reviewer. This records completed checks, not blanket correctness.

## Before outcomes

The reviewer checked the planning derivation, then concrete source, protocol and
seven focused tests. No blockers. It confirmed causal selection from only saved
predictions, indices and the new policy's prior side; gap/fold reset; stress-based
actions reused at both evaluation costs; exact accounting through v4.70; explicit
ties-to-flat; and all fold/cost and pooled requirements. Two additional focused
tests for exact threshold/ties and all screen cells were added before the run.

## After outcomes

A service usage-limit interruption occurred during the review conversation.
The review was explicitly retried/resumed, not omitted. The reviewer reported
that its independent verification command had completed before interruption,
and freshly rechecked hashes and focused tests on resumption.

Completed independent scope:

- All 12 policy sequences reconstructed from v4.65 frozen predictions without
  calling the implementation's decide() function.
- All 24 fold/arm/cost cases, BOTH state and baseline: explicit signed netted
  orders, funding, interval attribution, transitions/episodes and drawdowns.
- All eight pooled metric rows and four failed screens.
- Three registered output hashes and 44 source/input pins.
- Nine focused tests independently rerun: pass, 1.396 seconds.
- Full-suite log inspected: 361 pass in 103.568 seconds; this was the primary
  agent's suite execution, not a separately rerun reviewer full suite.

The calibrated 4h fold2 short was traced independently: entry index109253,
forecast +0.3502903 bps; 232 subsequent forecasts between -19.0973849 and
-0.1768335 bps; every adjusted same-side score exceeded flat and opposite,
minimum winning margin 0.9026151 bps. Last decision index112965, then fold
settlement. 233 intervals / 3728 bars / 38.8333 days. Gross -4049.5583,
crossing18.62638, fees18.62739, funding -64.40227 (receipt), net -4022.40982.
No leakage or accounting discrepancy found. This is the frozen rule's behavior.

No raw/protected data, model loading, fits or new experimental arms were used in
the review. Ancestral feature/payoff construction depends on prior audits; this
does not establish live executability, original PPO-wide correctness or profit.

## Final prose review

Completed after README/report generation. No discrepancies in README.md,
episode_attribution.json or this review record. The reviewer additionally
reconciled calibrated4h pooled gross change -4168.456168 plus cost saving
188.933322 plus funding benefit16.977948 to net change -3962.544898.
Interpretation is bounded to this fixed heuristic and reused TRAIN; it does not
claim a PPO-wide defect and preserves the failed gates. No remaining findings.

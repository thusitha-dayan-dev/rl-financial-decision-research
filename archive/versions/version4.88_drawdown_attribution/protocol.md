# Saved-ledger drawdown attribution

Approved follow-up to v4.87, 2026-10-12. No fit, parameter change, candidate
selection, gate relaxation, market data or protected evaluation. Analyze all12
final original-path ledgers (signal/null x3seeds x2modes), all32episodes each.
Recompute episode-aware running peaks including10000starting equity, every
episode maximum, first worst trough and latest preceding tied peak. Decompose
the peak-to-trough equity change into gross-fees-funding+unrealized increments.
Keep signed funding. Export per-step changes and all four opportunity-block
outcomes per worst episode. Include entry/exit/position counters and actions.

For all three signal sampled streams replay the EXACT saved actions in the
unchanged synthetic fixture, validating every saved ledger field and path hash.
Capture original-path hidden class BEFORE each action, not from matched-path
diagnostics. Capture raw completed trade records before autoreset where possible.
No policy inference is needed; no new evaluation paths or actions are generated.
Use these labels only for retrospective attribution, never model inputs.

Tests cover initial peaks, ties, resets, signed funding, mark-to-market losses,
recovery and episode boundaries. Independent review must reconstruct original
worst drawdowns and signed cost contributions from the saved ledgers. Clearly
separate accounting attribution from causal policy claims: class/error counts
do not prove an entropy hyperparameter is the unique cause. Original1%gate stays.

600active-second cap for registered analysis and independent numeric checks.
No overwrite/automatic retry of saved results; pin code/protocol and parent
evidence, retain old root guidance before changes. Publish results, integrity
receipt and next-study boundary. No duplicate long-running training is needed.

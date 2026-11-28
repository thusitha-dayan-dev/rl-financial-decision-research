# Independent review and completion record

Reviewer: /root/tree_robustness_review, read-only code and saved-results review.
No blocking findings. Funding excludes entry and includes exit. Regime labels
are causal and volatility thresholds use only the pre-fold prefix. No fit path
is called; the environment uses TRAIN. Parent screens stay failed.

Reviewer independently reconciled all 24 group/cost summaries, 216 records,
component identities, chronological closed-trade drawdowns and streaks,
winner removal totals/counts, month/fold decompositions and leaveouts, regime
partitions and output hashes.

Minor finding: generated report omitted winner-removal counts and positive-PnL
shares, although JSON stored them correctly. Resolved by a separate supplement
covering all 24 pooled group/cost cases; frozen source/run artifacts unchanged.

Focused tests: 5 passed. Full suite: 283 passed. The initial regime test caught
NumPy fixed-width truncation of the unavailable label; object string arrays
fixed this before the registered audit. No trading algorithm change was made.

Completed: frozen protocol, implementation, tests, saved-action audit, exact
replay, independent review and narrative findings. No new fits, protected data,
collection, live orders or strategy promotion. No long process was started.

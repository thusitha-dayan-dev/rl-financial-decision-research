# v4.97 — Reviewed tree interaction-capacity protocol

2026-10-13. **Protocol and independent design review complete; GO for implementation only. Fitting is not ready.** The user selected one seven-leaf versus two-leaf comparison after the closed neural-transfer study. [Protocol](protocol.md) fixes exactly 12 new scalar history-tree fits and reuses 12 frozen baseline estimators; only max_leaf_nodes changes. This is a new capacity hypothesis, not a demonstrated repair of the negative PPO results.

The comparison tests whether reducing learned within-tree interactions improves chronological forecast transfer and the economics of one fixed positive-net entry rule. Both forecast and economic gates must pass. The economic gate includes costs, per-fold activity/span, positive net, fixed comparator margins, winner/week removal and descriptive paired bootstrap robustness. All-HOLD cannot pass its support gate. No leaf, horizon, threshold, seed or iteration search follows failure.

A future run has a 3,600-active-second combined ceiling covering preparation, 12 fits, scoring, replay and independent numerical verification; each scalar fit is capped at 600 seconds. These are resource limits, not an estimated completion time. User-reported taker fees are 5 bps per leg; crossing scenarios of 1 and 5 bps use the same stress-prediction actions. Only consumed TRAIN is permitted.

[Independent review](independent_review.md) completed after six clarifications covering undefined/no-trade statistics, exact null veto, bootstrap zero-trade draws and dependence limits, separate trade accounting and the constant-predictor test. No blocking design findings remain. Source/metadata checks verified 14 direct pins, 130 inherited source pins, 13 mapped parent entries and 59 baseline reference-map entries. No model/market-array bytes were loaded or replayed for this design stage.

## Next decision

Implement the exact isolated runner and synthetic tests, then obtain independent runner/test review and a successful hashed no-fit preflight before fitting. Actual saved model/array verification, current-runtime matching and literal two-cost numerical checks remain pending for that stage. No training command is ready for the user now. The old neural NO_GO and PPO sampled-risk failure remain unchanged; no protected-data release, collector restart, orders or deployment.

See [completed-work ledger](completed_work.md), [review receipt](independent_review.json), [parent integrity](parent_integrity.json) and [source/provenance pins](source_pins.json). Exact prior root documents are preserved in baseline; the successor root status is the current queue.

# Version 4.7 — Deep audit fixes

This version includes the v4.6 transition and reward fixes, then addresses the
confirmed deeper audit findings.

- Stops and gap stops calculate spread and slippage from the trigger/open price
  and information available before that candle closes. Later close and ATR
  changes cannot rewrite an earlier fill.
- The timeframe merge no longer forward-fills a missed higher-timeframe join.
  It drops rows with unavailable features and writes the new data under
  `data/processed/version4.7/`. Existing train, validation and test timestamp
  bounds are reused, so row loss does not move the split cutoffs.
- Irregular 15-minute intervals divide training into separate sessions. An
  episode settles open exposure at the final known close before a data gap;
  full evaluation reports an error if its dataset contains multiple sessions,
  instead of silently evaluating only its first section.
- Dataset execution columns and feature values are validated rather than
  silently filled with zero or a future-derived fallback.
- Each model and VecNormalize snapshot carries a run contract covering ordered
  features, trading rules, training settings, implementation hashes and the
  registered split files. Pair hashes and snapshot timesteps are checked when
  evaluating or resuming. Missing or mismatched normalizers now fail clearly.
- Best-model selection restores its saved score and refuses a different run or
  selection rule. Recovery chooses the greatest integrity-verified checkpoint
  timestep, not the newest filesystem timestamp, and skips corrupt newer pairs.
- Training uses the configured partial-fill probability and VecNormalize gamma.
  TQC now fails before worker creation because the environment exposes discrete
  actions and TQC requires continuous actions.

The original v4.5/v4.6 files and datasets remain available. Versioned outputs
are ignored by Git with the existing model and processed-data patterns.

Follow-up review corrected operational config changes being treated as code
incompatibilities, added interrupted/final recovery, prevented fresh-run
overwrites, and made evaluation intervals independent of worker-count divisibility.
The actual trainer was then exercised through fresh training, resumed optimizer
updates and both evaluation entry points; see validation.md.

Settling before historical gaps defines the boundary of an offline training
session. It does not imply that a live strategy can anticipate a data outage.

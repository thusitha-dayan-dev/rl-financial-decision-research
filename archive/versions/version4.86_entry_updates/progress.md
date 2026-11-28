# Execution ledger

- User approved the bounded decision-specific update diagnostic proposed in
  v4.85. Fixed protocol registered before any saved-checkpoint evaluation.
- Initial three tests failed on missing module, then passed after implementation.
  Added fresh seed7 integration: GAE, recurrent ID mapping, installed-gradient
  parity, clone-only Adam changes, critic isolation and exact parent preservation.
  Added stale-log-probability KL veto test to require no discarded step either.
- Review improvements before launch: persist measured logp/values/entropy for
  independent loss reconstruction, RMS checks around every measurement, and
  explicit source pin for gradient/Adam helper. Pinned older sources unchanged.
- Final focused tests4passed3.445seconds. Initial broad suite477passed61.196seconds;
  final broad suite rerun after review changes. Independent pre-run review pending.
- Previous root guidance preserved exactly in baseline against v4.85 report hashes.
  No registered checkpoint probe launched yet; no new model training batch.
- Final broad suite passed477tests in61.130seconds after review fixes. Reviewer
  was interrupted by a usage limit before its completion receipt. User asked to
  continue; same reviewer resumed to close that work rather than skip it.
- Prepared independent numeric helper and report helpers parse successfully.
  No numeric audit or saved-checkpoint probe has run yet.
- Resumed independent reviewer completed its receipt with no blockers. Registered
  run launched as session84677 after receipt inspection, source pins frozen.
  No repeat broad suite needed because no implementation changed after final477pass.
- Registered probe completed2026-10-08:12cells/48batches/144discarded steps,
  original optimizer steps0,62probe artifacts verified,24.345active seconds.
- Independent saved-numeric audit completed after three preserved failed attempts:
  fixed norm tolerance, near-exact Gram subtraction, and NumPy JSON serialization.
  Dimension-derived float32 bounds replace only reduction-consistency checks;
  they establish compatibility, not independent gradient reproduction. Original
  probe implementation and evidence remain unchanged. See review.md for limits.
- Combined recorded run/audits/numeric diagnostics39.440seconds under1800seconds.
  Independent receipt checks300source/parent/probe files; no review skipped.
- On2026-10-12 resumed final reporting, freshly verified62probe artifacts, added
  review closure/precision disclosures and updated root guidance. No new fit.
  Next proposed comparison removes only non-entry actor-surrogate contributions,
  preserving all-row advantage normalization/denominator and all other settings.

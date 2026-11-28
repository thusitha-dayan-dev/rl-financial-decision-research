# v4.25 stride4 diagnostic — confounded, preserved

The run completed and is mathematically reproducible, but it is not accepted
as a clean training-density comparison. Sampling every four 15-minute bars
selects a single hourly phase. Original scoring starts at a different phase.
The transformed 1-h_close feature is nearly constant on the selected training
phase (std ~2.509e-8), yet ranges about -0.051..0.047 on scoring observations.
Ridge StandardScaler then multiplies minute residuals to enormous standardized
values; one feature contributes up to ~80,063 bps to predictions in h4/fold1.

See sampling_issue.json for saved-model evidence. This is a defect introduced
by this diagnostic's naive sampling choice, not a proven cause of original
PPO losses. Stride47 in v4.24 already cycles hourly phases. Preserve these
artifacts; use corrected stride5 v4.26 for the denser-sampling conclusion.

Correction selected for phase coverage before new fit results: stride5 is
coprime to 4/16/96 bar hour/4h/day periods. It retains about9.4x stride47 rows,
with balanced phase counts. No clipping or target-based feature deletion.

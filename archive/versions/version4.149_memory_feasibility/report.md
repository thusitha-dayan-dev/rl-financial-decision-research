# v149 memory feasibility: resource proxy complete

## Decision

The unchanged eight-environment generated setup can exceed the former2GiB private-memory cap without any policy inference or optimizer call. This explains why that cap is not a suitable feasibility assumption. It does not identify the exact v148 peak/metric, prove an OS OOM, or diagnose negative trading performance. Recommend one guarded same-study recovery amendment, not a new learning experiment; no retry is launched or authorized by this report.

## Measured evidence

[analysis.json](analysis.json), [worker phase trace](worker_trace.jsonl), [external trace](controller_trace.jsonl), [completion](completion.json).

| Phase | RSS GiB | Private GiB |
|---|---:|---:|
| Torch import |0.544|0.912|
| Scientific modules imported |0.561|0.929|
| Generated73133-row frame/transform |0.673|1.042|
| Eight native environments constructed |1.517|1.887|
| Wrapped/normalized eight environments |1.470|1.840|
| Fresh untrained model/native rollout buffer |1.523|1.975|
| Snapshot and reset-prefix arrays |1.627|2.043|
| Result/padding-copy proxy |1.670|2.086|

Nineteen phases and67external100ms samples. Maximum observed RSS1,792,983,040bytes; private2,239,414,272bytes. Minimum sampled host available8,017,825,792bytes (~7.47GiB). A lifetime private peak above2GiB is also recorded during fresh model allocation.4GiB proxy cap/3GiB host floor were not reached. Aggregate phase changes include allocator/runtime effects; they are not isolated allocation attribution.

Completed128generated HOLD steps using eight native environments; no market payload, old-policy load/inference, forward/backward or Adam. Fresh model initialization was used only for allocation. Saved policy/normalizer pairs stayed untouched. Primary verification checked1925source/input/runtime hashes. Predecessor closure preserved through baseline mapping.

## Correction and limits

First fixture attempt copied physical Parquet schema including timestamp index into generated features. Native60-feature schema validation correctly rejected it before any environment step. Preserved full first-attempt evidence. Corrected fixture excludes the metadata-declared index; regression test failed before correction and passed afterward. Four successor telemetry tests pass, including persisting actual breached metric before stopping. The failed and corrected attempts share the same budget origin; no charges discarded.

This is a generated constant-float64 proxy. It does not bound real-data dtype/content allocation, loading a trained Adam state, full16384-step rollout, padded recurrent forward/backward graphs, framework workspaces or every probe allocation. Full PPO peak remains unknown;4GiB is a proposed enforced ceiling with headroom, not a proven upper bound or completion guarantee. Do not adopt memory-sharing changes, reduce environment count, change scientific comparisons or remove guards on this evidence.

## Accounting and next decision

v148 closed charge6398.4195704seconds carried unchanged. Current preparation adds its full elapsed charge under its30minute cap and combined14400second ceiling. Cumulative generated steps256, mechanicalAdam16, scientific reserved transitions392, scientificAdam0. Both attempts preserved. Proposed scientific recovery requires an explicit392-transition allowance amendment (98696cumulative for six fresh16384rollouts), not a hidden quota reset. Original1h execution allowance must retain12.1662606seconds used by failed attempt; original4h total/1GiB artifact ceiling retained.

[recovery_plan.md](recovery_plan.md) is the sole proposed next task. Independent review status and exact scope are recorded in independent_review.json. Scientific v147 question unanswered; v142 NO_CONSISTENT_MARKET_TRANSPORT and all prior economic gates unchanged.

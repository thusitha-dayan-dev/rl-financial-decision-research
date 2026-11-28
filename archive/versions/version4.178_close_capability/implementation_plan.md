# v178 approved implementation plan
Binding spec: ../version4.177_next_research_decision/protocol.md
1. Preserve predecessor/root bytes; pin native source and schema. Establish durable cumulative generated quota.
2. Test missing CLOSE against native behavior (RED). Implement one local 81-field paired adapter with exact v176 settlement methods and native transition ordering.
3. Verify OFF and no-treatment parity, literal accounting, timing/funding/cooldown/boundaries, schemas/normalizers/RNG and quota conservation with generated rows only.
4. Freeze inputs; independent implementation and saved-result review, including one counted rerun. Resolve material findings within original quota.
5. Record outcome/scope/remaining uncertainty and publish coherent root status with final manifest.
Ruling: use the explicitly authorized version-local isolated folder, not a separate worktree or production branch. Preserve research records rather than delete skill scratch/history. Scope prohibits broad project test discovery that could open models/market data. Only the bounded generated suite may execute.
Pre-flight interfaces: 77-field correction methods are reused on the native 81-field class; observations must not be inherited from the 77-field correction class. Entry metadata remains distinct from close telemetry. No historical transforms are loaded; generated already-hardclip fixtures and disposable normalizers exercise the mechanical contract only.

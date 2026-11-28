# Daily representation audit implementation plan

> For agentic workers: execute inline using executing-plans; preserve version-local research artifacts.

Goal: answer current-data/current-normalizer clipping and reconstruction questions without fitting.
Architecture: version-local audit.py constrained reader/pure transforms/orchestration; test_audit.py synthetic gates; source_access_contract.json exact archive allowlist. Production code/data untouched.
Spec: protocol.md. Tech: Python/pandas/numpy/SB3 normalizer pickle, local files only.

## Tasks
- [ ] Preserve109 manifest/root bytes; read original conclusions and scoped registry; record source mismatch honestly.
- [ ] Write synthetic tests for access deny/hash, poison future fields, grid/incomplete day, causal reconstruction/plateau and normalization nonmutation; observe failure.
- [ ] Implement archive_close(path,record,start,end), daily_trends(close), align(daily,index), stats(values), and run(); pass tests.
- [ ] Request independent protocol/access/implementation readiness; pin code/protocol/contract/inputs. Do not market-read before approval.
- [ ] Run one <=60min zero-fit audit, save JSON and summary; reject unmatched reconstruction without changing tolerances.
- [ ] Independent result review; source/data integrity and root/version continuity with single next decision.

Review focus: container bytes versus parsed future numeric fields; missing initialization history; end-of-day availability; frozen not online normalizer; exact source mismatch limits. Shared checkout is retained because pinned untracked research/runtime dependencies are not safely reproduced by a clean worktree; version-local isolation and parent-byte preservation apply. Existing broad execution authorization overrides optional skill permission prompts. No commits/deletions of unrelated work.

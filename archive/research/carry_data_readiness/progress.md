# Paired carry data readiness — COMPLETE

User approved this task with `karanna eka` and requested continuation. [Final report and next decision](report.md) | [Final data result](final_data/result.json) | [Primary verification](verification.json).

Outcome: **PROCEED to a fixed exploratory carry-screen design with explicit limitations.** 132,778 usable Spot/perpetual pairs out of 132,938 TRAIN slots. All three price series usable on 132,777 slots. Funding 4,155 events reconciled exactly for times/rates; 35 current API exact marks and 4,120 historical TRAIN proxy/unverified marks. No empirical strategy return computed.

Completed: 188 monthly plus 9 daily official archive checksum checks; all 47 legacy Spot files reused; all Futures OHLC matched original TRAIN exactly; bounded 5-page funding download; timestamp alignment; row-level defect inventory; daily mark-gap recovery; generated parser checks; saved-array/hash/registry verification. Total response bytes 4,593,636 (about 4.38 MiB), excluding reused files and transport overhead. No training, strategy replay, live orders, collector or production changes.

Initial strict scan rejected eight entire Spot months because of one malformed close timestamp each. Its result is preserved and superseded by row_audit/, which excludes only the eight malformed rows and retains the 152 genuinely missing Spot slots. Daily mark archives recovered 768 of 769 missing monthly mark rows. One unresolved mark bar at decision boundary 2023-11-10 04:00 UTC remains. No imputation or compressed time grid.

Limits: development only; no exact event-by-event recertification of old 1m proxy inputs; no verified fills/margin survival; Spot fee and actual capital/account mode remain unknown. All funding events have an associated 15m mark bar after daily recovery, but its range is ex-post information and never an entry feature. A future screen must preserve gaps, quantify excluded support and distinguish proxy sensitivity from exact returns.

Review: primary verification PASSED; independent review not performed or claimed. Six generated parser checks passed. All 197 saved archive identities, five API pages, completion hashes, final masks, TRAIN parity and unchanged protected registry verified. No active data worker remains after completed process exits. Earlier CLOSE and decision-value negative gates unchanged.

Next task: fixed carry cash-flow screen including its prospective specification, research-only implementation and bounded execution; High priority / High thinking; zero training. Requires user approval because strategy replay was excluded from this data task. No repeated readiness scan, additional collection or new PPO run is queued.

Continuity: predecessor root/registry bytes in baseline_mapping.json; original scope and registry before the same-task nine-day mark supplement preserved in scope_amendment.json. Previous progress text preserved in baseline/progress_precompletion.md. Root README/status point to this completed stage. Existing source/models/datasets and old scientific results remain unchanged.

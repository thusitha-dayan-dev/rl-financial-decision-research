# User-directed Git diff process stop

User rejected changing Git settings and explicitly requested stopping the processes instead. The three temporary repository-local cache/mapping settings were removed; .git/config SHA matches the exact prior config bytes. No lasting config change remains.

Exact project-comparison read-only diff PIDs27684,11192,2924 stopped after identity recheck. Immediate verification found zero remaining matching processes. Free physical RAM12,997,480KiB (~12.40GiB) at that check. Receipt: user_requested_stop.json. No unrelated process or file/index/model was changed. Codex may launch new diff processes later; this is a one-time stop, not permanent prevention. No background kill loop installed.

The abandoned source-output comparison did not complete: baseline overrides32t then35184372088832 were rejected by this installed Git parser. Do not claim an output-equivalence verification passed. The cache-settings approach was reverted at the user's request.

Training remains stopped; no third attempt launched. Existing two attempted runs and scientific settings preserved.

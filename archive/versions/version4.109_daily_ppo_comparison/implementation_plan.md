# Daily PPO comparison implementation plan

> **For agentic workers:** Use superpowers:executing-plans inline; independent reviewers under requesting-code-review.

**Goal:** Execute one bounded paired daily-input comparison for the existing PPO.
**Architecture:** Version-local wrapper/runner reuse current environment, extractor and marketnormalizer; no production edits. Scope/readiness and hashes gate realdata. Existing dirty research checkout retained; moving untracked artifacts into a new worktree is not required by the user.
**Tech stack:** Python, NumPy/pandas, SB3 RecurrentPPO/PyTorch CUDA.
**Spec:** protocol.md.

## Global constraints

Exactly15dailychannels masked after normalization;77inputwidth unchanged. Six262144stepfits;36activehourcap;5h/20mincooling;4GiBartifacts. OnlyTRAIN read through research_access; fixedchronologicalblocks; no production edits or protected reads.

## Review focus

Terminal observations must also mask; savednormalizer must pair with arm metadata; constructor/reset must not read fullscorepayload into train; schedule RNG must not depend on entry draws; time/account slices must not shift.

## Tasks

- [ ] Independent review of protocol and exactdecision/budget; resolve findings.
- [ ] Write failing synthetic tests for core.py mask wrapper, environment schedule and bound contracts; implement and pass.
- [ ] Write runner.py guarded preflight, explicit recipe, checkpoints, cooling, evaluation/pair reload and finalscreen; synthetic lifecycle tests before market access.
- [ ] Pin source/runtime and independent implementationreadiness; inspect processes; start once only when gates pass.
- [ ] Preserve final pairs/results, independently verify and update continuity. If interrupted record exact completed/pending stages without implying a fit happened.

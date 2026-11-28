# Decision-specific PPO update diagnostic — complete

Twelve frozen final checkpoints, one fresh 512-transition rollout each,
48 recurrent minibatches and 144 independent discarded variant records.
Each minibatch has its own local before/after context. Changed weights
were discarded. No new fitted model or market evaluation was produced.

Observation/return RMS are frozen but original reward normalization
is retained. Loaded checkpoint Adam state is reused on copies. This is
a new controlled rollout, not a reconstruction of historical training.

## Decision advantages

Each cell has only eight eligible entry decisions. Correct here means
the selected action equals the hidden cue class (NONE means HOLD). Null
visible cues are unrelated to hidden class. Empty groups remain missing.

| Recipe | Arm | Seed | Correct decisions | Incorrect decisions | Correct raw advantage | Incorrect raw advantage | Correct normalized advantage | Incorrect normalized advantage |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| baseline | signal | 42 | 3 | 5 | 0.31919 | -0.60665 | 0.468144 | -2.97487 |
| baseline | null | 42 | 3 | 5 | 0.389308 | -0.416579 | 0.845728 | -2.0519 |
| baseline | signal | 43 | 3 | 5 | 0.5726 | -0.649541 | 1.93634 | -3.45118 |
| baseline | null | 43 | 4 | 4 | 0.538217 | -0.455774 | 1.65893 | -2.62454 |
| baseline | signal | 44 | 3 | 5 | 0.33345 | -0.718689 | 0.762973 | -4.24865 |
| baseline | null | 44 | 3 | 5 | 0.379121 | -0.758808 | 0.892731 | -3.82026 |
| zero_entropy | signal | 42 | 3 | 5 | 0.317715 | -0.590829 | 0.58043 | -2.90556 |
| zero_entropy | null | 42 | 3 | 5 | 0.40464 | -0.414301 | 1.12687 | -1.97561 |
| zero_entropy | signal | 43 | 4 | 4 | 0.407505 | -0.632622 | 1.19208 | -3.62339 |
| zero_entropy | null | 43 | 3 | 5 | 0.307831 | -0.290965 | 1.15778 | -1.27161 |
| zero_entropy | signal | 44 | 3 | 5 | 0.333492 | -0.718761 | 0.763071 | -4.24894 |
| zero_entropy | null | 44 | 3 | 5 | 0.367131 | -0.751428 | 0.849573 | -3.82994 |

## Gradient contributions and clipping

Arithmetic means across four minibatches. Entry/non-entry policy losses
use the same 128-valid-row denominator. Norms are not additive; component
Gram matrices are retained for direction/cancellation checks.

| Recipe | Arm | Seed | Entry PG norm | Other PG norm | Weighted entropy norm | Weighted value norm | Full clip scale | Actor value norm | KL stops |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline | signal | 42 | 0.0884005 | 0.144986 | 0.00810692 | 0.37672 | 0.908873 | 0 | 0 |
| baseline | null | 42 | 0.0918114 | 0.248911 | 0.030271 | 0.377187 | 0.875539 | 0 | 0 |
| baseline | signal | 43 | 0.0991704 | 0.208992 | 0.00889074 | 0.351568 | 0.901909 | 0 | 0 |
| baseline | null | 43 | 0.166808 | 0.211888 | 0.0128294 | 0.372703 | 0.868411 | 0 | 0 |
| baseline | signal | 44 | 0.0765005 | 0.123472 | 0.000662032 | 0.279475 | 0.959487 | 0 | 0 |
| baseline | null | 44 | 0.0522781 | 0.161321 | 0.00245484 | 0.366608 | 0.913485 | 0 | 0 |
| zero_entropy | signal | 42 | 0.0968646 | 0.179958 | 0 | 0.370891 | 0.902014 | 0 | 0 |
| zero_entropy | null | 42 | 0.127597 | 0.38468 | 0 | 0.378946 | 0.853615 | 0 | 0 |
| zero_entropy | signal | 43 | 0.122024 | 0.273015 | 0 | 0.375887 | 0.850529 | 0 | 0 |
| zero_entropy | null | 43 | 0.202167 | 0.279012 | 0 | 0.193957 | 0.892249 | 0 | 0 |
| zero_entropy | signal | 44 | 0.0770022 | 0.12514 | 0 | 0.279481 | 0.959035 | 0 | 0 |
| zero_entropy | null | 44 | 0.056539 | 0.182389 | 0 | 0.364938 | 0.906565 | 0 | 0 |

## Local correct-class probability changes

Percentage-point changes, weighted by entry count across four independent
one-step minibatch experiments; not four sequential training updates.
All variants start from the same checkpoint policy and optimizer state.
The entry-only variant excludes non-entry policy and value gradients,
retains entropy, and retains the original all-row denominator.

| Recipe | Arm | Seed | Full | Without value | Entry policy + entropy |
|---|---|---:|---:|---:|---:|
| baseline | signal | 42 | +0.012653 | +0.014027 | +0.013664 |
| baseline | null | 42 | +0.003306 | +0.005612 | -0.000935 |
| baseline | signal | 43 | +0.007030 | +0.007536 | +0.007844 |
| baseline | null | 43 | +0.011407 | +0.011685 | +0.012835 |
| baseline | signal | 44 | +0.008865 | +0.008992 | +0.008972 |
| baseline | null | 44 | +0.004139 | +0.004327 | +0.004745 |
| zero_entropy | signal | 42 | +0.013112 | +0.015156 | +0.013978 |
| zero_entropy | null | 42 | +0.008633 | +0.010056 | -0.000743 |
| zero_entropy | signal | 43 | +0.006173 | +0.006922 | +0.005054 |
| zero_entropy | null | 43 | +0.026191 | +0.026348 | +0.025140 |
| zero_entropy | signal | 44 | +0.008916 | +0.009052 | +0.009059 |
| zero_entropy | null | 44 | +0.007421 | +0.007649 | +0.007976 |

## Verification and limits

- Installed PPO clipped gradients are intercepted before original optimizer.step and agree with instrumented loss gradients.
- Original policy/Adam and RMS hashes remain unchanged; protected parent artifacts are verified before and after.
- Recurrent sequence IDs, padding and episode starts are preserved; GAE/reward scaling are independently checked.
- Separate saved-numeric audit verifies summaries, probability deltas and source/artifact fingerprints. Gram checks establish compatibility with conservative float32 error bounds, not independent gradient reconstruction; see [review closure](review.md).
- Combined active work: 39.440 seconds / 1,800.
- Saved Gram matrices do not independently reconstruct autograd vectors; installed-gradient parity and reviewed code provide that assurance.
- Sparse per-cell decision groups and fresh rollout/action histories limit cross-checkpoint comparisons.
- Local probability movement is not whole-episode policy improvement or profitability.
- Initial audit precision-check failures and the serialization repair are preserved; no probe outputs or research criteria were changed.

See [protocol](protocol.md), [conclusion](conclusion.md),
[pre-run review](pre_run_review.md), [independent receipt](independent_review.json)
and [progress](progress.md).

Read-only verification:

```powershell
python experiments/entry_updates.py verify
```

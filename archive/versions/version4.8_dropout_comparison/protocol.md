# Dropout controlled comparison

Compare the completed v4.7 seed-42 run with a fresh 2M-step run whose only learning change is extractor dropout p=0.2 to p=0.0. Keep the same frozen datasets, features, reward, costs, network dimensions, PPO settings, seed, eight workers, checkpoint schedule and evaluation schedule. Use separate source and model directories. Do not resume baseline weights.

Primary endpoint: exact final model validation net return. Secondary endpoints: maximum drawdown, profit factor, matched 250k checkpoints and zero-friction diagnostics. Do not stop early based on validation performance or select a different comparison budget after observing results. Technical failures may stop the run and must be reported. No held-out test performance is evaluated.

Before training, verify source/data hashes, equal initialization, identical eval-mode outputs, dropout-induced unchanged-weight likelihood noise, and fresh/resumed optimizer updates on a small isolated fixture. The smoke test is a plumbing check, not a performance comparison.

The previous run used the same currently installed environment, but did not record a full package lock. Record current runtime versions. A single seed can support this comparison but cannot establish a robust effect across random seeds or market periods.

Run `python experiments/dropout_comparison.py status` from the repository to inspect progress. The orchestrator automatically evaluates the exact final model and writes comparison.md after training.

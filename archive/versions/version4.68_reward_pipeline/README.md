# Economic reward through the actual PPO update

The bounded audit found no new production reward-sign, boundary, normalization,
GAE, loss-gradient or Adam-update defect on its tested paths. It joined the real
trading environment and custom network in one controlled integration check.
Production reward code, models and training settings were not changed.

## Why this check was useful

v4.13 already checked real TRAIN collection, normalization, bootstrapping and
gradients without optimizer updates. v4.38-40 checked actual updates on immediate
synthetic +/-1 rewards. This audit connects the economic environment's nonzero
fees/funding and mixed episode boundaries to actual recurrent PPO updates,
including a separate literal Adam calculation and replay without observer hooks.
It adds regression coverage; it does not invalidate or repeat a full market run.

## Completed experiment

Two paths: ordinary RecurrentPPO and the existing entry-masked policy. Each used
four synthetic-candle workers, 32 transitions per worker, the production custom
extractor/LSTM dimensions, dropout, gamma/lambda and loss/optimizer settings.
Each disposable policy received one two-epoch training call, eight Adam steps,
and an eight-step exact replay from identical initial state without audit hooks.
The shorter rollout/batch/epoch settings bound the test; these are not full
production learning trajectories. Seed 42 was fixed, not selected by results.

The four workers exercised sampling cutoff, data end, data gap and artificially
forced liquidation. Fixtures used maker 2/taker 5 bps and explicit funding
settlements. These are invented fixtures, not live market observations or
authenticated fill costs. Historical production config's old 1/4 bps fees were
preserved rather than silently changing the recipes of existing experiments.

| Check | Base policy | Entry-masked policy |
|---|---:|---:|
| Accepted rollout transitions | 128 | 128 |
| Actual optimizer steps | 8 | 8 |
| Hook-free replay steps | 8 | 8 |
| Max raw reward vs log-equity error | 7.353e-9 | 7.353e-9 |
| Max running-return variance error | 4.337e-18 | 4.337e-18 |
| Max normalized terminal observation error | 0 | 0 |
| Max buffer reward/bootstrap error | 1.810e-7 | 1.810e-7 |
| Max GAE reconstruction error | 6.012e-7 | 6.012e-7 |
| Final parameters and Adam state equal hook-free replay | Exact | Exact |
| Max compared gradient error after clipping | 0 | 0 |
| Max parameter error versus float64 Adam reference | 5.959e-8 | 1.177e-7 |
| Global clipping scale range | 0.0692-0.1092 | 0.0693-0.1094 |
| Padding row presentations excluded | 368 | 368 |
| Blocked valid row presentations with zero actor-log-prob gradient checked | Not applicable | 154 |

Actor, critic and shared extractor parameters moved in both paths. Parameter
movement is not evidence of useful forecasting or profit. Recurrent padding was
present and excluded from loss/advantage statistics. Independent gradients,
global clipping and float64 Adam moment/parameter arithmetic matched the actual
installed update within the declared numerical tolerances.

Eight focused tests and the full 346-test project suite passed. The full suite
took 101.806 seconds; existing joblib/NumPy deprecation warnings are retained in
its log and were not test failures. Four deliberately injected defects were caught:
reward sign reversal, incorrect timeout flag, corrupted terminal observation,
and corrupted GAE. Separate literal-value checks establish GAE terminal isolation
and padded-loss/gradient exclusion. These injected failures are test controls,
not bugs found in production. Initial audit-harness corrections are recorded in
development_notes.md rather than attributed to the trading model.

## Limits and decision

The reward oracle starts from environment-reported equity. This checks reward
propagation under costs; it does not independently validate the fee/funding
ledger. Existing trading-contract and historical-funding tests cover separate
accounting scenarios. Terminal normalization uses the observed observation
statistics; bootstrap valuation uses the policy's own value function. Those
checks establish integration, not the economic accuracy of the value estimate.

This is a CPU float32 integration test at fresh initialized weights, including
Adam state accumulated during eight steps. It does not cover every saved late
checkpoint, GPU path, insolvency/reward-clipping extreme, or multi-hour learning
trajectory. It does not complete the separate v4.34 full-loss/no-clipping/
actor-only ablation, and no claim of exhaustive optimizer coverage is made.

The evidence does not support changing reward mathematics or launching another
2M PPO batch as a bug fix. Negative PnL can persist with mechanically correct
updates. v4.67's exploratory 4-hour calibration observation and its failed
trade-count gate remain unchanged. The next strategy decision should address
independent economic evidence and sufficient trade support, not assume a hidden
reward defect until one is reproduced.

This audit used no market datasets, saved models, collectors or protected
outcomes. The full existing project suite is separately recorded in
full_tests.log; it includes its own existing TRAIN-fixture checks. Independent
review and final artifact verification are recorded in review.md. The user has
no new training command to run.

# Bounded economic reward-to-update integration audit

Approved scope: find untested reward/PPO connections, reproduce any bug before
changing production. Existing v4.13 already checked market reward scaling,
bootstrap, padding and gradients without optimizer updates; v4.38-40 checked
actual updates using immediate synthetic +/-1 rewards. This audit joins the
actual trading environment, running reward normalization, mixed recurrent
boundaries and one actual PPO training call on disposable weights.

No market files, saved models, collectors, validation or protected test outcomes.
Use deterministic invented candles with 60 market/17 account channels, nonzero
execution costs and explicit funding events. Four simultaneous workers exercise
sampling cutoff, data end, data gap and artificial liquidation. Seed42,32 steps
per worker, two epochs, batch32. Two paths: base recurrent policy and entry-mask
policy. Keep production custom extractor/LSTM dimensions, gamma/lambda, entropy,
critic coefficient, clipping, learning rate, weight decay and dropout. Override
fees only in fixtures to user maker2/taker5bps; do not alter historical config.
Set initial action biases [-2,0,0] to obtain both sides without a seed search.

Independently reconstruct log-equity reward, running discounted return moments,
normalization and reset, normalized terminal observation, recurrent timeout
bootstrap, float64 GAE and returns. Reconstruct valid-row PPO loss from actual
forward outputs (same dropout realization); compare actual backward gradients,
global clipping and literal Adam moments/updates. Require both actor and critic
movement, correct masked blocked gradients, and nonempty recurrent padding.
Replay the same update without measurement hooks with identical NumPy/Torch RNG,
initial parameters, optimizer state and buffer; require exact final equality.

Known-value unit checks validate independent arithmetic; deliberately corrupted
reward/terminal/GAE arrays and padded loss inputs must be detected or excluded.
Persist summary, fixture fingerprints, source/runtime fingerprints and test logs.
Preserve existing pinned files. Run focused tests, full suite and independent
review; retry a service-limited review. No hypothesis/seed/parameter sweep.

This is an integration correctness audit, not a profitable-strategy test, a
general learning-speed comparison, or completion of v4.34's different unfinished
clipping/actor-only ablation. Passing does not establish that all historical
training steps or reward designs are correct. No production fix without a
reproduced production defect; record uncovered limitations explicitly.

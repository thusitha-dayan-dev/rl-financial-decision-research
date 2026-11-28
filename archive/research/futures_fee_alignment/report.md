# Original Futures fee alignment — completed

29 October 2026. Approved implementation of the [selected scope decision](../futures_scope_alignment/decision.md). This is an economic-contract accuracy correction, not a new alpha experiment or an explanation of the negative market results.

## Completed work

- Root config now uses user-reported Futures maker 0.02% and taker 0.05%. These are user-supplied account assumptions, not independently retrieved current exchange rates.
- Existing shared construction supplies both rates to training, standalone evaluation and professional evaluation.
- `set_friction(..., maker_fee=...)` accepts an independent maker rate. When omitted, nonzero taker changes preserve the existing maker rate; zero taker retains the legacy diagnostic convention of zeroing both commissions. Restore both explicitly after a zero-fee diagnostic. Explicit maker overrides take precedence even with zero taker.
- Professional evaluation forwards maker overrides after existing artifact checks. TP/gap-TP commission uses the actual maker field without a guessed 1:4 fallback. This does not establish real maker fills for every TP order; execution modelling remains unchanged.
- Bare `CryptoTradingEnv` defaults retain historical 1/4bps for legacy generated/research callers. Ordinary runnable training/evaluation paths explicitly use `configured_env_kwargs`, verified below. Bare defaults are not today's account assumptions.
- PPO, reward formula, action space, execution timing, data, SL/TP, cooldown and active callbacks are unchanged. The old fee curriculum remains inactive.

## Verification and limitations

[Fee tests](../../tests/test_futures_fee_alignment.py): **7 passed**, covering 12 literal long/short exit cases, six evaluator override combinations, zero-fee paths, three production factories, and generated contract rejection checks. No model is loaded: resume checks use labelled dummy bytes; the evaluation-contract test isolates the execution comparison with a stubbed normalizer validator.

[Existing trading-contract regression](../../tests/test_trading_contract.py): **18 passed**. Includes equity/reward telescoping, funding accounting, protective exits, cooldown and factory parity. Logs: [fee](tests_final.log), [regression](regression.log).

The first fee test run exposed existing float32 rounding (approximately $0.000084 in gross PnL), not a fee-contract failure. [Initial output](tests.log) is retained. Final literal assertions use $0.000001 fee tolerance and $0.0002 gross/net tolerance. Account arithmetic was not changed to pass tests.

Primary implementation review and automated tests completed; no independent review commissioned or claimed. No market dataset, protected TEST/September/VAL payload, old model, live order or collector accessed. No training launched.

## Historical compatibility

Exact predecessor source/root-document bytes are in [baseline mapping](baseline_mapping.json). Old models, normalizers, manifests, protocols and results are unchanged. Existing artifact guards reject changed fee recipes for resume and changed execution/source contracts for evaluation; do not silently relabel old policies. `RUN_VERSION` and data paths are unchanged; existing output-directory protection remains. A future approved fresh run needs its own output identity; do not run the old training command as a continuation of an old checkpoint.

Prior PPO CLOSE `NO_CONSISTENT_CLOSE_IMPROVEMENT`, decision-value `INSUFFICIENT_SUPPORT`, and carry participation `INSUFFICIENT_PARTICIPATION_SUPPORT` remain. Recent correctly priced PPO research was already negative. Higher accurate fees do not restore a profitable signal.

## Next decision

Correction complete. It does not justify new training or repeating prior comparisons. The unresolved question remains positive executable signal under real costs in the original Futures model; a subsequent experiment must supply a distinct evidence-backed hypothesis and decision. No carry expansion, action expansion, PPO customization or additional 2M run is queued.

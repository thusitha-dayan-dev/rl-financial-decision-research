# Risk-state research runner

Implementation of the independently reviewed [v120 protocol](../version4.120_risk_state_design/protocol.md). Read [progress](progress.md) for the actual readiness state; this file does not authorize execution.

One intervention: expose four current execution-risk values versus four zeros. Both policies have81 inputs, the original77 channels, the same architecture size and paired initialization. The four additions are raw ATR/price, signed stop distance, signed target distance and signed retained favorable-extremum distance, encoded with the fixed reviewed formula. Original hardclip daily features remain in both arms. Native rewards, funding, costs, entries, stops and timing are inherited unchanged.

The question is whether this narrowly defined state information improves cost-inclusive development performance. A confirmed omission is not proof that it caused the historical losses. The old77-input models cannot serve as matched controls for these81-input policies. No old entropy/optimizer/EMA comparison is being repeated.

## Commands and authorization

The approved implementation stage uses generated fixtures only. Unit tests: `python -m unittest discover -s versions/version4.121_risk_state_runner -p 'test_*.py'`.

The saved full lifecycle smoke is exclusive and cannot be blindly rerun over its output. Its six32-step CPU fits are software verification, not a market learning experiment. `readiness.py prepare` creates source/runtime pins only after smoke verification; it does not start market work.

Future market command, **only after final readiness and separately recorded user launch approval**:

```powershell
python -u versions/version4.121_risk_state_runner/risk_runner.py run
```

An absent/stale `execution_approval.json` blocks this command. Do not create this receipt without user approval. The fixed output is `run`; an existing output blocks rerunning. A failed unit is preserved, not resumed or silently retried. A new recovery decision is required.

## Fixed prospective work

Six fresh1048576-step fits: OFF42, ON42, ON43, OFF43, OFF44, ON44. Save384 completed-update model/normalizer pairs;262144 is diagnostic only. Finish all fits before108 unique evaluations/126passes including18 exact reload repeats. Every fit, evaluation item with its repeat, and diagnostic runs in a fresh process. Source, runtime, data/transform, schema and arm identities are checked. Protected TEST/September and the stopped collector are outside scope.

The original primary economic/support gate is unchanged; the stronger gate is a development screen only. No checkpoint selection, extra2M run, scale/feature sweep or automatic architecture experiment follows a failure. See [next decision](next_decision.md).

Prospective24active-hour/4GiB unique artifact cap, minimum6GiB free space, five active hours/20-minute cooling. Historical planning estimate is14–18wall hours, not measured from the tiny synthetic fixture and not a guarantee. Actual progress must revise it. Existing artifacts are retained. No profitability or live-order authorization follows from readiness.

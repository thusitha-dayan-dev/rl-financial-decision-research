# Single next action: design the matched neural transfer diagnostic

Decision date: 2026-10-13. **Protocol preparation selected; fitting NOT READY.** This is a finite design task, not permission to keep generating diagnostics until something passes.

## Question and prospective plan revision

Can a simple recurrent representation or the existing custom representation fit a fixed market target and retain skill on later consumed development data, under matched samples and economics? The tree result in v4.73 cannot answer this neural question; synthetic cue studies cannot answer market transfer.

This supervised diagnostic is separated prospectively from PPO promotion. Preparing it before the production-shaped PPO gate passes revises the ordering of the v4.74 plan. It does **not** waive the failed sampled-risk requirement, promote a model, or establish an RL market pilot. More network depth is not the proposed intervention.

## Deliverable and readiness checklist

Write one versioned protocol and independent prelaunch review. Reuse earlier audited definitions when they fit; do not repeat their experiments just to populate this document. Before a fit is ready, resolve and pin all of the following:

| Required item | Current disposition |
|---|---|
| Target and samples | Choose one existing economically aligned target, causal opportunity grid, label horizon, exact train/calibration/score memberships and overlap purge. v4.73 is the reference to inspect, not an automatically interchangeable PPO target. Exact selection pending. |
| Inputs and representations | Fixed available-at-decision features, train-only transforms, simple recurrent and current custom representations with a matched output objective; fixed tree/training-mean and shuffled/null controls. Specify sequence/state reset and the adapter needed to supervise the custom representation. Pending. |
| Economics and interpretation | Specify prediction units and cost assumptions. User-reported fee assumptions are maker 2 / taker 5 bps; legacy production 1 / 4 bps must not silently carry over. Fix fill delay, crossing/slippage, funding, horizon, boundary and overlapping-trade treatment. If only scoring forecasts, say so; do not convert forecast MSE into a trading-equity claim. Pending. |
| Budget and repeatability | Fixed seeds, endpoint/update/time cap, source/data fingerprints, model/transform pairing, no extension until success or checkpoint selection on score rows. Pending. |
| Predeclared decision table | Ability to fit, later skill vs train-mean/tree, null rejection and support thresholds must be distinct. One primary endpoint and treatment question, not a capacity sweep. Pending numerical thresholds. |
| Access | Only allowlisted v4.11 TRAIN and consumed VAL can be considered, both development-only. Exact study memberships still pending. Protected TEST and September reservation remain inaccessible. |
| Independent review | Review the completed protocol and runner before launch; unavailable reviewer means pending, not passed. Not yet done for a future runner. |

Completion of the protocol task must produce an explicit **GO / NOT READY / NO-GO** disposition for that one future study and a finite compute budget. This document itself is NOT READY and contains no executable training prescription. Do not launch a second route automatically if readiness fails.

## Interpretation and stop rules to retain

- If neural models cannot fit a verified learnable control, investigate the specific input/optimization failure before interpreting market generalization.
- If training fit improves but later skill does not, close that target/feature/representation recipe; do not default to more layers or a 2M PPO run.
- If later predictive skill improves, assess economic relevance and support under the frozen assumptions. Prediction improvement is evidence for a later policy hypothesis, not a profitability claim.
- A later RL candidate must resolve or explicitly preregister a justified prospective replacement of the learning gate. A deterministic evaluator default cannot retroactively erase sampled drawdown failures.
- No confirmation access, live orders, collector restart, entropy sweep, or historical entry-only PPO pilot is part of this next protocol task.

## Later conditional path

After the bounded neural evidence and a coherent policy/observation/execution contract, decide whether a single historical development policy comparison is justified. Only supported development results can lead to independently eligible confirmation and paper assessment. Neither stage is currently scheduled or passed.

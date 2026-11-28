# Maintained exploration of the planted cue

The final sampling-support check passed in all three fits. The registered unaided action and economic gate failed in all three. More correct sampled entries under this intervention did not rescue cue-conditioned decisions at the matched 32,768-step budget.

| Seed | Correct first requests out of 176, native → treatment, last rollout | Lowest LONG/SHORT sampling rate within either cue, last 8 rollouts | Unaided mean WAIT probability at update 64 | Correct mirror pairs | Signal net, base / stress |
|---|---:|---:|---:|---:|---:|
| 42 | 1 → 20 | 10.12% | 97.86% | 0/24 | 0 / 0 |
| 43 | 1 → 18 | 9.17% | 96.99% | 0/24 | 0 / 0 |
| 44 | 1 → 25 | 11.21% | 96.75% | 0/24 | 0 / 0 |

In the last rollout the mean first-request GAE advantage for the correct action was +0.359 to +0.415 across the six seed/cue combinations. The wrong direction ranged from −0.538 to −0.421. Thus the agent sampled both outcomes and received a directional distinction even late in fitting. These are sampled advantages before PPO minibatch normalization.

Unaided deterministic actions were WAIT on all 96 charts per seed at updates 32 and 64. The four final signal/null and base/stress evaluations per seed had zero trades and zero net. Comparing only the two final trade logits gave LONG on every chart for all three actors (48/96 correct directions, zero correct pairs). The charts are 24 previously used, fit-excluded synthetic backgrounds with opposite cues and coin copies.

Both PPO sampling and likelihood evaluation used q = 0.7π + 0.1 per action at episode starts. Subsequent rows and deterministic evaluation used the native policy. The change also affects the learning derivative: for an action a, ∇log q(a) = [0.7π(a)/q(a)] ∇log π(a). As native trade probability falls, a sampled trade can exert a smaller log-likelihood gradient. This distinction prevents interpreting this result as a rejection of every exploration method or a quantitative diagnosis of BTC losses.

All three GPU fits matched the native seed-specific initial tensors and completed 64 updates. Internal saved readout reconciled model/scaler hashes, 64-rollout count histories, four archived count snapshots per seed, the late support check, and the action and economic gates. Net outcomes were checked during each full evaluation against its execution trace. Retained controls were reused. The decision is to close this specific sampling-floor treatment. The remaining optimization question concerns the size of the cue-dependent update relative to the shared action preference when correctly rewarded trades are present.

[Fixed comparison](plan.md) · [Implementation](run.py) · [Saved results](output/result.json) · [Saved verification](readout.py)

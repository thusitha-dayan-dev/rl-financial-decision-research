# Full synthetic fits with the wrong-entry head term omitted

One of three treatment seeds met the fixed final learning and economic criteria. All three stopped choosing WAIT at the first decision. Two earned positive mean net on the signal fixture under both cost assumptions. The all-seed criterion failed.

| Final seed | First WAIT / LONG / SHORT | Correct first requests | Correct mirror pairs | Mean signal net, base / stress (USDT) | Mean null net, base / stress (USDT) |
|---|---:|---:|---:|---:|---:|
| 42 | 0 / 96 / 0 | 48/96 | 0/24 | −8.87 / −15.32 | −8.87 / −15.32 |
| 43 | 0 / 60 / 36 | 84/96 | 18/24 | +28.15 / +21.68 | −8.88 / −15.35 |
| 44 | 0 / 24 / 72 | 72/96 | 12/24 | +15.84 / +9.34 | −8.89 / −15.38 |

The three original matched controls chose WAIT on every final chart, with zero trades, correct pairs and net. All treatment seeds executed 96 trades per final condition. Identical first actions between matched signal and null cases and negative null net discriminate the mixed direction results from a benefit of simply trading more. Seed 42 always chose LONG. Seed 43 reached the 18/24 requirement exactly. Seed 44 stayed below it despite its improved economics. All three had zero correct pairs at the descriptive halfway point. The evaluation bank had 24 previously used, fit-excluded mirrored backgrounds; the 96 charts include two coin copies on each side.

The only intervention was inside the actor surrogate during training. For a wrong-direction first request, the linear action-head weights and bias were detached while its input retained the native derivative. Full financial losses, fees, rewards, value learning, entropy and the forward policy remained intact. The sign used to identify a wrong request comes from the known planted rule. This is training-time side information. It supplies no real-market label usable before a BTC trade. The evaluation used the original signed input available to both arms and the native policy without gradient routing.

Each treatment fit matched the native initial tensor digest and first rollout counts/advantages, then completed 64 updates of 512 synthetic transitions on CUDA. The first actual minibatch verified the routed parameter and input derivatives for each seed. Native log probabilities remained identical at every optimizer evaluation. The process-local routing was removed before each evaluation. The saved readout verified model/scaler hashes, both costs, native and treatment checks at both checkpoints, and recomputed mirror-pair scores and classifications.

**Decision.** Direct wrong-entry head feedback contributed to the all-WAIT behavior on this matched fixture. The intervention yielded correct conditional actions in some seeds but did not reliably learn the rule. If examining generalization next, predefine fresh synthetic backgrounds and evaluate all three frozen treatment policies and matched controls without further fitting. Keep BTC reward and production settings unchanged. The study cannot identify how much BTC loss is attributable to this mechanism.

[Prospective plan](plan.md) · [Training](run.py) · [Saved comparison](comparison.json) · [Verification](readout.py)

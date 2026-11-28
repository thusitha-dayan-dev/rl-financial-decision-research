# Where the synthetic policy gets its directional preference

By update 32, five of six actors ranked the same trade side on all 96 reset observations. The sixth (native initialization, seed 42) correctly switched sides on four of the 24 mirrored backgrounds at update 32 and zero at update 64. These are forced trade rankings. The original three-action economic gate still applies.

For the native linear action head, write the LONG-minus-SHORT logit as h·w+b, where h is the input to the action head, w the difference of its two weight rows and b the difference of their scalar biases. The saved-checkpoint mean gaps on the same 24 generated evaluation backgrounds were:

| Calendar / seed | Initial | Update 32 | Update 64 | Final scalar b | Joint term at 64 | Correct pairs after subtracting fit-bank offset at 64 |
|---|---:|---:|---:|---:|---:|---:|
| Zero 42 | −.00103 | −.00419 | −.00590 | +.00194 | −.02089 | 3/24 |
| Zero 43 | −.00103 | +.45402 | +1.13016 | +.00609 | +1.04835 | 0/24 |
| Zero 44 | +.00017 | −.28403 | −.51011 | −.00378 | −.48870 | 0/24 |
| Native 42 | −.00108 | −.00264 | −.19634 | +.00098 | −.18479 | 0/24 |
| Native 43 | −.00100 | +.55011 | +1.04090 | +.00436 | +.98235 | 0/24 |
| Native 44 | +.00041 | −.17585 | −.54414 | −.00330 | −.53387 | 0/24 |

The joint term equals mean[(h64−h0)·(w64−w0)]. The other two change terms are mean[(h64−h0)·w0] and mean[h0·(w64−w0)] plus the scalar bias change. The joint term had the final direction in all six actors and exceeded the other individual change terms in magnitude. For zero 42 the terms largely cancel. This is an exact endpoint decomposition in the model's native coordinates. The hidden vector includes the effect of the checkpoint's observation normalizer. The decomposition does not identify the update that caused the bias or isolate a particular upstream layer.

To test one simple remedy, we subtracted each final actor's own mean trade gap measured on the 32 training backgrounds from its gap on every evaluation chart. This unsupervised scalar correction used neither the evaluation scores nor the correct directions to set the threshold. Five actors still had zero correct pairs, and the best had three. Decisions here ignore WAIT. This diagnostic provides no economic evidence for a policy change.

We used CUDA frozen inference at three anchors per arm/seed, with no optimizer updates. The zero-initial anchor was reconstructed from the paired native initialization, with its policy digest checked against the original. Every available archived full argmax was reproduced (15 anchors), and all six final gap arrays matched the previous diagnostic within floating-point tolerance. All 18 policy digests matched before and after measurement. The 96 evaluation charts include duplicated coin cases and give 24 paired backgrounds. These previously used development backgrounds measure the planted cue only.

**Decision.** Close the single-intercept explanation. If pursuing training causality, use the documented loss of sampled correct entries to test whether maintaining their sampling support during learning preserves the cue-specific trade ranking. Such a test must describe how it handles on-policy PPO, and measure native WAIT/LONG/SHORT decisions and net outcomes on held-out synthetic charts. This measurement supplies no reason to change BTC execution or training.

[Code](run.py) · [Saved per-anchor results](results.json) · [Earlier ranking](../direction_rank/report.md) · [Sample counts](../code_path_audit/report.md)

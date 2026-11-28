# Conclusion and next diagnostic

The registered study is complete and its learning gate fails: signal seeds
42, 43 and 44 all fail; null controls remain valid. All six fits reached exactly
65,536 transitions. Source/artifact verification and independent reconciliation
agree. Training finished at approximately16:52Asia/Colombo on2026-10-08; the
post-run independent review was completed during the user's later status check.

Deterministic signal mean net is +41.7187, +6.5827 and +107.9918 simulated USDT
per episode. The first two trade only19and3times across32episodes and capture
30.0%and5.4%of their rule returns. Seed44 captures82.9%with76trades, satisfying
the deterministic component. Every sampled signal mean is negative:
-0.1732, -23.8006 and -7.1982; sampled drawdowns exceed the1%limit in all three.
Thus partial learning is visible, especially seed44, but reliable performance
across seeds and both evaluation modes is not established.

All18reference checks pass. A rule using the deliberately supplied cue remains
profitable with these simulated production costs and exits; HOLD returns zero.
All initial signal policies improve in mean net, but that does not meet the
registered success criteria. Signal42sampled gross159.633 across32episodes is
erased by fees166.642 (net funding credit1.465); other sampled signal streams
already have negative gross. Fees alone cannot explain the entire failure.

No new reward/accounting defect was found by the covered checks. This does not
prove the absence of all production bugs. The test deliberately supplies known
predictive information, so insufficient BTC features cannot explain THIS
synthetic failure. It does not settle whether real-market features have edge.

The current result cannot isolate next-open execution as the cause: v4.80 also
differs in economics, cooldown, episode structure and useful decision count.
Here only1,024entry opportunities occur per fit, versus4,096previously. The
unmasked rollout still contains many actions that cannot become entries.
Those are hypotheses for learning difficulty, not causal findings from this run.
Do not increase network depth or repeat a2Mfit on this evidence.

## Bounded next step, before another fit

Inspect the six saved policies without updating weights, using a separately
registered synthetic diagnostic. On identical fixed paths for deterministic
and sampled evaluation, record probabilities at entry opportunities, visible
cue class, action confusion and resulting costs. Include the zero-policy
baseline and null arms. This separates weak cue/action preference from a policy
that selects a good argmax but assigns substantial probability to costly errors;
the present deterministic/sampled sets differ, so their raw return gap cannot
isolate that effect. Do not choose a favorable temperature, seed or checkpoint.

Record recurrent-state handling, frozen observation normalization and episode
starts; verify probabilities sum to one and requested/effective actions agree.
Use fixed seed roots, a written active-time cap and independent summary checks
before execution. Then choose at most one learning-design comparison supported
by those measurements (for example useful-decision sparsity), keeping the
current production economics fixed. No such new fit is launched by this report.

This is an engineering learning control, not a profitable BTC model. Production
integration, causal market eligibility, live-state parity, generalization and
independent confirmation remain unresolved. Test/September data stay untouched.

Read-only current-evidence verification:

```powershell
python experiments/bridge_learning_gate.py verify
```

Detailed returns: [report](README.md). Independent scope: [review](review.md).

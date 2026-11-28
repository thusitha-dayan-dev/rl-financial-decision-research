# Findings and next decision

The registered entry-clock intervention changes the synthetic learning gate
from zero of three signal seeds passing to all three passing. Null controls
remain valid. Independent saved-ledger reconstruction agrees. This is useful
evidence of a training/environment-design problem in the preceding fixture.

Deterministic signal net per episode is6.4782/6.6792/9.1718, versus baseline
-4.7192/+0.0843/+0.1814. Sampled signal net is8.0592/6.1189/5.4686, versus
-32.2873/-31.9250/-13.4600. All meet the original reference-capture, trade-support
and drawdown gates. Deterministic null policies abstain with zero net; sampled
null means remain negative. The clock-restricted untrained signal policies
have nonpositive deterministic means and negative sampled means: restriction
alone did not make these initial policies profitable.

The three-action space, fees, delayed reward, network architecture, optimizer
and total transition budget stayed fixed. Larger layers or fewer action labels
were not necessary to solve this particular fixture. This does not establish
that either change can never help a different problem.

Entry eligibility was the manipulated variable. Its consequences include fewer
unnecessary fills/costs, less occupation before useful cue decisions, different
account states and reward-normalization trajectories. The result does not isolate
one mediator, nor demonstrate a reward arithmetic bug or explain every loss in
the production model. The handcrafted clock aligns with the fixture's cue and
price-jump schedule; applying every16steps to BTC would be unsupported.

Ignored requests remain numerous because PPO still makes three-way decisions
on every step. This was an execution-eligibility intervention, not action masking
or event-time PPO. Production already has its own position/cooldown/holding rules,
which require their own causal evaluation. v4.13 masking evidence is not reversed
by this different synthetic experiment.

Next: a separately registered production-semantics bridge, starting with literal
synthetic execution/accounting checks and a timing-rule feasibility audit before
any market training. Keep market edge and execution learnability as separate
questions. See next_bridge_design.md. No automatic2M batch, production patch,
test access or claim of live profitability follows this result.

# v4.49: fixed-horizon net-target equivalence audit and comparison design

User authorized checking the proposed gross/net-target comparison against
previous cost-label work and preparing a bounded comparison. Before fitting
another market model, audit whether identical-feature Ridge net labels provide
a distinct learning problem under these fixed endpoints and constant costs.

Read existing v4.27 outer LONG/SHORT cost ledgers at all nine horizon/fold
cases and both costs. Verify parent completion hashes. Do not refit a market
model, select new thresholds, inspect protected test data or restart collection.
Reconcile net target algebra with saved price-scaled fees/crossing/funding.
Use a deterministic synthetic fixture to check the Ridge affine-label identity,
including identical regularization/intercept/scaler, both costs, and shuffled
labels. Synthetic fits are software/math checks, not market evidence.

If the algebra makes fee-only refitting redundant, record this and revise the
proposed comparison to isolate the actual extra target component and net-value
decision rule. Do not claim that net labels by themselves reveal new market
information, or that this establishes the cause of the original PPO loss.
The output is a verified audit plus a precise design, not a completed market
comparison. No cost/threshold/horizon search or production modification.

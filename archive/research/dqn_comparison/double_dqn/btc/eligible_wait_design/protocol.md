# Eligible WAIT coverage and opportunity diagnostic

Frozen design, 17 November 2026. Scope authorized by the user's acceptance of the proposed protocol/readiness assessment. This is a diagnostic of the current DQN entry-conditioned evidence, not another forecast fit or a claim of a profitable strategy. Design completion is not runtime readiness.

## Question and distinction from completed work

Does excluding eligible original WAIT decisions materially change the observed distribution of available net trade outcomes under the current native delayed-entry contract? Compare WAIT and executed-entry strata within each seed/block/cost, preserving the original account state. Direction selection using future outcomes is an explicitly labelled hindsight ceiling, never a policy.

The prior joint Ridge screen failed 11/12 later economics cells. The earlier decision-value study already tested a policy-independent fixed-hour opportunity grid, net labels and WAIT with a different fixed-settlement contract; all twelve rules stayed flat. The prior-day range re-entry study already valued one specified pattern at PPO WAIT decisions and found negative expectancy. Neither is evidence that generic all-state net regression is new. The present narrow change is the missing eligible-WAIT population of the exact three current DQN paths and native exits. It does not reopen those failed strategies, their horizons, or reward/optimizer work.

## Data and timing

Only the guarded consumed TRAIN source and the three hash-bound dev exports in btc/inputs.json, plus the existing 342 DQN saved traces/ledgers. Before derived/raw access call require_access on the declared ancestor and verify export hashes, calendars and pinned runtime. No test, September, download, collector, model fit or historical-model inference.

The complete saved-trace census finds 134,959 eligible due-action states with 96 bars remaining: 132,412 WAIT and 2,547 entries. These are seed/cost/path-state memberships, NOT unique market timestamps or independent samples. Exclude 13,556 otherwise eligible states with inadequate horizon; record exclusions by cell. The first due step is never eligible. At due step u, the relevant request is u-1 and features must end at that request. Occupied/cooldown-blocked requests are not eligible WAIT. Reconstruct saved paths with saved actions and the pinned delayed wrapper; do not reinterpret request-time flatness as next-close eligibility.

Inventory output is a saved-file census only. Some zero-entry mandates were absent from the prior feature screen's hash map; they are explicitly newly pinned in inventory_verification.json. Native replay/ledger parity for every mandate remains a preflight obligation. The census is not such a parity receipt.

## Fixed selection and work budget

Keep all 2,547 original eligible executed entries. For WAIT, retain at most 32 per seed/block/cost/mandate, ranked ascending by SHA256 of the ASCII key `eligible-wait-v1|seed|block|cost|mandate|absolute_request`. Break hash ties by request index. Sample without replacement; no outcome or feature enters ranking. Save the full membership, selected keys, counts and source hashes before computing any branch outcome. The cap is 10,944 WAIT rows, at most 13,491 total rows. This is full-population eligibility coverage with sampled WAIT economics, not exhaustive WAIT-outcome scoring.

Each WAIT row receives descriptive weight N_wait_in_mandate/n_sampled_wait; entry rows weight 1. Preserve strata separately; do not average seed/cost duplicates as independent observations. Report each cell separately, plus counts of unique request timestamps and repeated timestamps. Include whole UTC-week summaries and effective sample limitations. No p-values or confirmatory intervals are planned; the fixed hash sample is reproducible coverage, not a new random holdout.

One CPU controller, no GPU fits, maximum 350,208 original replay steps and 2,590,272 branch steps (13,491*2*96), cumulative including attempts and preflight. Wall-clock cap 60 minutes, peak worker memory 4 GiB, output 512 MiB. Require 6 GiB available memory and 2 GiB disk at launch. Continuous execution, no cooling schedule. Stop and save exact progress if any cap/integrity condition fails; no automatic sample enlargement, parameter sweep or budget refund. Inspect existing processes before launching; preserve unrelated processes. A short generated fixture timing estimate must fit the cap before market replay.

## Native labels and checks

At each selected due step, clone the original reconstructed pre-step account/environment state, without changing the original stream. Require eligible and flat; apply LONG or SHORT immediately at that due close in the raw native environment. Subsequent requests WAIT. Use original native costs, signed funding, sizing, exits and compulsory 96-bar settlement, as in wait_audit/measure.py. WAIT baseline is zero for the isolated branch. Record starting equity, quantity, fees, funding, exit reason/time, cash and net equity bps=10000*cash/starting_equity. Do not mix original account-size cash sums with equal-notional portfolio returns.

Original selected-entry cash must match existing saved LONG/SHORT labels to the prior 0.005 USDT ledger tolerance. Native replay must match every saved request/due/open/eligible flag, rewards, equity, funding and ledger under the original verification contract. Branch operations must not mutate the original state; generated tests must cover both directions, terminal settlement, funding timing, cooldown, request offset and clone isolation. Require finite inputs/results and exact membership/horizon reproduction. Restore identical state before each side; early native exit ends that branch. Existing run source can inform implementation but do not import an archived top-level executor or its cooling schedule.

## Readout and fixed decision

For each of 18 cells and separately WAIT/entry strata report: sampled and population counts, weighted mean LONG and SHORT bps, both-loss fraction, fraction with at least one positive side, weighted hindsight max(0,LONG,SHORT), median/tail descriptors, original chosen-side cash for entries, and UTC-week distributions. Clearly distinguish estimated WAIT population quantities from complete entry quantities. Report base/stress separately because original policy states differ; do not claim a paired cost intervention on identical accounts.

The diagnostic can identify whether the entry-only conclusions are population-limited; it cannot establish an observable selection rule, market skill or the causal source of losses. Even positive hindsight value is expected in noisy markets and never meets a profitability gate. There is no `profitable`/`promote` classification in this stage. Successful completion is COVERAGE_DIAGNOSTIC_COMPLETE; missing parity or capped work is INCOMPLETE_OR_INVALID. All original negative gates remain unchanged regardless of outcome. No model or threshold is selected from these results.

## Sequential economics boundary

Do not turn oracle LONG/SHORT/WAIT labels into a sequential claimed strategy. Before any sequential candidate run, require a separately frozen causal rule with a substantive economic rationale, fit/selection restricted to earlier matured labels, no later-state threshold selection, and a nonredundancy comparison with the completed v53-v99 and decision-value work. No such candidate is selected by this design.

A future sequential protocol must simulate the entire action-dependent occupancy/cooldown/sizing path from each mandate reset, native delayed fills/fees/funding and end settlement. Its fixed gates must include positive after-cost equity growth at base and stress in every later block, support and drawdown limits, cash-WAIT and appropriate matched controls, week/tail concentration and saved ledger reconciliation. Numerical candidate-specific gates and budget must be frozen before running it; they cannot be supplied after observing its results. Reused development remains exploratory. Independent review is pending before any promotion; reserved outcomes require their existing access gates.

## Current readiness

Complete: prior-study assessment, full eligibility census, saved timing/horizon arithmetic, fixed membership algorithm/work caps and this protocol. Pending: sampled membership receipt, isolated runner, generated checks, full native parity, measured resource preflight and saved-outcome verifier. No branch replay, new outcome labels, predictor fit or sequential strategy evaluation has run. Next implementation work is authorized within this protocol; execution requires those concrete readiness checks, not renewed permission for the same scope.

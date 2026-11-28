# Economic control findings

All six final checkpoints and the registered reference/control checks completed.
Saved-artifact and independent ledger checks agree with the failed learning
gate. Full integrity/control closure is recorded in README and review.

The flat recurrent recipe that passed the immediate-cue screen does not meet
the registered sparse/delayed economic signal gate at65,536 transitions.
Known profitable synthetic opportunities exist: the visible-cue rule earns
10.42/10.54/11.98 simulated USDT per episode on deterministic evaluation sets.
Signal PPO earns-4.72/+0.084/+0.181 respectively. The two positive means come
from only1and2 trades across32episodes, versus120and137 reference trades;
they fail both reference-capture and minimum-support requirements. All three
sampled signal policies lose money (-32.29/-31.92/-13.46 per episode).

## What this establishes

- Readable immediate cues and small action cardinality alone are not sufficient
  for this fixed PPO recipe/budget to solve the economic fixture.
- The failed economic gate occurs with an explicit known signal, so absence of
  real-market features cannot be the sole explanation of this synthetic failure.
- Seed42 captures positive gross PnL before fees (309.80 across32episodes), but
  incurs451.01 fees and9.80 funding after451 trades. The rule uses119trades.
  Excess cost from unnecessary trading is visible in that seed. Seeds43/44
  mostly abstain deterministically instead of reliably exploiting opportunities.
- Sampled mean returns are lower on their separately registered evaluation
  episode sets. Deterministic and sampled evaluations use different paths, so
  their observed gap cannot be attributed solely to action sampling. Lower
  losses or rare positive trades do not meet the preregistered learning gate.

## What remains unknown

This does not establish a production reward/optimizer bug or prove PPO cannot
learn the fixture with another justified design/budget. Sparse opportunity
timing, delayed credit, reward scale/normalization, exploration, occupied-action
redundancy and effective sample count remain intertwined. There are3actions,
unchanged from the passed immediate-cue test; the number3 is not isolated as
causal.65,536 transitions are not equal numbers of useful cue decisions:
this fixture exposes the cue once per16steps and an opportunity in only about
half those blocks. Production performance and real-market feature edge remain
separate, unresolved questions.

The fixture deliberately omits leverage/liquidation, market microstructure,
stop/TP ambiguity and real historical funding. It validates its literal ledger,
not the entire existing CryptoTradingEnv. Actual market training remains gated.

## Next bounded comparison to specify

Retain HOLD/LONG/SHORT, the same price paths/cues, fees, funding,4step holds,
reward, seeds and policy recipe. Change only entry eligibility: allow a new
entry at the known16step block decision clock, rather than every flat step.
Still allow LONG/SHORT when that block's cue says NONE, so the model must learn
when to abstain and which direction to take. Other-step requests become ignored
actions, counted explicitly; this is not a two-action policy or a future-aware
profitable-opportunity filter. Signal rule outcomes should remain exactly equal.

This proposed test asks whether repeated off-clock entry opportunities and
positions blocking cue-time entries impede learning. It cannot establish that
three actions are too many, and ignoring more requests also changes the share
of effective decisions; disclose that semantic difference. Report opportunity
exposure/accepted-entry counts as well as total steps. Register a finite budget
and test the exact single-change/ledger/reference invariants before fitting.

No follow-up comparison is implemented or launched in this version. Do not
silently increase this study's budget, remove fees, replace the3actions with2,
add network layers or repeat market2M training. Profitability remains unproven.

# v4.104 daily volume-conditioned reversal design

One new hypothesis selected and specified; independent design review completed. No model trained, data replayed or profitable candidate identified.

Question: does reversing the previous completed day's price move, only when that day's BTC volume is below its preceding30daymedian, produce consistent next-day net returns under fixed taker fees and both crossing scenarios?

This is a fixed decision rule on existing data, not a new information source or PPO fix. Prior breakout reversal controls kept breakout event times; this rule uses a fixed UTC daily calendar. Funding-contrarian rules use a different input. The repeated TRAIN research history still makes any result exploratory.

- [Selection and prior-work comparison](selection.md)
- [Exact protocol](protocol.md)
- [Implementation plan](implementation_plan.md)
- [Completed-work ledger](progress.md)
- [Documentary/source pins](evidence_inputs.json)

The public research motivates a question, not expected BTC profitability: evidence is cross-sectional and stronger in smaller/less-liquid pairs. Our30daymedian and Binance taker-cost implementation are expressly adaptations.

Next action is reviewed implementation and synthetic tests before one bounded no-fit replay. The replay and its result are not completed by this design. No user training command is required. Collector stays stopped; old failed gates and reserved data remain protected.

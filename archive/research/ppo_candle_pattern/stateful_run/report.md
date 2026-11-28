# BTC decisions with recurrent memory

The extractor did not provide consistently profitable entry choices at the states visited by the three hourly BTC policies. Across both later blocks, extractor choices lost less than actor choices for seed 42 and more for seeds 43 and 44. All 18 seed/block/layer means were negative. The fixed criterion passed for zero seeds.

The replay preserved recurrent memory across bars and position closures for 171 mandates of 1,024 steps. All 175,104 actions, equity paths, rewards, funding paths and complete trade ledgers matched the saved base-cost evaluations. At eligible flat states we valued a single LONG or SHORT until native exit or 96 bars and treated WAIT as zero. We used all eligible states for telemetry and a spaced subset for labels. The supervised readouts were fitted on the first development block and tested on the two later blocks. The PPO weights and scalers were frozen.

|Seed|Test block|Selected states|Extractor|LSTM|Actor|Native action|Extractor minus actor|
|---|---:|---:|---:|---:|---:|---:|---:|
|42|2|151|-3.72|-4.97|-5.57|-1.18|+1.85|
|42|3|143|-3.55|-7.50|-6.50|-3.22|+2.94|
|43|2|142|-4.90|-3.70|-3.64|-4.70|-1.26|
|43|3|142|-9.08|-6.30|-6.59|-4.04|-2.49|
|44|2|144|-6.66|-3.87|-3.37|-6.34|-3.29|
|44|3|139|-4.86|-7.47|-4.75|-4.59|-0.11|

Values are mean basis points of account equity per selected opportunity after simulated costs. Of 861 later test observations, 747 occurred after the first bar with prior recurrent state. Extractor choices remained negative in all six test rows when the first bar was excluded. Pooled 95% paired intervals in basis points, resampling mandates within each later block, were 42: -0.49 to +5.25, 43: -4.56 to +0.76, 44: -4.67 to +0.75.

The three policies visited 21,365 eligible states across all blocks, including WAIT. They visit different sets of states. The saved verification matched 834 selected actual trades to the corresponding alternative within the bounded holding period and reconstructed the six later readouts. A separate calculation from saved arrays reproduced all three bootstrap intervals. These are internal checks.

The measured cash is conditional on a single action in the original policy’s account state. A replacement policy could visit different states and alter its total return. This test uses previously consumed development periods and base costs. It does not identify the causal share of BTC losses due to the LSTM. Close this diagnostic without selecting a bypass fit. The separate hourly versus 15-minute BTC study retains its own final decision.

[Fixed plan](../stateful_plan.md) · [Saved results](result.json) · [Verification](verification.json).

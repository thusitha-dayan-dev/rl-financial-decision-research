# Can the value predictions rank entries?

For the 540 native LONG/SHORT entries among 861 selected later decisions, this audit compared the frozen readout prediction for the actual side with its simulated after-cost outcome in equity basis points (bps). The earlier veto tested the sign of the larger of the two side predictions. This test instead evaluates continuous ordering for the original trade direction.

|Seed/block|Entries|Actor Spearman|Low third net|Middle third net|High third net|
|---|---:|---:|---:|---:|---:|
|42_b2|65|+0.037|-1.31|-5.06|-1.83|
|42_b3|61|-0.227|-5.02|+0.73|-18.48|
|43_b2|111|+0.017|-3.17|-6.93|-7.93|
|43_b3|88|+0.084|-4.14|-7.23|-8.25|
|44_b2|114|+0.223|-9.59|-9.90|-4.52|
|44_b3|101|+0.150|-10.26|-8.32|-0.20|

All six actor high thirds were negative. Seed 44 consistently ranked the high third above the low third, with the high third close to zero in block 3. The other seeds did not reproduce that pattern. None of the three layer readouts met the fixed cross-seed criterion. The retrospective thirds serve only to describe ranking.

Using block 2 scores alone to fix the cutoff, block 3 retained 39/61, 44/88 and 20/101 native entries for seeds 42, 43 and 44. Mean equity net bps per accepted entry were −8.51, −8.25 and −2.58 respectively. Skipped entries contributed zero. These conditional comparisons reuse BTC periods and the states visited by the original policies.

## How concentrated was the historical difference?

The original extractor-minus-actor readout advantage for seed 42 occurred in 11 of 19 mandates in each block. After omitting the two largest positive contributors, the weighted difference fell from +1.85 to +0.05 bps in block 2 and from +2.94 to +1.25 bps in block 3. Positive differences were found outside the strongest mandates, especially in block 3. The extractor itself had negative average net in both blocks. The saved results include all seeds and mandates.

Close the saved ranking branch without changing thresholds or selecting an actor or extractor filter. The next market decision remains the hourly versus 15-minute BTC comparison. [Plan](plan.md) · [Numbers](results.json) · [Previous WAIT test](../no_trade_readout/report.md).

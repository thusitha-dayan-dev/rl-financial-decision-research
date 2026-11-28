# Could the policies identify entries worth skipping?

The primary actor readout did not consistently identify entries for which neither side was profitable. It flagged 115 true cases out of 268 flags across all 861 selected states (42.9% precision versus 43.0% prevalence). Among the 540 native entries it flagged 84 of 229 true cases, or 36.7% recall. Precision on native entries was 44.0% (84/191), versus their 42.4% prevalence.

|Actor, seed/block|Actual no-trade prevalence|Flag precision|Recall|Ranking AUC|Uplift from skipping (USDT)|Matched random uplift (USDT)|Remaining net (USDT)|
|---|---:|---:|---:|---:|---:|---:|---:|
|42_b2|41.7%|42.6%|41.3%|0.496|+32.85|+169.94|-144.89|
|42_b3|45.5%|28.6%|21.5%|0.382|-79.05|+111.54|-537.87|
|43_b2|35.9%|40.0%|31.4%|0.494|+182.74|+134.45|-484.21|
|43_b3|45.1%|47.6%|15.6%|0.528|+33.42|+13.81|-538.41|
|44_b2|41.7%|48.9%|36.7%|0.556|+533.84|+441.59|-373.50|
|44_b3|48.2%|51.9%|40.3%|0.485|+471.30|+279.31|-163.38|

|Readout|Native entries skipped|Skipped both-side misses / 229|Losing cash avoided|Winning cash forgone|Net uplift|Matched random uplift|Remaining net|
|---|---:|---:|---:|---:|---:|---:|---:|
|actor|191|84|2,786.54|1,611.43|1,175.11|1,150.64|-2,242.26|
|recurrent|113|45|1,600.29|1,048.65|551.63|575.04|-2,865.74|
|extractor|121|56|1,419.76|1,112.74|307.01|619.99|-3,110.35|

Cash figures sum simulated USDT across separately capitalized reused development mandates. The primary veto spared 134 losing entries but also skipped 57 winning entries. Its net uplift was 1,175.11 USDT against the native choices; the conditional expectation for equally many random skips within each mandate was 1,150.64 USDT. The 24.47 USDT difference gives little aggregate support for selective timing. Seed 42 underperformed its random comparison in both blocks. All three readouts failed the all-seed/all-block criterion, and all six actor overlay rows remained net negative. The same predictors estimated separate expected side returns. Their maximum is an observable proxy for no-trade risk. These results bound that proxy on these states; they do not test all possible predictors of the joint event.

The verification reproduced the state counts, score rankings and skipped-cash arithmetic from saved arrays. No new markets, policy calls, model fitting or replay. A deployed veto would change subsequent trade opportunities, so the values measure conditional decisions on previously visited states. Close this WAIT filter and retain the existing market comparison decision.

[Design](plan.md) · [All results](results.json) · [Source](calculate.py).

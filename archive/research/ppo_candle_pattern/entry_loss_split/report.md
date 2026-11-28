# Cash lost on selected BTC entries

Of 861 previously labeled hourly-policy decisions in later development blocks 2 and 3, the policy waited on 321 and entered on 540. At the predetermined 96-bar maximum the selected side lost money on 384 entries. We use only these 384 to split the loss. Every bounded branch value was converted from equity basis points to USDT using that mandate’s recorded equity immediately before the action. Classification uses the alternative side’s simulated net after base costs. The amounts below are positive magnitudes of the actual chosen side’s bounded loss.

|Seed|Block|Opposite side profitable: count|Loss USDT|Neither side profitable: count|Loss USDT|
|---|---:|---:|---:|---:|---:|
|42|2|19|452.47|23|383.96|
|42|3|14|313.23|33|545.90|
|43|2|36|837.63|39|725.82|
|43|3|23|522.98|41|642.88|
|44|2|38|865.55|46|926.03|
|44|3|25|592.92|47|763.70|
|All|Both|155|3,584.78|229|3,988.29|

Neither side profitable accounted for 52.66% of 7,573.08 USDT in losing-branch cash. The difference was 403.51 USDT. Its mean loss was 17.42 USDT per event versus 23.13 USDT when the opposite side was profitable. Its total was larger in four of six seed/block cells and for each pooled seed. Block 2 pooled favored more loss in the opposite-profitable category (2,155.64 versus 2,035.80 USDT); block 3 pooled had more in the neither-profitable category (1,952.49 versus 1,429.14 USDT). These are descriptive sums across separately capitalized episodes and shared BTC periods. They exclude profits, WAIT and unsampled entries. They cannot be interpreted as a single portfolio loss or a strategy exploiting hindsight.

Original-ledger cross-check: 12 of the 384 losing entries lasted beyond the diagnostic cap in the original policy, and two eventually closed at nonnegative PnL. Keeping the same two fixed groups and using their actual ledger exits gives signed loss totals of 3,584.78 and 4,033.31 USDT respectively. This sensitivity calculation retains the two eventual gains. Source checks verified all used mandate trace/ledger hashes, action identities, alternative value records and reproduction of the original counts.

The larger historical total gives entry selection a modest descriptive lead. Both problems remain material. A useful decision criterion for further entry-selection work is whether pre-entry information can identify the no-trade cases consistently on later blocks. The existing layer economics gate remains closed.

[Saved numbers](result.json) · [Calculation](../entry_loss_split.py) · [Source study](../stateful_run/report.md).

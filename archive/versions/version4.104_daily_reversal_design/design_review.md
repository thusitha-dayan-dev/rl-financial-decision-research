# Independent daily reversal design review

Approved for implementation, with no unresolved design blocker. This is a DESIGN ONLY review of selection.md, protocol.md and implementation_plan.md; design_review.json binds their exact SHA256 hashes. It does not approve a market replay or certify implementation readiness.

The only requested gate clarification was the UTC entry-week convention. The final protocol fixes epoch weeks as floor(timestamp_seconds/604800). It also fixes empty-trade descriptive output, zero-start closed-trade drawdown, strictly negative loss streaks, entry-month attribution and a 1e-7 bps absolute/zero-relative ledger tolerance that does not relax economic gates.

The earlier breakout studies used channel-triggered schedules, including when direction was reversed. This candidate uses completed UTC-day return sign and below-normal daily volume on a fixed daily clock. It is meaningfully distinct within the inspected evidence while reusing the same consumed history, price information and holding horizon. Existing volume/activity model failures remain failures. Premium source recovery remains closed. No completed optimizer/reward/entropy work is reopened.

The mechanism is a plausible exploratory question, not established BTC Futures evidence. The proposal explicitly limits cross-sectional and small/less-liquid-asset literature transfer, does not claim replication, and does not attribute its 30-day median to the paper. This review assessed those limitations as written, without independently re-fetching external papers.

Index arithmetic is correct: current daily volume occupies t-95..t, and the preceding 30 complete daily volumes jointly occupy t-2975..t-96. Price return uses t and t-96. Historical lookback may cross a scoring-fold start because it is already known. Decision, entry t+1 and exit t+97 stay inside one half-open fold. Daily queued orders close before reopening at the shared endpoint; both fees and crossing remain charged. Entry-exclusive and exit-inclusive settlement ownership prevents double funding.

From the documented UTC grid and fold bounds alone, eligible decisions are 73152..92928 (207), 93120..112800 (206), and 112992..132768 (207), each at stride 96. Final exits are 93025, 112897 and 132865. These are metadata-only fixtures, not observed signal/trade counts.

With quantity 1/P, signed filled-price cash profit equals gross minus adverse crossing; fees are 5*(A+B)/P bps and signed funding is deducted over entry < event <= exit. The seven arms, common opportunity denominator and complementary daily reversal partition avoid silently changing schedules or promoting a successful control. Support, both-cost all-fold positivity, comparator superiority and top-five removal are demanding fixed engineering screens; they do not establish statistical power or profitability.

Required implementation tests, guard/pins, process inspection, capped execution, literal ledger verification and separate independent readiness/final reviews remain pending future stages. Reviewed reports are enumerated in design_review.json. No market payloads, outcome arrays, models or network were accessed, and original documents/root files were not edited by this reviewer. This is not a current-process audit, exhaustive repository novelty proof, or fresh historical result recalculation.

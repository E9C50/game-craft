# Economy design and resource flows

Start with one resource, one player decision and a period that matches play. Trace every source, transfer, conversion and loss. A currency total alone cannot tell you whether a new player is stuck, a veteran has no use for coins, or a market is becoming more expensive.

## Explain the system in plain text

For each resource record unit, precision, owner, cap, persistence, transferability and whether it can be bought. Include time, inventory capacity, attention, position and opportunities when they constrain a decision. One resource with two interesting uses usually teaches more than multiple currencies with a single use each.

| Machinations concept | Question | Salvage example |
|---|---|---|
| Source | What creates units, how often, under what condition? | A successful return credits 12 scrap |
| Pool | Who holds them and how many fit? | A locker caps at 20 scrap |
| Drain | What permanently removes them from this system? | Returning to sea consumes 4 for repairs |
| Converter | Which inputs become which outputs? | 10 scrap converts to one optional winch head |
| Trader | What changes owner without changing total supply? | Two captains exchange a head for coins. A transaction fee is a separate drain |
| Gate | Which route or probability directs flow? | The player chooses repairs or an optional purchase when eligible |
| State connection | Which condition changes a rate or enables an action? | An equipped head increases yield on wrecks. Equipping alone creates no scrap |

Write the execution order. A simultaneous update samples starting stocks before changes. A sequential update lets a newly earned unit fund a purchase in the same step. When two drains want the last unit, specify priority, all-or-nothing versus partial payment and rollback. Name the clock for every rate. A resource per battle cannot be compared to a drain per hour until battle duration is known.

## Reconcile the ledger

For one owner, **closing = opening + created + transfers in + conversion outputs − destroyed − transfers out − conversion inputs − expired − discarded overflow**. Treat each event once. Aggregate across the whole population and internal transfers cancel. A conversion removes one unit type and creates another, so reconcile separately by resource. Store events with a unique transaction reference, authoritative outcome, before/after amount, reason, version and period. Use synthetic or minimized identifiers. Replaying a confirmed transaction must never double its effect.

### Worked policy

Credit earned scrap, discard excess above capacity, then attempt a mandatory repair. A player unable to pay keeps what they have and cannot depart through the paid route. For this illustration offer one optional purchase only if three units would remain afterward. This reserve is an illustrative player policy. The player must have another way to recover from an unaffordable mandatory cost.

| Case | Opening | Earned | Overflow | Repair paid | Optional paid | Closing | Interpretation |
|---|---:|---:|---:|---:|---:|---:|---|
| First trip | 0 | 12 | 0 | 4 | 0 | 8 | The optional item would breach the reserve |
| Second trip | 8 | 12 | 0 | 4 | 10 | 6 | Upgrade acquired, next departure still feasible |
| Poor return | 0 | 3 | 0 | 0 | 0 | 3 | Missing 1. Offer a free short salvage job or baseline vessel |
| Almost full | 17 | 12 | 9 | 4 | 10 | 6 | Show overflow before departure, or change storage design |

Run [economy.csv](../examples/economy.csv) with the [calculation helper](../scripts/balance.py). Rows are independent cases, so carry closing forward yourself for a timeline. Test a different resolution order if the game charges repairs before storing rewards. Closing at the same value can hide wildly different amounts of lost effort.

## Set prices by time to a meaningful decision

1. Choose the milestone and context. “By the third outing a newcomer can try either tool and still afford one retry.” List guaranteed income and compulsory costs separately from skill-dependent bonuses.
2. If net flow per period is positive and constant, periods to price P with reserve R and initial stock S are max(0, ceil((P+R−S)/net)). This estimate assumes spending at period end, no intervening cap, no other purchases and no randomness. When net ≤ 0 and the player lacks funds, mark the goal unreachable under that policy.
3. Test cap and ordering first. With cap 12, repair 4, price 10 and reserve 3, the maximum post-repair stock is 8. Waiting longer can never reach 13. Raise the cap to at least 17, allow a separate storage route, or move the payment before the cap where appropriate. Simulate again.
4. Compare low, typical and high earners under several policies. Include a newcomer who buys a tempting cosmetic early, an optimizer who saves, an unlucky run, an intermittent player and a long-time player with stock. Inspect p10, median and p90 time to goal and the fraction that never reach it within the window. Keep unreachable cases visible.
5. Give the result a player-facing explanation. “Two ordinary trips buy the winch. A bad first trip still leaves a free practice route.” Fix progression traps before adding a shop.

### Feedback and payback

A tool costs 18 scrap and adds 3 scrap per qualifying outing. Simple payback is six qualifying outings if there is no cap loss, upkeep or opportunity cost. With only half the remaining outings qualifying, roughly twelve total outings may be needed. If another tool enables a different play style immediately, compare the experience too. A speed upgrade that yields more currency that buys more speed is a reinforcing loop. Depending on the goal, keep the acceleration for a short climax, taper benefits, widen alternatives or start a new phase before values become unreadable.

For a balancing loop, name the delay. A population attracts trade, trade raises rents, high rents drive population away. If rents respond to yesterday's peak, the town may alternate between boom and vacancy. Model a step change and a sustained shock. Adjust the rate, lag or cap separately, and show the player enough context to plan.

## Diagnose drift

| Observation | Distinguish | Action to test |
|---|---|---|
| Balances rise, vendor prices fixed | Saturation or obsolete goals versus market inflation | Inspect meaningful spending opportunities by cohort. Add voluntary outlets with enduring utility or expression |
| A basket of common traded goods gets dearer | Currency expansion, a supply shock or different item quality | Track a fixed-quality basket, quantity traded, players and net creation over time |
| Median looks healthy, newcomers cannot repair | Distribution and timing problem hidden by veterans | Separate tenure and death history. Add a low-risk recovery path and retest |
| Players never spend potions | Replacement uncertainty, unclear benefit or trivial fights | Show replenishment or supply a practice encounter with a visible refill |
| A trade cycle generates value with no risk or time | Rounding, reversible conversion, duplicate rewards | Enumerate a round trip including fees and minimum quantities. Fix the responsible edge, reconcile existing balances |
| A season ends with unusable credit | Expiry or an incomplete redemption path | Make timing and conversion visible, preserve purchased entitlements and provide a fair remedy |

A pooled stock divided by active users can rise just because low-balance users leave. Report net flow for a fixed cohort and the population's composition. A traded price index needs stable weights, comparable goods and a defined base period. Price changes for a single scarce item do not establish economy-wide inflation.

## Boundary and ethics checks

- [ ] Test exactly enough, one unit short, full inventory, zero income, restore, duplicated reward and interruption between cost and grant.
- [ ] Verify source totals and conservation under transfers. A negative ledger needs an explicit credit rule and a visible path out.
- [ ] A legal purchase cannot strand a player. A non-paying route remains playable. No adverse change depends on payment history.
- [ ] Inspect both directions of a conversion and every loop that returns to its starting resource. Confirm cap, rounding and simultaneous action rules.
- [ ] Keep paid and earned balances distinguishable when their terms differ. Review changes with [monetization ethics](../../game-business/checklists/monetization-ethics.md). Avoid silently confiscating accumulated value.
- [ ] Name the next test and fallback. Use [balance review](../checklists/balance-review.md), [retention](11-retention-and-long-term-engagement.md) or [live operations](../../game-business/references/04-live-ops.md) for follow-through.

## Sources

Adams and Dormans, *Game Mechanics*, chs. 4–9 and Appendix C on internal economies, Machinations, feedback and simulation. Schreiber and Romero, *Game Balance*, chs. 3–8 and 11 on resources, curves, trading, cost and growth. Fullerton, *Game Design Workshop*, ch. 5 on system dynamics. Luton, *Free-to-Play*, chs. 2–4 on value exchange and measurement. Ledger policies, safeguards and examples here are original implementation guidance.

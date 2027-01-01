# Economy design and resource flows

Start with one resource, one player decision and a period that matches play. Trace every source, transfer, conversion and loss. A currency total alone cannot tell you whether a new player is stuck, a veteran has no use for coins, or a market is becoming more expensive.

For missing money [reconcile a ledger](#reconcile-the-ledger). For a blocked upgrade [compare progress across periods](#compare-progress-across-periods). For a redesign [choose a pattern](#choose-a-resource-pattern-deliberately) and trace its [effect on trade](#trading-price-levels-and-currency-boundaries).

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

### Draw the flow, then execute a turn

In this salvage example a boat comes back with scrap. The operator pays once for repairs, may spend the surplus, and can equip an upgrade for future trips. A free shore job is one possible recovery rule. The diagram uses a simplified Mermaid notation. Solid arrows show material or a transaction outcome. Dotted arrows show enabling and delayed effects. Write counts beside each transaction because a diagram alone does not specify timing.

```mermaid
flowchart LR
    sea["Wreck income"] --> credit["Credit scrap"]
    shore["Free shore job"] --> credit
    credit --> locker["Locker up to 20"]
    credit --> overflow["Discard excess"]
    locker --> bill{"At least 4?"}
    bill -->|Yes| repair["Pay 4 once"]
    bill -.->|No, retain stock| shore
    repair --> surplus{"At least 13 left?"}
    surplus -->|Buy| tool["Convert 10 into a winch"]
    surplus -->|Wait| save["Carry balance forward"]
    tool --> save
    tool -.->|Later eligible wrecks| sea
```

Choose one source at the start of the period. Overflow is only the excess after filling the locker. A failed bill starts no purchase and enables the next shore job. A successful conversion credits exactly one head and carries the remaining stock. Decide whether equipping is automatic and when the rate changes. A free job needs its own duration, eligibility and exit. A player with no boat, cargo, currency or friends must be able to start it.

For larger systems separate a sheet for **stocks and flows** from one for **conditions**. If an upgrade doubles output next period, show the condition as a change to yield. Creating a separate two-unit grant as well would double count it. For each node write who initiates it, which inputs it requires, how partial fulfillment works, whether it can retry and the event that makes the result observable. A supply line and its UI notification should never both award the same credit.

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

## Compare progress across periods

Averages can hide a hard stop. Use the [first-purchase worksheet and calculator](../templates/balance-sheet.md#first-affordable-upgrade-over-several-periods) when a fixed income table, one cap, one bill and one purchase approximate the question. Here a new captain starts with 0. Each outing yields 2 scrap with chance 1/4 or 12 with chance 3/4. Mean gross income is 9.5. Cap is 20, repairs cost 4, the winch costs 10 and the reserve is 3.

| Policy in the first three periods | Purchased | Blocked | Still pending | Design consequence |
|---|---:|---:|---:|---|
| No recovery | 45/64 | 16/64 | 3/64 | A poor first return stops a quarter of all paths |
| Free job adds 8 next period when short | 57/64 | 0 | 7/64 | An unpaid bill now costs time and play, with a viable recovery |
| Cap 16, no recovery | 0 | 16/64 | 48/64 | Nobody can meet all three obligations in order |

Verify the first row by hand. Two rich outings complete the purchase on period two, with probability 9/16. A rich, poor, rich sequence leaves 8, then 6, then 14 before purchase, adding 9/64. A poor start stops immediately. Under recovery the poor starter carries 2, earns 8 at shore, pays 4 and holds 6 before going back to sea. A rich third job now unlocks the winch, adding 3/16 to the completion probability. **Both first policies have a median purchase period of two**. Comparing medians alone obscures a serious difference. Even the rescue misses 90% by the third period. These are model probabilities, never a forecast of observed retention.

If the player can choose which jobs to take, try saving, buying early, upgrading a source, and keeping an emergency balance. If income depends on skill or prior events, carry that information in the state. For a small system propagate probability mass by state and merge only states with the same future choices and rewards. For a larger system follow a reproducible simulation plan.

1. Define the first question, starting distribution, time horizon and resolution order. Choose person, party or entire market as the simulation unit. Sample participants who can interact together.
2. Set plausible ranges from the supplied data. Preserve correlated variables such as faster clear times and greater reward rates. Run independent policy variations, including a returning player with obsolete goods. If data are absent, label every assumption.
3. Start from a hand-reconciled trace. At each step log attempted action, eligibility, quantity, stock delta, overflow, duration and reason for failure. Assert nonnegative stock where debt is forbidden, caps, ownership, no repeated grants and ledger closure. Save a failing path.
4. For sampled runs record seeds and model revision. Compare policies against equivalent external scenarios where possible, then use fresh seeds to check stability. Publish the unresolved share and uncertainty with quantiles. An event with zero observed failures may still be possible. A state-space proof requires explicit coverage and assumptions.
5. Perturb one rate, cap, cost, delay or eligibility rule. Compare the first point of divergence and a downstream consequence. An affordability fix can move the bottleneck to storage, equipment slots or the next bill. Test the player-facing explanation and both save versions.

## Choose a resource pattern deliberately

The pattern names follow Adams and Dormans, chapter 7. The harbor examples are design alternatives. Choose the smallest structure that creates the intended decision. Avoid stacking all sixteen into one economy.

| Pattern | Intent and structure | Harbor application | Failure to check |
|---|---|---|---|
| Static engine | Maintain a dependable baseline with an external source feeding a pool | The quay produces one repair kit per trip | A cap reached while away can make a promised grant worthless |
| Dynamic engine | Invest output to increase its future rate or batch size | Hire a diver who improves salvage on deep wrecks | The first purchase becomes mandatory because every alternative falls behind |
| Converter engine | Cycle resources through two recipes with a surplus limited by time, inputs or capacity | Scrap makes traps, traps retrieve extra scrap after a tide | A free instant cycle generates infinite value. Zero seed stock can also halt it |
| Engine building | Make assembly and tuning of a production chain the central challenge | Pair a winch, sorting deck and warehouse to match a route | One compulsory chain eliminates experimentation. Show throughput and queues |
| Static friction | Pay a recurring cost independent of current wealth | Each departure consumes a repair kit | A flat cost can eliminate newcomers while barely touching veterans |
| Dynamic friction | Scale a drain with the state that creates it | More active hulls require more maintenance | A delayed bill after selling the fleet can plunge stock below zero |
| Stopping mechanism | Each repeat raises cost or reduces yield until a defined reset | An overworked wreck is progressively stripped | No visible reset or alternate site leaves an unexplained penalty |
| Attrition | Spend strength to deplete an opponent's resources | A tug expends fuel to dislodge contested cargo | Repeated attacks on the weakest crew may amplify a lead |
| Escalating challenge | Progress increases the demands of the next task | A successful tow leads to deeper currents | If better tools erase the new skill test, only travel time rises |
| Escalating complexity | Unprocessed work generates additional problems faster than the player clears them | Wet crates obstruct routes and slow drying | Sudden irreversible collapse needs visible causes and a restart |
| Arms race | Rival investment drives competing offense, defense or counters | Reinforced hulls reward precision hooks, vulnerable to decoys | An uncapped spending race can crowd out all tactical decisions |
| Playing style reinforcement | Successful use or chosen practice improves a specialty | Careful survey work develops better mapping | Failed attempts receive no practice, or meaningless repetition becomes optimal |
| Multiple feedback | One action changes several processes at different speeds | Rapid dredging earns scrap now but clouds tomorrow's channel | Invisible delayed harm makes improvement feel random |
| Trade | Two owners swap resources with different marginal use | Divers exchange rare glass for shipyard fittings | A thin market can strand a required recipe. Provide a baseline supplier |
| Worker placement | Scarce staff enable or improve competing stations | Put the last deckhand on lookout or sorting | Free instant reallocation can reward constant pausing. Check reassignment cost |
| Slow cycle | A periodic external shift changes the relative value of actions | Spring tides reopen shallow docks and close offshore access | A hidden or infrequent window excludes players with different schedules |

### Describe what the feedback actually does

Draw one closed path, including the delays. For a small increase in the starting stock ask what comes back after one cycle. More tools → more yield → more tools is reinforcing. More boats → higher maintenance → less spare stock → fewer new boats is balancing for fleet growth. A positive sign says how a perturbation propagates. It says nothing by itself about fairness or desirability.

Record direction, which participant benefits, whether the loop creates or destroys value, relative strength, time to respond, duration and how directly players control it. **Determinability** asks whether an early state already lets someone predict the outcome. Run paired simulations from equal starts and from a small first-turn lead. Give the trailing side a plausible best response. Measure when that response ceases to matter. Another hour of visible activity after that point may feel decided.

If a winch compounds too fast, compare a smaller bonus, a shorter profitable season, a second useful outlet and a more limited set of qualifying wrecks. A hidden penalty based on account wealth obscures causality. An explicit capacity, upkeep or route restriction can be planned around. Conversely, if every advantage is immediately canceled, skilled play may feel pointless. Preserve a useful local victory even when limiting long-run divergence.

## Trading, price levels and currency boundaries

For a player market define goods, units, quality, settlement currency, who can list, matching priority, fees, cancellation, expiry and protection against incomplete settlement. Define what happens when inventory fills between listing and delivery. Hold the offered goods or recheck them at execution. Commit both legs and any fee as one logical operation. A retry with the same transaction ID must return the recorded result. Reconcile inventory and currency independently. A failed trade restores the original holdings or an explicit recoverable claim.

**Example.** A buyer opens with 40 tokens, a seller with 5. One head sells for 12. A seller fee of 1 is destroyed. Closing balances are 28 and 16, total 44 from 45. The head changes owner, so no new head is created. If the fee instead funds a public treasury, include its balance and total supply stays 45. Test a disconnected buyer, simultaneous buyers for the last head, cancellation during execution and a price near the rounding increment.

**Measure prices and access separately.** Define a fixed basket of two rope bundles and one head of constant quality. Base prices 3 and 12 cost 18 together. New prices 4 and 13 cost 21. With base 100 the index is 116.7. At a net earning rate of 6 tokens per trip, the basket moves from 3 to 3.5 trips on a continuous estimate, or four whole trips from empty. If typical earnings also reach 7, ordinary effort stays at three trips. Check entrants and veterans separately. Report missing trades, volume and bid–ask spread. A stale listing is weak price evidence.

- **Broad rising prices** with rising net issuance and healthy quantity may warrant retuning an excessive source or testing a voluntary sink. If a storm destroyed rope supply, restore the supply route first. Lowering all income could make the shortage worse.
- **Broad falling prices** can accompany productive improvements. Check sellers' ability to cover crafting inputs, incentives to hoard, unfilled orders and fixed debts. If a compulsory tax removes more than the active population earns, scale back the drain or provide a predictable base income. A cheaper common good may be welcome.
- **Thin markets** need an exit even with no other players. Test one seller, no buyers, a new shard and a returning player holding obsolete stock. Compare guaranteed buyback against fixed-price crafting, with round-trip analysis to prevent a subsidy loop.
- **Multiple currencies** need separate jobs. For earned scrap and paid cosmetic credit, state what each buys, how to earn it, whether exchange is possible and how balances restore or refund. Show real-money totals, bundle leftovers and confirmation before spending. A fixed-price alternative avoids requiring an unwanted residual. Keep required repairs independent of payment. Preserve the provenance of paid and awarded units even when presented together. Recheck [purchase design](../../game-business/references/03-f2p-monetization-design.md) before introducing another layer.

### Choose health measures for the genre

| Family | Productive decision | Measure by cohort and period | Stress state |
|---|---|---|---|
| Run-based action | Bank now or risk another room | Fraction banking, loss on failure, return to control | A poor run after a depleted start |
| Builder | Expand throughput or buffer a bottleneck | Queue length, idle fraction, restart cost | Power loss with an empty input stock |
| Strategy | Invest or contest territory | Payback horizon, first advantage and comeback opportunity | Losing one early worker |
| Survival | Craft protection or keep emergency stock | Time below reserve, stranded fraction, supply route | Consecutive failures with broken tools |
| Collection RPG | Target a missing part or improve a favorite | Time to usable build, duplicate conversion, deterministic route | Last part unavailable after rotation |
| Persistent trading world | Produce, trade or consume | Net issuance per active hour, basket, volume, spread, concentration | Low population, patch shock and failed settlement |
| Cozy management | Expand or express a preference | Purchases actually used, overflow, viable no-spend path | Long absence and full storage |

Specify what counts as active and use a consistent time basis. For a measured faucet-to-drain ratio, show both totals and mark a zero drain as undefined. A ratio of one can hide a rich group accumulating every unit and a poor group losing stock every day.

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

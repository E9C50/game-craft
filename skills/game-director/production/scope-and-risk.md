# Scope, capacity and risk

Protect the smallest complete version of the player's promise. Produce an ordered cut list, a capacity forecast with assumptions, and an owned [risk register](../templates/risk-register.md). Use [pitfalls](pitfalls.md) for warning signs and [milestones](milestones.md) for the next decision.

## Define the smallest version worth making

Write the **promise** in player language, the **proof** that would establish it, and the **floor** below which the promise fails. A single satisfying fight might prove a timing mechanic. A paid campaign also needs a complete arc, onboarding, save reliability, supported controls, and a truthful description of its extent. Keep prototype, vertical slice and sellable scope separate.

For a two-person salvage game the promise could be “Decide when to turn back with a full hold before the tide seals the route.” The floor includes a readable tide, loot competing for slots, two routes with distinct hazards, a way to escape, understandable loss, and an immediate retry. A dock economy, four biomes and online crews are candidates for later. Remove the tide and the pitch changes. Cut the fourth biome and the decision survives.

### Slice a feature by dependencies and variants

1. List the happy path, failure, recovery, interrupted save/load and required accessibility paths. Include first use, repeat use, empty state and invalid state. Enumerate which systems each path touches.
2. Count **variants that require a distinct decision or test**. Three hulls × four cargo types × two sea states gives 24 combinations before control schemes. A shared animation or data table may reduce creation cost. State-dependent behavior can still multiply test cost.
3. Put dependencies in order. Mark which items can start with a stand-in. Mark the first irreversible expense, such as recording final dialogue, and the last point at which a change is cheap.
4. Divide into protected promise, delivery necessities, optional depth and experiments. Give each optional item a cheaper substitute and the player cost of removing it. Protect accessibility, safety, legal obligations, owned purchases, save integrity and advertised commitments.
5. Compare **remaining** cost and future support burden. Prior spend does not make an unfinished feature cheap. Include migration or compensation for removing shipped work.

## Forecast with units

Start with observed costs of a representative accepted unit. If there is no sample, run a short spike and give a range. Label guesses. Use the same time unit on both sides.

- Available effort per role = assigned workdays × focused hours/day − known support, meetings and leave. Deduct a reserve once, in capacity or costs.
- Remaining effort = setup still required + sum of quantities × remaining unit costs + integration, validation and revision. Avoid counting review twice if it is already in accepted-unit cost.
- The earliest possible end must cover both the longest dependency chain and each constrained role's workload. Cash runway is a separate constraint. Calendar waits, signing, ratings and store review can extend a feasible effort estimate.
- For a repeatable pipeline, compare low, central and adverse cases. A small set of estimates does not justify a statistical confidence label. Reforecast after one accepted batch.

### Example decision

One artist has 15 days × 5 focused hours = 75 h. Set aside 10 h for support and 10 h for rework, leaving 55 h. The reusable kit needs 15 h. Eight rooms cost 4–7 h each, including first integration. At 47–71 h total the eight-room target fails the adverse case. Five rooms need 35–50 h. Plan five, reserve the sixth until time data improves, and make one optional route recombine two rooms. A separate engineer can accept one room per day only after the kit works. Put those days on the calendar and schedule the final playthrough. Do not promise delivery just because the art fits.

For financial exposure use opening cash, **dated** committed receipts and obligations, recurring burn, one-off costs and a protected reserve. Test a delayed receipt and a no-sales period. Report the first date cash drops below reserve. Price and demand assumptions belong in [the business memo](../../game-business/templates/business-model-memo.md). Seek qualified review for tax, employment or contract decisions.

## Manage uncertainty with observable triggers

Imagine the slice failed. Ask separately about player value, technology, content throughput, external dependencies, licensing, player safety and team health. Convert each plausible explanation into “because [cause], [event] could produce [loss].” An event already happening is an issue with an action, not a future probability.

| Risk | Early warning and deadline | Prevention | Fallback and owner |
|---|---|---|---|
| Tide is only visible through color | At the first muted grayscale test, players cannot identify the safe route | Add a height ruler and disappearing footholds to the blockout | Keep a persistent route marker. Design owns the retest |
| Flooding exceeds target frame time | By slice review the slowest supported device misses the frame budget in a full room | Test dense reflections and particles early | Swap to a cheaper water layer and repeat visibility checks. Art owns it |
| Rooms take too long | First three completed rooms exceed the 5 h central forecast on average | Build one difficult kit piece and log iteration cost | Lock five rooms and move an optional discovery. Production owns it |
| Store submission slips | Evidence for a required submission item is missing at the internal cutoff | Confirm current official lead times and reserve correction time | Move the announcement until approved. Release owner decides |

Use probability and impact bands with written reasons. A rare lost-save risk can block release even if its averaged score is small. Rank first by non-recoverable harm and time to act, then by effect on the promise and cost of learning. For comparable monetary losses with evidence, expected loss = probability × loss. Correlated failures need a joint scenario. Do not add overlapping loss estimates or present a guess as measured probability.

## Change control at the right scale

For “add co-op,” trace control ownership, enemy targeting, camera constraints, disconnects, saves, matchmaking, testing, moderation and post-release coverage. Local shared-screen play may test whether teamwork creates value, but cannot validate latency or online trust. Offer **one recommendation** plus what changes in scope, date or budget. Record the trade in the [decision log](../templates/decision-log.md). Approval to explore a change is distinct from permission to change paid entitlements or public promises.

1. Compare options on the same player outcome, effort range, irreversible cost and residual risk.
2. Link the accepted change to affected assets, analytics, content, tests and store copy. Retire superseded assumptions explicitly.
3. Set a trigger to revisit it. If the trigger fires, apply the authorized fallback or escalate with evidence.

## Review before committing

- [ ] The smallest version still offers a complete player decision and recovery path.
- [ ] Forecasts include integration, device coverage, localization, accessibility and external waits where relevant.
- [ ] Owners have capacity. The bottleneck and the first cut are named. No hidden overtime is necessary.
- [ ] A known issue has a due action, and a risk has a measurable warning, mitigation, fallback and review date.
- [ ] Changed claims, dependencies and save compatibility have been checked in the [milestone plan](../templates/milestone-plan.md).

## Sources

Chandler, *The Game Production Toolbox*, chs. 4, 7–8, 13 and 18 on change requests, scheduling, budget, partners and testing. Keith, *Agile Game Development*, chs. 7–10, 17 and 23 on release planning, maturity, external constraints and small teams. Schreier, *Blood, Sweat, and Pixels*, chs. 2–3 and 5 for case-based warnings about commitments, rework and solo scope. Numerical examples and thresholds are illustrative.

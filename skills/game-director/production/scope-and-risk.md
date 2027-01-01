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

## Turn a room count into a calendar

The five-room example passes one artist's adverse effort range. It still needs an order of work. Separate effective hours, calendar availability, waiting, bottlenecks and dependencies. A day of work for a specialist available only on Fridays can add almost a week to a small plan. A four-hour review and four days waiting for that review are different costs.

For a transparent first schedule, assume a five-hour usable art day for kit and room work, with the earlier 20 hours set aside outside the focused production slots. The adverse room cost of seven hours gives a 15 h kit followed by 35 h of room work, ten full focused art days in total. The remaining five hours of the 55 h allowance are available for the scoped work. Do not count the twenty protected hours again as free rescue time.

An engineer can begin a room only on the next working day after its handoff and can accept one per day. With no other delays, the kit ends at focused day three. Room completions occur at 22, 29, 36, 43 and 50 focused hours. This corresponds to focused days 5, 6, 8, 9 and 10 when rounded up. Engineering acceptance can fall on days 6, 7, 9, 10 and 11 of that illustrative schedule. Add the final integrated route check and any calendar restrictions. If the support hours actually interrupt those days, substitute the true calendar before promising a date.

Now move the only integration resource to the final week. If five consecutive days are available, the five rooms can consume every day of that week. A full-route check that must happen afterward pushes completion out. More art hours will not remove the final dependency. Options include an earlier shared integration slot, a smaller accepted route or a later date. State which option preserves the player promise at the lowest irreversible cost.

### Make a dependency table before cutting

| Work | Must exist first | What it unlocks | Shorter fallback | What the fallback cannot prove |
|---|---|---|---|---|
| Water level state | Player rule, height datum and saved state | Route, collision, wetness and shortcut | Two discrete states | Continuous buoyancy or intermediate motion |
| Movement kit | Actor size, camera envelope, jump and interaction | Every room and access test | Approved fixed movement profile | Future character variants |
| Wheel and drain | Reach volume, commitment and reset | The defining player decision | One reusable working wheel | Multiple simultaneous interactions |
| Lighting and water | Minimum playable surface and legible hazard | Mood, route reading and device test | Authored shifts, local reflection and clear waterline | Fully dynamic time of day or physical flow |
| Return shortcut | Persistence and post-change entry | Meaningful change to the route | One reopened hatch | A fully interconnected region |
| Final test | Integrated route and target build | Release decision | Earlier internal rehearsal | Final target-device acceptance |

For each candidate cut, follow its outgoing dependencies and identify any stranded work. Removing the shortcut saves a hatch and a return passage, but it may also remove the only moment the player benefits from draining the room. A second variation of the control might cost more animation and testing while adding little new judgment. Keep the shortcut and reuse the existing control if the premise is changing the world. The answer can reverse if mastering different controls is the product promise.

## Account for variants and shared work correctly

Write a feature as a base path plus the exceptions that genuinely change production. Four room skins, two weather states, three languages and two controller layouts yield 48 possible combinations. That is an upper bound on full combination tests for this example. It does not mean 48 unique rooms or 48 independent translations. Identify what is authored once, what is configured, what needs a dedicated version and what can fail only in combination.

- **Shared setup.** Persistent state, load procedure, tools, common navigation, atlas or material system and localization pipeline. Spread setup across future units only if those units are still in the approved scope.
- **Per-unit work.** Room layout, collision, lighting polish, placement, bespoke interactions and a representative route. Include ordinary rework if measured accepted-unit times already contain it.
- **Per-variant work.** Longer labels, translated dialogue, ice changing traction, wet materials changing navigation cues or a different camera hiding a danger mark. Verify the most consequential combinations directly.
- **Integration work.** Cross-room saves, transitions, shared memory limits, delivery packages, device-specific configuration and rollback. A working room in isolation cannot demonstrate these.
- **Ongoing obligations.** Moderation, customer support, server operation, localization updates, event production, compatibility and recovery. A team can afford to build a feature and still be unable to operate it.

Use an explicit test selection. Cover every high-harm or high-cost combination, one baseline in each promised environment and rotating pairs for lower-risk interactions when exhaustive coverage is impractical. Document uncovered combinations. Pair coverage can miss a failure requiring three factors, such as a long translated prompt, a narrow split screen and an on-screen keyboard together. Include known interaction clusters even if a pair list claims completion.

### A trade study for a realistic character

The request is to make a station worker believable in the moment a brake is pulled. Consider three options against the same shot. The first is a close speaking face, fully reactive clothing and loose hair. The second uses an authored close performance, a constrained hairstyle and a garment simulation limited to the hem. The third keeps the worker farther away with strong weight transfer, grip and voice. Compare identity, emotional information, camera freedom, variations, import and target performance. An impressive offline render is useful evidence for appearance only.

If the player must read hesitation in the eyes, the distant option loses the promise. If the player is steering through a crowded platform, the nearest speaking shot may interrupt control and add little value. Keep a controlled conversation angle with a tested cut back to play if it preserves both. Reserve expensive dynamic elements until a moving comparison shows their contribution. A fallback should identify the detail lost, when the change occurs, how the interaction stays correct and what measurement would restore the original choice. Use [render pipeline](../../game-art/references/17-rendering-pipeline-and-performance.md) and [human performance](../../game-art/references/18-digital-human-performance.md) to define that proof.

## Tie risk to the last responsible date

A risk is useful when someone still has time to act. Work backward from the affected delivery. If a fallback takes four working days to implement and two to verify, the decision must occur at least six available working days before the dependent handoff, plus any time needed to obtain the decision. An alert at the final review may be accurate and still useless. Use calendar dates in actual plans and distinguish a business day from a full specialist day.

| Risk family | Early evidence | Decision while reversible | Preserve if cut |
|---|---|---|---|
| Player value | Fresh users cannot explain the effect of draining the room | Test the shortcut reveal before making more rooms | A visible change in available action |
| Content throughput | Second room needs unique tooling or twice the expected revision | Reduce kit variants and prove another room | A distinct decision on each route |
| Client performance | Repeated missed intervals around the wet-floor turn | Compare reflection alternatives and reduce secondary load | Signal visibility and correct hand timing |
| External work | Test asset arrives without editable source or with different units | Reject the sample against the agreement before expanding | A compatible internal proxy |
| Availability | The same specialist owns both final integration and every urgent support fix | Reserve coverage, move review earlier or shrink the dependency | Independent build recovery and critical support |
| Release readiness | Localized prompts overflow or recovery fails during the preview build | Repair shared control or hold the affected path | Accessible cancellation and confirmed state |

Record one **trigger**, one **preventive action**, one **fallback**, one **owner** and the **next decision date** for each material uncertainty. Link to the [risk register](../templates/risk-register.md). Close an item when evidence removes the exposure, the scope no longer includes the risk or the responsible owner accepts a documented residual risk within their remit. An unresolved high-impact problem should not disappear because the original sprint finished.

### Separate correlated failures from independent noise

A late kit can delay every room, invalidate screenshots, shorten test time and move a localization handoff. These effects share a cause. Model a scenario where the kit arrives two working days late, the specialist is also occupied and the most expensive room requires one revision. Rebuild the calendar with these events. Avoid counting the same delayed day under four labels or assuming all tasks slide equally. A parallel text review may still proceed, while a final capture cannot.

Make a second scenario where a room is cheap but the review process cannot accept it. The response may be an earlier sample, a more automated import or less parallel work. A risk exercise should change a decision. If two scenarios give the same recommendation, simplify the report and retain the evidence that would actually change it.

### Reforecast using completed work

Suppose the first three post-kit rooms take 4, 6 and 8 hours to reach the agreed acceptance point. The mean is 6 hours, exceeding the earlier central assumption of 5. The last room also exceeded the assumed adverse bound. After the 15 h kit and 18 h observed room work, 22 h remain from the 55 h allocation. Two more rooms at 8 h each would leave six hours. Three would require 24 h and exceed the remaining allocation by two. These observations support holding at five pending evidence about remaining complexity. They do not establish a stable upper bound of eight hours.

Inspect why the last unit took longer. A one-time import correction belongs in setup if it will not recur. A recurring accessibility pass belongs in every accepted unit. A single difficult boss room belongs in a separate class. Keep the original forecast and the revised one together so the team can see both uncertainty and progress. Revisit the integration calendar after each revision. Effort remaining is only one side of the delivery decision.

Return one recommended scope, a ranked list of reversible cuts, the protected player outcome, the earliest unresolved dependency, the next proof and the scenario that would force a narrower release. Leave new spending, promises and public announcements to the user or authorized decision owner. Execute already authorized project changes within the selected scope and report the checks actually run.

## Put a real handoff on the calendar

Use the [delivery calendar](../templates/delivery-calendar.md) for named assignments. In the four-stop plan two owners each have 24 hours. Both loads fit at the fast estimate, yet the last acceptance check arrives too late. Show who is free at the wrong time and what could actually move. Separate a definite capacity shortage from a poor ordering, and compare a smaller plan against the same calendar. Keep time for the last inspection.

## Sources

Chandler, *The Game Production Toolbox*, chs. 4, 7–8, 13 and 18 on change requests, scheduling, budget, partners and testing. Keith, *Agile Game Development*, chs. 7–10, 17 and 23 on release planning, maturity, external constraints and small teams. Schreier, *Blood, Sweat, and Pixels*, chs. 2–3 and 5 for case-based warnings about commitments, rework and solo scope. Numerical examples and thresholds are illustrative.

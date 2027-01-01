# MMOs and long-running service RPGs

Use when people share persistent progress, form groups, trade resources and expect the world to remain understandable across updates. A large map does not create a functioning service. Prove that ordinary players can find a useful relationship, finish a session and return after an absence. For spatial density use [open worlds](22-open-world.md). For a self-contained expedition use [RPGs](05-role-playing.md).

## Design one living district

Build a ferry district with an all-hours solo journey, a public repair project, a short party expedition and a small market. A newcomer can finish basic repairs alone. Additional participants can operate alternate stations that shorten the crossing or reveal an optional route. A veteran can teach or take a different role without removing the newcomer's chance to operate the lock. A returning player can see their last task, current equipment, pending rewards and what changed. The public story should stay intelligible if someone logs in after a shared event ended.

| Timescale | Player decision | Acceptance question |
|---|---|---|
| Minutes | Take a personal job, join a public task or invite someone | Can I begin while waiting without losing my place or work? |
| One session | Complete a crossing, prepare equipment or help a group | Can I stop after a meaningful result without trapping teammates? |
| Several sessions | Learn a role, improve a craft or build trust | Is there another useful path after an unlucky result or missed meeting? |
| A season | Choose a long project or group objective | Does absence have a practical recovery path? |
| A year or more | Keep an identity and a history through updates | Which earned benefits, relationships, appearance and records persist? |

Keep the first district small enough to observe density. Divide compatible arrivals by time zone, language, level, rules, role and preferred duration. Measure actual overlap. A large total registered population can coexist with an empty beginner expedition. Offer practice, role flexibility and clearly disclosed assistance where appropriate. Avoid implying an automated companion is a human player.

## Quantify the party bottleneck

One proposed five-player expedition requires one defender, one support and three scouts. In one hour, 12 eligible defenders, 18 supports and 60 scouts arrive and each enters at most one expedition. The maximum complete groups are `min(12,18,floor(60/3)) = 12`. Only 60 of the 90 arrivals can be seated under those assumptions. Six supports and 24 scouts remain. A supply estimate based only on 90/5 would overstate capacity by six groups.

Now suppose three willing support players can also defend and choose that role for this session. The counts become 15, 15 and 60. Up to 15 groups can form, serving 75 players with 15 scouts remaining. This is a ceiling before arrival timing, party constraints, refusal and departures. Do not count a flexible person twice. A role switch should be understandable, viable with the available equipment and voluntary. A second design can admit a different party shape while preserving the defining coordination. Test what responsibility becomes invisible when the role rule changes.

Measure wait distributions including people who abandon, time to first useful action, expedition completion, disconnections, early votes, group recovery and access at the quietest hour. If success depends on external chat, test silent strangers and the built-in communication options. Include player reports, block behavior and moderation capacity. A solo alternative can preserve an evening of play while the team repairs availability. It cannot establish that group play is enjoyable.

## Keep the ledger and the calendar coherent

Assume 1,000 participating characters each receive 80 newly issued coins from district activities per day. Repairs remove 25,000 coins, crafting fees remove 20,000 and a market fee removes 5,000. Net new supply is 30,000 coins per day. A 200,000-coin trade between players changes ownership. Only a fee actually removed from circulation counts as a sink. At unchanged participation and behavior, the seven-day net is 210,000. This alone does not prove any particular item will inflate. Track item supply, transaction volume, affordability for new players, hoarding, inactive balances and distribution as well.

Stage one update on a copy of synthetic accounts. Include a new character, a veteran with a full inventory, someone halfway through a reputation tier, a guild leader who left, a character with pending mail and a return after a long absence. Simulate a simultaneous quest completion and service interruption. Record what commits once, what can be retried, which grants remain pending and which historical state must survive rollback. Reconcile inventory, mailbox, market order and entitlement separately. Avoid treating a rollback of executable code as a safe reversal of every persisted decision.

### Test content production as part of the loop

A team can accept eight repeatable encounters every four weeks. A plan consuming three fresh encounters a week demands twelve per four weeks, four more than capacity. A starting buffer of eight masks the deficit for two four-week periods if nothing else changes. Then the queue is empty. Check lead time, event preparation, localization, issue response, quality review and holidays before committing to that cadence. Try a smaller new content schedule plus authored variations in objectives and cooperation. Reject a variation that only multiplies health and time.

Make a return package for someone absent two updates. Preserve earned identity, explain retired systems, give an accessible catch-up route and include practice before high-stakes group play. Let a player choose how much history to review. Compare voluntary return and successful reentry with forced catch-up chores. Include what happens to guild roles, shared projects and rewards after departure or closure.

## Commercial fit and operations

**Premium** or a clearly described subscription can fund a coherent game when ongoing value and service costs are credible. Test the route after a subscription ends and explain what remains. **F2P** can offer transparent cosmetic and optional expansion paths with a practical free progression route. Separate purchase from party eligibility and essential counterplay. Avoid monetizing role scarcity, group pressure or disproportionate penalties for absence.

Name ownership of service incidents, support, moderation, content schedules, migration, reporting and recovery before promising indefinite operation. If the plan cannot support a shared world, a smaller persistent co-op district or asynchronous town may preserve the desired relationships. State what large-scale properties the substitute gives up.

## Working references

Use [multiplayer relationships](../references/12-multiplayer-and-social.md), [economy design](../references/06-economy-design.md), [operations](../../game-business/references/04-live-ops.md), [retention](../references/11-retention-and-long-term-engagement.md) and [production risk](../../game-director/production/scope-and-risk.md). These are synthetic planning cases. [All genres](_index.md).

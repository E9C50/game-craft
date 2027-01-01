# Find a playbook by the decision players repeat

Use one primary playbook. Add a second when it changes a concrete decision. These are lenses for building an original game, not mutually exclusive store tags. Return the loop, the smallest rules or scene needed to test it, an example with units, likely failure cases and the commercial implications the user actually needs.

| Playbook | What the player does | First risk to test |
|---|---|---|
| [Action combat and authored duels](01-action-combat.md) | Read intent, commit, punish or escape | Commitment and counterplay |
| [Platformers and ability-gated exploration](02-platformer.md) | Judge a landing or revisit a route with a new move | Jump envelope and reachable gates |
| [First-person and third-person shooters](03-shooters.md) | Acquire a target, manage exposure and choose a firing window | Sightlines, ammo and effective hit time |
| [Roguelikes and roguelites](04-roguelite.md) | Adapt to a run, build a combination and decide how much to risk | Seed variety and viable recovery |
| [Role-playing games and action RPGs](05-role-playing.md) | Express a role through a build, a party and consequential choices | Progression, specialization and quest state |
| [Turn-based tactics and tactical RPGs](06-turn-based-tactics.md) | Spend actions to control space, initiative and risk | Action economy and readable outcomes |
| [Real-time strategy, grand strategy and 4X](07-strategy.md) | Trade growth, information and territorial control | Timing windows, snowball and victory paths |
| [Tower defense](08-tower-defense.md) | Read an incoming wave and allocate space, time and coverage | Coverage overlap and leak recovery |
| [Deckbuilders and collectible card games](09-deckbuilder.md) | Choose a card now while shaping future hands | Draw probability, timing and counterplay |
| [Logic and deduction puzzles](10-puzzle.md) | Form a hypothesis, test it and transfer the insight | Solvability, hints and board quality |
| [Management, city building and business simulation](11-management.md) | Observe a system, diagnose a bottleneck and invest | Throughput, delayed feedback and recovery |
| [Life, farming and relationship simulations](12-life-farming.md) | Choose how to spend a day and watch the place respond | Time budget, seasons and relationship memory |
| [Survival, exploration and crafting](13-survival-crafting.md) | Prepare an expedition, read danger and decide when to turn back | Recovery paths and recipe dependencies |
| [Sandbox building, automation and factory games](14-sandbox-automation.md) | Construct a solution, inspect its behavior and redesign it | Feedback, bottlenecks and creative ownership |
| [Narrative adventures, mysteries and visual novels](15-narrative-adventure.md) | Interpret evidence, express intent and live with consequences | Branch cost, clue access and state continuity |
| [Horror and pursuit](16-horror.md) | Read a threat, manage exposure and decide when to move | Information, dread and recovery |
| [Idle and incremental games](17-idle.md) | Choose a growth path, automate it and decide when to reset | Payback, time horizons and prestige |
| [Racing and sports](18-racing-sports.md) | Read space, commit to a line or play, then recover | Control, fairness and performance feedback |
| [Rhythm and timing games](19-rhythm.md) | Anticipate a cue and execute with a stable timing reference | Calibration and judgment consistency |
| [Party games and social deduction](20-party.md) | Communicate, bluff, interpret or coordinate in a short round | Participation, hidden information and downtime |
| [Team arenas, MOBAs and objective competition](21-team-arena.md) | Trade personal progress against map control and coordinated objectives | Team composition, opportunity cost and population |
| [Open worlds and travel](22-open-world.md) | Set a destination, discover a diversion and return to a changed place | Travel density, persistence and shared-state costs |
| [Metroidvania and connected ability gates](23-metroidvania.md) | Rediscover a known obstacle using a new tool | Permanent progress, optional loops and recovery after a reload |
| [Match-three and merge](24-match-and-merge.md) | Choose a board transformation or reserve space for a future order | Legal swaps, cascade order, ingredient mass and dead boards |
| [Collection RPGs and gacha](25-collection-rpg.md) | Assemble a useful cast and work toward a chosen character | Free roster coverage, duplicate pressure and an exact guarantee |
| [Auto battlers](26-auto-battler.md) | Pivot a draft, manage interest and position a team | Shared-pool reservation, pressure and explainable target selection |
| [MMOs and service RPGs](27-mmo-service-rpg.md) | Join a lasting community and return to a changed district | Role capacity, persistence, supply, operations and catch-up |
| [Fighting games](28-fighting-games.md) | Read an opponent, control distance and punish a commitment | Exact frame, range and recovery windows, training and rollback |
| [Stealth and immersive simulation](29-stealth-and-immersive-sim.md) | Predict an observer and combine reusable world rules | Knowledge, exposure, emergent paths and recovery |

## Combine genres deliberately

- **Head-to-head or authored enemy?** Use 28 when frame strategy between active opponents is the core. Use 01 for an authored fight and 21 for map objectives. A horror pursuit uses 16. A system of guard beliefs, investigation and recovery uses 29.
- **Puzzle, economy or service?** Choose 10 for a deduction, 24 for recurring board transformations, 25 for lasting character collection and 26 for a match-local shared draft. Use 22 for spatial travel and 27 for a persistent population. Check any purchase or randomized system against [player protection](../../game-business/references/10-ethics-and-compliance.md).
- **Action roguelite.** Make a duel understandable with fixed equipment first. Then change the reward pool and route. If defeats rise, compare the same room and build before adjusting the whole run.
- **Farming RPG.** Budget an ordinary day, then fit the relationship scene and quest conditions. A clock that runs through slow reading can penalize engagement with the story.
- **Deckbuilding tactics.** Check an opening hand against reachable positions, then check placement if a key card never arrives. Guard against two independent sources of random failure removing all meaningful actions.
- **Cooperative automation.** Make a solo production chain easy to debug. Add shared edit permissions and simultaneous placement. Preserve ownership and correct accounting on disconnect.
- **Horror adventure.** Preserve uncertainty about the threat while making evidence, navigation and recovery understandable. Tension should leave enough attention to form a hypothesis.
- **Open-world survival.** Use the travel time and weather budget together, then test a return from the least prepared legal state. A larger map changes the survival model.

For an unlisted genre, describe the repeated decision, identify the constrained resource, determine how failure teaches, and select the nearest mechanic-level playbook. Document where it stops applying. Use [the core-loop sheet](../templates/core-loop.md), [design review](../checklists/design-review.md) and [playtesting](../references/14-playtesting.md) for the rest. The commercial fit sections describe alternatives to investigate. Verify actual market and platform constraints before committing.

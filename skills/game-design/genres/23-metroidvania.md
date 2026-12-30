# Metroidvania and connected ability gates

A new move changes the player's reading of an old place. For an action-led game, pair this map with [combat](01-action-combat.md) and the [platformer movement envelope](02-platformer.md). Deliver a directed route, its state changes, the repeated landmark, and at least one place where using the move remains a choice.

## Build a memory, a tool and a payoff

1. Show the blocked route from a safe approach. Pin one distinctive landmark on each side. Establish a visual grammar for the affordance, such as a row of hooks separated by a short gap. Let the player inspect it without losing health. A decorative locked door with the same shape teaches the wrong rule.
2. Put the tool on an accessible branch. Before handing it over, give one low-cost example of the problem it solves. Let the first use take place on an obstacle with a forgiving landing and no live threat. Accept discovery before a tutorial prompt.
3. Rejoin familiar space from a different height or side. Give the player a short sightline to the old obstacle and a much shorter route back. Make the payoff visible before asking for another detour. Mark the map with the remembered shape, then change its state once used.
4. Test transfer where the move is allowed and useful without a prompt. A grapple can yank a loose shield, shorten a risky crossing or save a bad jump. Give it a real cost in combat, such as a brief commitment against an anchored target. Preserve a slower, reliable option in the transfer test. Record compulsory traversals separately.
5. After several tools, combine two familiar decisions. The last fight can ask whether to go under a sweep or take the high anchor while the floor is unsafe. Avoid introducing an unexplained exception during the payoff. Reset the fight nearby with earlier gains intact.

## Model the map

Use the [route checker](../scripts/route_audit.py) on the [six-room example](../examples/canal.json). From the game-design folder run the command below.

```sh
python scripts/route_audit.py examples/canal.json
```

The shortest walk crosses six edges. Start at the quay, take grip from the pump, return to the quay, cross to the lock, get wind in the loft, return to the lock and reach the beacon. The wind also opens an optional cove by the quay. A returning player can recognize the old hook there and decide whether the extra trip is worth it. The graph contains 10 reachable combinations of room, permanent flags and latest checkpoint. The same location before and after a tool pickup is two different states.

| Field | Meaning |
|---|---|
| rooms, start, goal | Distinct room IDs, an entry and a terminal room. Each ID uses letters, digits, underscores, dots or hyphens and starts with a letter or digit. Use short IDs of up to 64 characters. |
| edges | Each transition has from and to. An optional needs list requires every named flag. An optional gives list adds permanent flags on success. Set both to true for a symmetric transition with no grant. Use two edges when directions differ. |
| initial, must_have | Optional starting flags and the flags that every arrival at the goal must hold. Model a defeated boss with a named flag on the victory edge. Keep victory distinct from walking into the arena. |
| checkpoints | Optional rooms that save automatically on entry. Start always saves. Reload retains every flag and returns to the latest checkpoint. Use this model only if the build shares that rule. |
| side_rooms | Optional rooms to exclude together when checking for a direct walk. The checker still requires each to be reachable on foot and escapable. |

Enumerate forward states and then traverse incoming edges from valid endings twice, first with walking edges and then including reloads. The report separates states that require a reload, states that cannot finish even with reloads, goal arrivals missing required flags and rooms unreachable on foot. Read the included witness in order. A bad ending can appear in more than one finding. Shortest paths minimize transitions rather than time. An invalid goal can appear on a shortest path, so inspect the findings before trusting it.

A zero exit status means every modeled check passed. Status 1 returns a failing report. Status 2 indicates invalid input or a limit, including over 50,000 states or 500,000 transitions. Split a large map at checkpoint boundaries and test every legal entry inventory. Do not report a partial pass.

## Break the design deliberately

- Remove the cove return. The side trip now relies on a reload. Save inside the cove and the defect can become permanent. Repair the path and load the affected save before accepting a fix.
- Put the only source of grip behind a grip check. The tool becomes unobtainable. Granting it in a debug save would hide the issue.
- Add an unrestricted shortcut from the quay to the beacon. The player may finish without the two moves. Decide explicitly whether such a route is a supported sequence break.
- Run through the geometry in both directions at the slowest and fastest supported speeds. Test saves just before and after the reward, falling during a transition, alternate routes and a restart after the boss. Optional running jumps, temporary keys, timed doors, external saves and movement precision require separate tests. The graph only checks the supplied permanent-state rules.

## Reasons to return and commercial fit

A clean stopping point can show one unclaimed landmark and preserve the player's latest intention. Make the main ending complete without every secret. An optional rematch can test a different use of the earned abilities. Premium suits a finite authored map. An F2P adaptation needs an independently sustainable reason to revisit and clear ownership of released content. Keep movement, safe retries and required paths available without a recurring payment or daily penalty. Use the [short demo evaluation](../../game-business/templates/demo-observation.md) before promising long-term engagement.

## Sources and limits

Original example and state model. See the working references in [level design](../references/08-level-design.md), [motivation](../references/01-fun-and-motivation.md) and [playtesting](../references/14-playtesting.md). [All genres](_index.md).

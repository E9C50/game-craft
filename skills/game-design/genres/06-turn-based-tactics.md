# Turn-based tactics and tactical RPGs

Start with a decision a player can make from the board alone. Show where danger will resolve and what can still change before the turn ends. Deliver a turn order, action budget, threat overlay rules and one small encounter that supports two approaches.

## Build one meaningful turn

1. Define initiative as alternating actors, whole sides or simultaneous orders. Resolve ties, newly spawned units, interrupted actions, forced movement, end-of-turn damage and delayed objectives. Preview the order the game will actually apply.
2. Price movement, attack, protection, support and waiting in compatible units. Include free reactions and summons when counting actions. A three-unit team gaining a fourth fully acting ally earns roughly a third more actions before considering synergies. A stun that deletes the most valuable opposing turn can outweigh its listed damage.
3. Place objectives that reward different positions. A convoy must cross a bridge before a flood. One route holds the choke while another spends actions opening a diversion. Telegraph reinforcements and their first legal action. Avoid an unknown instant attack behind a committed player.
4. Let the preview expose range, line of sight, expected order, likely damage, status and any uncertain branch. Allow inspection and undo before revealing hidden information or consuming a random outcome. Explain exactly when commitment occurs.

## Compare reliability with expected damage

An accurate attack has a 90% chance to deal 6, for 5.4 expected damage. A heavy attack has a 60% chance to deal 10, for 6 expected damage. Against an enemy with 6 HP that must be removed now, the accurate attack has 90% kill probability versus 60%. Against 9 HP only the heavy attack can kill unaided. A second action or an armor threshold changes the comparison. Display actual hit chance and consequences. Do not replace a probabilistic result with a guaranteed-looking preview.

One sample party has three units with two actions each. Reaching a lever costs a total of four actions, and interacting costs one. A six-action pool appears sufficient. If only one unit can operate it and no one can transfer actions, five actions on one unit are impossible in a single turn. Test reachability per actor, path occupancy, reserve costs and initiative, then trace the opponent's best response.

## Pacing and stress tests

Teach a single enemy intent, vary terrain, then combine a timed objective with a familiar attack. Check idle waiting, defensive stalling, first-turn elimination, chain stuns, occupation of a required tile, low-roll recovery, save/reload and the consequences of losing a specialist. If play slows, measure inspection and animation time separately from genuine thinking. Offer clear fast-forward, battle history and a way to pause between turns.

**Return and commercial fit.** Reward replay with distinct squads, optional challenges and understandable alternate routes. Premium suits handcrafted campaigns and complete rulesets. Competitive F2P requires fair roster access, readable skins and matchmaking capacity. Avoid paid action advantages or selling retries immediately after a bad roll.

## Value the next action, including its alternatives

Reuse the two attacks against a nine-point target. With two independent accurate attacks both must hit, producing a 0.9 × 0.9 = 81% removal chance. With two heavy attacks at least one must hit, giving `1 - 0.4² = 84%`. The difference is three percentage points under these assumptions. If a successful first heavy attack leaves the second action free to pull a lever, the heavy option also has a 60% chance to save that action. If missing the first attack immediately triggers a damaging reaction, the lower miss rate of the accurate move may be more valuable. Compare the resulting states and expected actions spent, not only damage.

Add an ally whose guaranteed three-point finishing ability consumes one shared charge. An accurate hit plus that ability reaches nine with 90% probability if the ally can act. Check whether initiative places the enemy between those actions and whether the charge is needed to prevent a later loss. A displayed 90% plan can be impossible if the ally cannot see the target after the first attack moves it.

### Draw a per-unit route through the turn

For the convoy, give the specialist two actions and make three moves necessary to reach the switch plus one action to operate it. Without action transfer, two turns are the minimum if the path remains open. Put an opposing response between turns and record which cells become unsafe. An ally who can open a passage that saves one move brings the travel requirement to two moves. The switch still costs a third action, so the objective remains impossible in one turn. A second saved move, prepositioning, ranged interaction or an explicit extra action changes that boundary.

Compare these solutions against the intended lesson. If positioning should matter, keep the route and grant an earlier planning turn. If cooperation is the objective, give a partner an understandable way to transfer tempo. If the level is testing recognition of the switch, do not demand a narrow turn-one puzzle before players can inspect it.

### Retest information and replay value

Record a complete turn before and after each change. Compare legal destinations, enemy intent, cover transitions, reaction range, action order and the next objective deadline. Replay a move near a corner, a blocked destination, a unit removed from the queue and a save between actions. Verify that preview and execution use the same rule for cover and that undo cannot silently consume resources or repeatedly reveal hidden outcomes.

For a second mission, change the objective from keeping the bridge clear to crossing with one fragile unit. Reuse the board and ask whether a different formation becomes attractive. Offer a premium puzzle series or transparent optional F2P presentation while keeping accurate previews, necessary action types and practice available. Measure time spent making consequential decisions separately from animation, menu navigation and unavoidable enemy turns.

## Working references

Use [numbers and balance](../references/05-numbers-and-balance.md), [level design](../references/08-level-design.md) and [UI art](../../game-art/references/09-ui-art.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

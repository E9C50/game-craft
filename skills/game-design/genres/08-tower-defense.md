# Tower defense

The player should understand why an enemy leaked and how a different investment could stop it. Deliver a path map, tower and wave table, targeting rules, economy schedule and at least one counterexample to the obvious build.

## Build from one lane

Mark entry, exit, travel distance through each tower's actual footprint, line-of-sight breaks, build pads and branch points. Define targeting priority, retarget delay, projectile speed, damage at contact, overkill, status stacking and when income is granted. For free placement test every build action for a legal path or define what happens to a blockage. Never silently route enemies through a wall the player just bought.

**Example.** A runner moves at 2 tiles/s through 8 tiles of clear coverage, giving 4 s of exposure. A tower first hits after 0.4 s and repeats every 0.8 s. With exit excluded, hits at 0.4, 1.2, 2.0, 2.8 and 3.6 give five possible hits, or 50 damage at 10 each. A 25% movement slowdown makes the speed 1.5 tiles/s and exposure about 5.33 s, permitting seven ideal hits through 5.2 s. The support tower adds 20 potential damage here before considering other enemies. Never count a projectile arriving after the exit unless the rules actually allow it.

## Construct waves that teach

1. Show an unarmored group with enough recovery room to learn the footprint. Let the player inspect tower range, coverage and the next incoming trait before commitment.
2. Send a runner through a previously successful layout, then stagger a durable unit that absorbs first-target fire. Provide an opportunity to change priority, add a second angle or reposition. Check whether the player has the currency **before** this solution is needed.
3. Pair a familiar resistance with a second route. Preview both. Vary spacing as well as total HP. A stream of separated units wastes splash, while a dense group can overwhelm slow single-target fire. Test the weakest viable opening and an experienced build.
4. After a leak, show the path, enemy type, remaining health and last coverage gap. Offer a checkpoint, a visible resale policy or an affordable pivot. If kills fund all future towers, one early leak can produce a losing spiral.

## Verify the build space

Compare spam of the cheapest tower, one fully upgraded carry, a support combination and a mixed layout at equal cost. Record damage wasted to overkill, hits in transit, time idle without a target, leaks and banked currency. Replay at normal and accelerated speeds. Large time steps must not skip targeting, a spawn or the exit check. Keep route readability and targeting choices clear beneath projectiles.

**Return and model.** Premium supports a finite map campaign, medals and alternate constraints. F2P can sustain curated maps or cosmetic expression with a complete free defense set. Avoid selling the only counter to a wave or charging to undo an unreadable placement.

## Working references

Use [combat timing](../references/05-numbers-and-balance.md), [supply and recovery](../references/06-economy-design.md) and [VFX](../../game-art/references/08-vfx.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

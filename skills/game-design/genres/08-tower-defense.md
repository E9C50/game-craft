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

## Measure the queue of targets, not only one runner

A single tower with the sample timing faces two 30 HP runners arriving 0.8 seconds apart. The first exits at 4.0 s and the second at 4.8 s. At ten damage per hit, each requires three hits. Under an immediate retarget rule, the first absorbs hits at 0.4, 1.2 and 2.0. The next can be hit at 2.8, 3.6 and 4.4. Both are cleared under ideal conditions. A 0.5 s retarget delay added to the existing schedule moves the second target's hits to 3.3, 4.1 and 4.9. The last is late. Raising total damage per second on a spreadsheet does not explain the original leak.

Change only the priority. Let an armored carrier enter before the second runner. A nearest-first rule, furthest-progress rule and lowest-health rule can now produce different outcomes. Show the active priority in the tower inspection panel. In a replay, identify each reservation, launch, expected arrival, actual contact and target loss. Two towers may each commit a projectile to an enemy that needs only one. Decide whether overkill is an intentional positioning problem or whether coordinated targeting should avoid it.

### Price coverage, slowing and resale

Compare an upgrade that adds two damage to each of five hits with a slowdown that creates two additional ten-damage contacts in the original lane. The upgrade adds ten potential damage. The slowdown adds twenty for that one attacker and can affect other towers too. Short coverage, immunity, stacking rules and a lower bound on movement speed can reverse the answer. Count only contacts that arrive before exit. Test a second slow source and inspect the displayed final speed. A permanent lock can remove the timing problem entirely.

Suppose a player spends 60 coins on the wrong first lane and retains 15. Selling returns 70% of the original cost, or 42, leaving 57. A replacement costing 60 remains unaffordable by three coins. If the only income requires killing the next wave, the resale button promises a recovery the player cannot use. Try a first-placement preview, one reversible planning stage, reliable wave income or a cheaper baseline defense. Test the least favorable legal opening with no optional booster.

### Give the map a second interpretation

After the standard clear, introduce a disclosed variation such as a reversed direction, an unusual spawn interval or a limited footprint. Compare whether the player changes coverage, allocation or target priorities. Keep one unchanged wave as a control. A variant that only raises health until an upgrade is mandatory adds time without a new planning decision.

For premium, offer an authored challenge with a clear solution space and practice. For F2P, distinguish voluntary puzzle replay from repetitive attempts caused by missing roster access. Measure first informative leak, successful pivot, wave reached without a purchase and retries from a sensible checkpoint. A cosmetic projectile should retain the apparent arrival, range and target feedback of the original.

If two lanes share a tower, verify the target switch at their intersection and the fallback when one lane empties unexpectedly.

## Working references

Use [combat timing](../references/05-numbers-and-balance.md), [supply and recovery](../references/06-economy-design.md) and [VFX](../../game-art/references/08-vfx.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

# Auto battlers and shared-pool drafting

Use when players make short planning decisions, observe an automatic battle, infer why it went that way and adapt the next plan. The central skill is changing course with limited money, space, information and time. Keep the shop and combat readable enough that defeat points toward a decision. For deck composition see [deckbuilders](09-deckbuilder.md). For long-term roster ownership see [collection RPGs](25-collection-rpg.md).

## Make one round explainable

Start with a four-seat paper lobby, six unit identities, two rows of combat positions, three active slots and two bench slots per player. Use a visible shared inventory and a small deterministic combat rule. Unit identity controls movement, durability, range, targeting and one understandable ability. Let a player buy, sell, lock, rearrange and finish early. State how many shop slots refresh and when gold and new units appear. Do not start by designing dozens of synergies.

| Phase | Decision | Resolve explicitly |
|---|---|---|
| Income | Save, spend or prepare a level change | Base income, cap, interest snapshot and order of payment |
| Shop | Buy a pair, hold flexible options or refresh | Shared availability, reserved copies, return of rejected offers and tie order |
| Placement | Protect a slow ranged unit or intercept a flanking threat | Legal cells, occupied-space swap, facing, position lock and deadline |
| Battle | Observe target choice and a counter | Tie breaks, simultaneous events, travel, target loss and timeout |
| Settlement | Interpret damage and choose whether to pivot | Surviving threats, opponent schedule, elimination and inventory return |

A test lobby should include a pressure team that reaches the back row, a guarded ranged team and a durable formation that can survive the dive but loses tempo against sustained attacks. Keep all three within the same cost envelope. Compare mirrored formations, swap board side and resolve identical actions with a stable seed. If one seat wins all exact ties by iteration order, record whether that advantage is intentional and make the resolution fair and understandable.

## Calculate a shop with and without competition

Suppose a single eligible tier has 50 available copies of which ten are the desired unit. Draw five distinct physical copies without replacement for a shop. The probability of seeing at least one target is `1 - C(40,5) / C(50,5)`, about **68.94%**. Now hold the total at 50 for a controlled comparison with only five targets. The probability is about **42.34%**. With two it falls to **19.18%**. Here C counts unordered choices. These three states have equal total counts for comparison. They do not describe simply removing five copies from the first pool.

If a rival actually buys five targets from the initial state and nothing else changes, 45 copies remain, five desirable. Use `1 - C(40,5) / C(45,5)`. A tier roll before choosing an identity changes the model again. A guaranteed slot, locked offer, held copy, eliminated competitor or shared reservation can change availability between slots. Enumerate the implemented order. A constant per-slot percentage can substantially misrepresent the last available copy.

For an audit, assign each physical copy exactly one location among reserve, displayed shop, bench, board, combined unit contents and other defined holdings. Count combined pieces by the number of original copies they contain. Three singles becoming one upgraded piece conserve three copies. Three such upgraded units combining again represent nine base copies. Decide what returns when sold, eliminated or disconnected and verify the ledger after each transition. If a special token creates a new copy, show the source explicitly.

### Put interest and pressure on the same clock

Assume interest is the whole number of tens held at round end, capped at three, and a refresh costs two. At 20 gold, one refresh leaves 18. Without other changes it reduces the next interest from two to one. The immediate two plus one missed interest makes a three-gold difference after settlement. If both routes also receive five base gold, the saver has 27 and the refresher has 24 before any purchase or victory award. At 23 gold, refreshing to 21 preserves the current interest band. The action's effective short-term cost depends on the balance.

Now compare a loss of three health this round against the value of improving the team. At four health a player can survive one such loss but not two. A later interest benefit has little value after elimination. At high health, a flexible pivot may be more valuable. Offer health, probable opponent type, pool pressure and cost clearly enough to support a decision. Avoid a deterministic answer in which saving always outruns combat loss or refreshing every round always wins.

## Diagnose battle opacity

Pause a replay at the first unexpected target choice. Show which enemy was reachable, which target had priority, whether another unit obstructed movement and what happened when the first target left range. Distinguish the first meaningful difference from the final damage total. Compare swapping two cells, changing one item and adding one synergy separately. If an effect triggers before a player can see its source, simplify the cue or provide a short readable recap.

Test a crowded board with two units claiming one tile, simultaneous lethal damage, a healer with no valid target, a battle that reaches the time limit and an odd number of survivors. Define whether an opponent copy is a snapshot or affects another living board. Test repeated opponents, bye fairness, early exit and reintegration after disconnection. A planning deadline should allow supported input and accessible inspection. Provide practice without live pressure.

## Return and commercial fit

Vary drafting incentives, position puzzles and optional challenges. Track first meaningful pivot, useful decisions before elimination, wait after defeat, frequency of uncontested dominant teams, placement by seat, contested-resource outcomes and whether players can explain the loss. Balance by context. A composition with a rare expensive requirement and a high win rate when complete may still have poor results from the time someone commits to it.

**Premium** can support individual campaigns, asynchronous puzzles or a stable local ruleset. **F2P** can support a shared competitive pool with cosmetic arenas and optional presentation choices. Keep units, shop odds, available planning time, scouting information, practice and legibility independent of spending. A cosmetic effect that obscures a target or movement path needs a standard clear alternative.

Use the [remaining-pool calculation](../templates/balance-sheet.md#check-the-time-to-a-reward-and-the-actual-remaining-pool) to compare the actual removal with the fixed-size control. Holding five targets removes five physical copies. The chance becomes **46.14%**. Include held non-targets too when the opponent buys a mixed group.

## Working references

Use [economy and feedback](../references/06-economy-design.md), [multiplayer](../references/12-multiplayer-and-social.md), [balance](../references/05-numbers-and-balance.md) and [live operations](../../game-business/references/04-live-ops.md). Rules and numbers are original examples. [All genres](_index.md).

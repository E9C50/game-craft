# Action combat and fighting

For a brawler, boss duel, action RPG or head-to-head fighter, the promise is that a good read becomes a satisfying response and a mistake teaches the next one. Deliver an exchange table, one opponent with distinct tells and a replayable duel. Use the [RPG track](05-role-playing.md) when build choice also determines outcomes.

## Design one exchange

1. Write the neutral spacing, a threat, a response, its counter and the return to safety. Give both sides something to learn before contact. A defender who can indefinitely hold the best response has no reason to read the opponent.
2. Divide each action into acceptance, startup, active, recovery and cancellable windows. State authoritative ticks, protected frames, facing lock, displacement, valid targets, resource cost and which action wins a tie. A visual weapon trail should not imply lingering damage after the hit volume ends.
3. Couple speed, range and commitment. A short fast jab controls close space. A long thrust punishes approach but exposes recovery. A guard absorbs one pressure line and must give ground or face a clear counter. Make whiffing expensive enough to matter without leaving the player watching an unresponsive avatar.

## Worked punish window

Assume 60 simulation ticks/s. A blocked heavy strike leaves its attacker unable to act for 24 ticks after contact. The defender is locked for 14. On a consistent timing convention the defender has 10 ticks of advantage. A counter that first hits 8 ticks after becoming actionable lands 2 ticks before attacker recovery if in range. A 12-tick move will be too late. A move landing exactly on recovery depends on tie priority. Test arc reach and pushback before concluding the faster counter is guaranteed.

For an enemy duel, introduce that long recovery alone, then pair it with a quick feint distinguishable **before** commitment. For a fighter, add a training view showing when actions become legal, record input attempts and test opposing sides. Check corner pressure, escape after a knockdown, repeated stuns, invulnerable loops, simultaneous knockouts and whether latency or buffering changes a punish. For group action, limit simultaneous off-camera commitments and reserve enough screen space to identify each threat.

For a single active window, compare the move poses and buffered reply with the [motion checker](../../game-art/references/details/code-pixel-motion.md). Verify actual reach and interruption separately.

## Diagnose and verify

- “My dodge failed.” Compare input receipt, acceptance, protection, actual intersection, animation and time lost to recovery. A missed cue needs a visual fix. A discarded valid input needs a control fix.
- “One combo solves it.” Try a spacing change, breakable rhythm or encounter requiring a different tool. Test the weakest viable loadout. Giving every enemy more health may simply repeat the same combo.
- “Hits feel light.” Inspect contact pose, travel spacing, interruption, material response and audio onset separately. Protect the next input and allow reduced shake and flash.

Observe the first duel, a changed arena and a rematch. Track whether the player recognizes the threat, attempts a counter and improves under a new spacing. Record who had agency while losing. Check veteran tactics separately from newcomer comprehension.

## Return and commercial fit

Offer mastery challenges, alternate weapons with distinct commitments, rematches and short safe practice. A finite boss ladder or polished local fighter can suit premium. A live roster needs balancing and matchmaking capacity. For F2P keep counters, practice and readable core silhouettes available without payment. A skin that hides startup or changes apparent range can break fairness even with identical data.

## Working references

Use [game feel](../references/07-game-feel.md), [combat arithmetic](../references/05-numbers-and-balance.md) and [animation timing](../../game-art/references/07-animation.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

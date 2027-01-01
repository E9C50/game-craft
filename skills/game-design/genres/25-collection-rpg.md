# Collection RPGs and gacha systems

Use when the draw is assembling a cast, finding useful combinations, learning a roster and becoming attached to characters. Start with a team puzzle that works with a known free roster. If the game lacks a useful reason to switch characters, a larger pool will generate inventory rather than strategy. For character building and quest branches see [RPGs](05-role-playing.md). For a competitive shop draft within one match see [auto battlers](26-auto-battler.md).

## Prove each role without a draw

Make a three-person crew that must ferry a fragile beacon across a storm channel. Give all players access to a navigator who forecasts current, a mechanic who restores one damaged part, a shield bearer who prevents the next impact and a runner who can reposition the beacon. The crew has three slots. The first crossing rewards prevention. The next has a fork where advance knowledge can avoid a fight. The final crossing changes which position is exposed. Show intent before team selection and provide a reversible practice encounter.

| Decision | Evidence of value | Failure to test |
|---|---|---|
| Choose a crew | A visible difference in route, timing or protection | The highest rarity is best in every slot |
| Invest in a role | A new ability changes how a known problem can be solved | All progression multiplies health against identical enemies |
| Recruit another character | A sidegrade introduces a different order of actions or relationship | A paid recruit is the only counter to a required encounter |
| Return to an earlier place | A crew member notices a route or scene worth revisiting | A daily chore resets access to an already earned benefit |

Compare two teams with the same investment budget. Give one a way to preserve hull integrity with a preemptive shield, the other a recovery after damage. If a storm hit deals 8 to an unprotected 6-point hull, recovery after sinking has no value. First fix the encounter preview, allow mitigation, let the mechanic reinforce earlier or design a different pressure pattern. Increasing healing from 8 to 12 would leave the original lethal threshold intact. Test a route with only guaranteed characters and the least favorable legal investment distribution.

## Use a transparent earned path

A candidate system gives one freely earned recruitment voucher for each distinct story contract, allows ordinary repeatable alternatives and lets the player select a desired crew member after a defined amount of progress. Provide a visible target, progress, what consumes a voucher and whether changing targets preserves accumulated progress. A deterministic choice supports planning and provides a comparison for any existing random mechanism. Never advertise an exact target when the guarantee actually covers only a rarity class.

For an **illustrative free, non-transferable** random route, let the selected character arrive independently with probability 0.1 on eligible attempts one through nine, conditional on still missing. Attempt ten grants the selected target for certain if needed. The number T of attempts to the first target has:

- `P(T <= k) = 1 - 0.9^k` for k from 1 through 9.
- `P(T = 10) = 0.9^9`, about 38.74%. The tenth eligible attempt is included in the guarantee.
- `E(T) = 1 + 0.9 + ... + 0.9^9`, about 6.513 attempts. The median is seven attempts because the cumulative chance crosses half between six and seven. The 90th percentile is ten.

If a contract grants one eligible attempt and a player completes two per session, the worst case takes five such sessions under this example. Five sessions need not mean five consecutive days. Do not divide the mean by two and call it the exact expected number of sessions. With whole sessions the expectation is `1 + 0.9^2 + 0.9^4 + 0.9^6 + 0.9^8`, about 3.428. Check the cadence against real contract lengths and the ability to stop. Test a permanent earned selection as an alternative to the draw entirely.

## Test the guarantee as a sequence

Record the pool revision, eligible roster, selected target, starting miss count, grant, ending miss count, duplicate conversion, receipt identity and restore behavior. Define which actions are eligible, whether success resets the counter, what happens after changing the selection, how a pool change is communicated and whether earned progress persists. Process a multi-draw one result at a time. A grant in the middle can change every later conditional probability.

1. Start with eight misses. A miss on the next attempt brings the counter to nine and leaves one guaranteed action. Reconnect now. The restored counter and visible UI must agree.
2. If a result at nine awards a different high-rarity character, a **target-specific** guarantee must remain unsatisfied. If the target itself arrives early, record that fact and follow the displayed reset rule.
3. Submit an authorized test result twice or replay the reward screen. The grant, duplicate conversion and progress change should each occur once. A canceled result should leave the published starting state intact.
4. Change the catalog while the player is away. Check whether an unavailable selection has a fair, announced remedy that preserves earned value. Test a player who already owns every item. Do not issue a worthless paid promise.

A duplicate can become a cosmetic variation, a predictable resource or a choice among previously explained rewards. Compute the cost of a usable team at zero duplicates and maximum upgrades. Required repeated copies of one scarce unit can undo every protection supplied by a first-copy guarantee. Do not assume independent constant probabilities under changing rates, pool removal, multiple guarantees or exchange systems. Enumerate reachable states and check the actual distribution.

## Retention and commercial fit

Let attention accrue to a character's story, mastery route and varied team challenges. Preserve earned choices and give a returning player a summary of what the crew can now do. Track use of guaranteed units, role diversity, completion with the free roster, time to one chosen target, duplicate frustration and voluntary return after finishing a goal. A user who disappears after completing a finite story may be satisfied.

**Premium** can unlock the entire cast through play or clearly priced expansions with known contents. **F2P** can sell transparent fixed cosmetics or additional authored stories while protecting core counters and a practical unpressured route. Do not target minors or vulnerability with paid randomness. A paid, convertible or tradable path needs separate current storefront, audience and regional review, clear actual costs, age-appropriate protections and a reliable remedy. The arithmetic above describes a free exercise only. See [commercial review](../../game-business/references/10-ethics-and-compliance.md).

Use the [whole-session calculation](../templates/balance-sheet.md#check-the-time-to-a-reward-and-the-actual-remaining-pool) to reproduce the distribution, then restore at eight prior misses. The remaining target takes one session with two available contracts, even though the number of contracts can differ.

## Working references

Use [probability and thresholds](../references/05-numbers-and-balance.md), [resource flow](../references/06-economy-design.md) and [voluntary return](../references/11-retention-and-long-term-engagement.md). The ferry, crew and illustrative guarantee are original. [All genres](_index.md).

# Core loops and mechanics

A useful loop shows what the player can perceive, choose and change, and why the changed state calls for another decision. Use this guide to turn a genre pitch into a playable rule set, reduce feature sprawl, or debug one move that solves everything. Deliver a [loop sheet](../templates/core-loop.md), state rules, a trace of representative turns and a test that could disprove the design.

## Find the decision inside the verb

“Explore, fight, loot, upgrade” names activities. It leaves out what makes the next encounter different. Pick a concrete situation. Freeze just before commitment. Write what the player knows, can influence and knowingly gives up. Ask which piece of feedback will let them plan better next time.

| Timescale | Question | Example from a salvage skiff | What crosses the boundary |
|---|---|---|---|
| Moment | What demands attention now? | Spend a pulse to reveal a wreck or keep the charge to clear debris | Remaining charge and a revealed route |
| Outing | What makes stopping a real option? | Bank cargo at the quay or risk one more search before high tide | Secured parts and a story about the route |
| Across outings | How does tomorrow's decision change? | Fit a wide sonar or a stronger winch to the same socket | Different information or recovery options, with no automatic winner |

The timescales are optional. A puzzle with a single satisfying answer may need a discovery arc and an ending. A sandbox may need expressive goals and reversible experimentation. Add persistent progression only when it improves repeat play. If an upgrade removes the only constraint, it can destroy the decision it was meant to reward.

## Specify the smallest executable rule

Separate the operational rule the player learns, the formal rule that decides outcomes and the social convention that makes play possible. “Crew members share fuel” needs answers for last-unit contention and disconnected players. A social promise alone cannot settle simultaneous actions.

1. **State.** List stocks, positions, clocks, flags, ownership and bounds. Use units. Keep hidden and observable information separate. State what is saved, reset or lost.
2. **Legal actions.** Give preconditions and cancellation windows. Indicate how the player learns an action is unavailable without paying a cost.
3. **Resolution.** Specify order for costs, movement, effects, random draws and end checks. Write down ties, thresholds and idempotency, meaning that retrying one event cannot pay twice.
4. **Feedback.** Identify the immediate acknowledgement and the later consequence. Make rare failures explainable. A cause can remain mysterious in fiction while its practical risk is visible.
5. **Next decision.** Show the new viable actions. If every outcome returns an identical state plus points, specify what the points enable or why score mastery alone is satisfying.

### Executable paper example

The skiff starts away from home with 5 beats of safe tide, 2 battery units, 0 cargo and a hold of 2. The visible shoal has two search sites. One is rich, one is empty, assigned before play. The player knows this distribution. The route home costs 2 beats, reduced to 1 with one charge. All actions are discrete. No action may overspend. At exactly zero beats resolve return before testing stranding.

| Action | Preconditions | Cost | Effect |
|---|---|---|---|
| Scan | An unknown site, battery ≥ 1 | 1 beat and 1 battery | Reveal the contents of both sites without consuming them |
| Search | Unsearched site, hold has space | 2 beats | Mark site spent, gain 2 cargo if rich, otherwise 0. Reveal the other site by elimination |
| Return | Can pay chosen route | 2 beats, or 1 beat and 1 battery | Bank current cargo once and end |
| Abandon | Away | None | End with no banked cargo and immediately offer a new outing |

**Trace.** Scan → search rich → normal return consumes 1 + 2 + 2 = 5 beats. It always banks 2. Blind search → empty → search rich → boosted return also consumes 2 + 2 + 1 = 5 beats and always banks 2. The first version sounds risky while making the outcome equivalent. A player can ignore the information system. Adding 12 site skins would hide the problem briefly.

**Revision.** For a high-tide variant start with 4 beats and 1 battery. Permit a quick, certain shore haul for 1 cargo costing 2 beats, exclusive with site searches. Blind search followed by a normal return now yields 0 or 2 equally often. A shore haul then return always banks 1. Both average 1, but the safer choice meets a one-part repair target, while only the risky choice can meet a two-part target in one trip. A scan in this variant would strand a player who then searches. Disable it with a visible explanation, or move the scan choice to a **different** variant where knowing the site matters. Do not sell a useless action as depth.

**A variant where scan matters.** Give 5 beats, 1 battery and a second optional objective for returning with the battery intact. Scan guarantees a rich find with no spare battery. Searching blind may preserve the battery, and a miss forces a boosted return after the second search. Show both objectives before departure. Let the player decide how much the extra objective matters. Check every trace again after changing a cost.

## Test choice quality

| Symptom | Probe | Repair |
|---|---|---|
| One option wins everywhere | Compare outcomes for at least two states and two player goals | Add an opportunity cost, change timing or remove the redundant option |
| Players pick randomly | Ask for a prediction before revealing the result in a dedicated comprehension trial | Reveal a useful signal or reduce hidden dependencies |
| Everyone computes a fixed answer | Perturb one visible constraint and see whether the best action switches | Change the state distribution or reward a different kind of skill |
| Players understand yet delay | Measure information search and reversibility | Improve comparison, preview a consequence or let them undo a low-stakes choice |
| A choice feels cosmetic | Follow the changed variable to a future action or expressive outcome | Carry it forward, acknowledge expression honestly, or simplify |
| Optimal play feels like work | Give a tester permission to optimize and watch repetition | Limit the loop, automate mastered chores, or make the enjoyable action productive |

An equal pick rate is weak evidence. Half the audience may choose a clearly dominant move while half never learns it exists. Compare state-conditioned choices, outcomes, explanations and novice-to-expert change. A fully solved puzzle can be an excellent authored discovery once.

## Mix authored progression and emergence

Use **authored progression** for a reveal, dependency or carefully staged teaching moment. Use **emergence** when simple interacting rules should produce varied outcomes. Combine them by teaching the ingredients separately and then arranging a space where multiple interactions succeed.

- Make an interaction matrix. Put verbs down the rows, object states across the columns. Mark expected change, forbidden behavior and a deliberate surprise. Example: a gust moves loose sails, turns a mill and clears steam. A bolted sail stays put and signals why.
- Trace reinforcing and balancing loops with signs and delays. Winning grants more range → more safe wins → more range is reinforcing. Extra cargo increases drag → fewer safe searches is balancing. A delayed response can overshoot, produce oscillations or punish the next player unfairly.
- Try repeated actions, hoarding, waiting, resource-free cycles, map exits and load/retry. Record a reproducible state. A surprising tactic is worth keeping if it has a readable cost, does not erase other viable choices and cannot corrupt progress.
- For generated content, vary layouts by what players must decide. Test extremes, unreachable objectives, missing keys, forced damage, resets and the ability to recover from a poor start. A generator needs a fallback when validation fails.

## Handoff checks

- [ ] A second person can resolve one normal turn, a tie, a failure and a restart using the spec alone.
- [ ] At least two plausible priorities produce distinct decisions, or the intended one-shot solution is explicit.
- [ ] Immediate feedback and a later consequence can both be named. The player can stop without an accidental penalty.
- [ ] The prototype preserves the uncertain part. A simulated opponent may suffice for arithmetic and fail for social tension.
- [ ] Add [balance checks](05-numbers-and-balance.md), an [economy ledger](06-economy-design.md) or [multiplayer ownership](12-multiplayer-and-social.md) where the loop needs them.

## Sources

Salen and Zimmerman, *Rules of Play*, chs. 3, 6, 11–14 and 17–18 on meaningful play, rule layers, emergence, feedback and strategy. Adams and Dormans, *Game Mechanics*, chs. 1–4, 6–7 and 10–11 on interacting mechanics, feedback and progression. Sylvester, *Designing Games*, chs. 2 and 5–7 on emergence, decisions, balance and strategic opponents. Fullerton, *Game Design Workshop*, chs. 3, 5 and 7 on formal elements, systems and physical prototypes. The skiff is an original audit exercise.

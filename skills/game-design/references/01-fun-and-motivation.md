# Fun and motivation

Use when choosing a hook, diagnosing boredom, or deciding whether a proposed reward improves play. Return an **experience hypothesis**, a small playable change, and a way to tell whether the player actually felt the intended difference. “Add progression” is premature until the moment worth repeating is clear.

## Start with a particular player in a particular situation

Ask what they wanted when they chose the game, what made the first action satisfying, and what made the next try interesting. These can differ. A player may discover a building game through attractive houses, stay to solve awkward roof joints, and return to share a garden. A fatigue complaint about snapping parts will survive a new collection of roofs.

Use a sentence like “A commuter with five quiet minutes should feel clever for finding a quicker connection, then confident enough to try the next map without a hint.” Give a contrasting preference too. Someone choosing a relaxing routine may dislike the same time pressure a speedrunner seeks. Record the context, prior skill and desired intensity. Avoid using demographic traits as substitutes for behavior.

### Work backwards with MDA

Mechanics are rules, data and inputs. Dynamics are the behaviors those rules produce during play. Aesthetics here means felt experience, including tension or fellowship. Start with a desired feeling, predict a behavior and choose a rule. Then play forward to see what actually emerges. A designer can specify the rule and observe behavior. Feelings still need evidence from the player.

| Experience lens | A possible rule → behavior | Evidence to seek | Common confound |
|---|---|---|---|
| Sensation | Footfalls change by surface → players alternate surfaces for the feel | Voluntary repeats and a remembered texture | Louder audio simply wins attention |
| Fantasy | Forge tools alter which repairs are possible → players plan like a smith | They justify choices in the role's terms | Costume alone carries the role |
| Narrative | Rescuing a courier changes a later route → players anticipate consequences | They recall the cause of the changed journey | They recall a cutscene but missed their part |
| Challenge | A guard commits to a direction → players learn to bait it | A better prediction transfers to a new arena | Higher stats hid the old mistake |
| Fellowship | Two people receive different parts of a map → they exchange information | Both initiate and act on a call | One player dictates everything |
| Discovery | A distant light aligns with a hidden tunnel → players detour to check | They form a theory and test it without a marker | Wandering reflects getting lost |
| Expression | Pieces can be recombined after placement → players revise for personal taste | Different viable outcomes and reasons | Differences came from random unlocks |
| Submission or comfortable pastime | A reversible sorting routine has a clean stopping point → players settle into rhythm | They report ease and can stop comfortably | Repetitive actions are required for a reward |

Choose a leading experience and a supporting one. Name a collision. A timer may sharpen challenge while eliminating the attention needed for discovery. Offer a timed return route after a free exploration phase, then check both moments separately. The eight lenses are prompts, not a completeness score.

## Find the source of boredom

Koster's learning account is particularly useful when players predict, act, compare and revise. It is weaker as a complete account of pleasure in familiar movement, roleplay, self-expression or companionship. Use the smallest test that distinguishes competing causes.

| Observation | Competing causes | Change one thing | What changes the diagnosis |
|---|---|---|---|
| “I've done this already” before first use | Familiar surface or genuinely solved rule | Give an early situation where the obvious move has a visible trade-off | If they adapt eagerly, lead with that difference |
| Repeats a losing action without explanation | Consequence hidden, unclear input, or no working model | Freeze just before the consequence and ask for a prediction after the trial | Correct prediction plus failed execution points to controls or timing |
| Correct decisions, long gaps between them | Travel or animation overhead | Let the player skip an already understood sequence | Improvement without rule changes suggests pacing |
| Wins with one move regardless of state | Dominant action or overly uniform encounters | Change the state that should favor an alternative | If the same move still wins, examine costs and counters |
| Performs correctly and stops at a reward | Goal complete, fatigue, or only the payout mattered | Offer an optional variant with a visible new possibility and no penalty for skipping | A natural stop can be success for a finite game |
| Experts bored while newcomers feel random failure | Player models differ | Offer safe practice and a clearly signaled optional constraint | Compare learning transfer separately by experience |

A predictable action can be a restful beat. Ask whether the sequence provides recovery, expression or social time before cutting it. Removing every quiet beat can harm the next peak.

## Map motivations without assigning a permanent type

Bartle's multiplayer observations suggest two useful questions. Is the person trying to affect something or engage with it? Is their attention on other people or on the world? Achievement, discovery, social connection and competition or disruption are possible answers. These originated in multiplayer worlds. Treat them as situational hypotheses. A person who explores alone may become a teacher in a group.

- **Agency.** Can a player state an intention, act on it, and notice a consequence relevant to a later choice? Make at least one alternative credible under a different priority.
- **Competence.** What can someone do on attempt three that they could not do on attempt one? Retest on a changed layout or input. Avoid confounding learning with permanent power.
- **Belonging and expression.** Can another player recognize a contribution? Can a solo player leave a personal trace? Check for coercion, harassment and unwanted exposure before adding public comparisons.
- **Curiosity.** Show a gap small enough to reason about and a path to find the answer. A fully hidden rule permits no prediction. A complete checklist can remove the pleasure of forming one.
- **Safety and recovery.** State the stakes before commitment. Provide a way to stop, retry, or decline. High tension can coexist with a reliable exit.

## Worked change · a fogbound mail route

**Report.** “Delivering parcels feels like following a line.” Intended experience is discovery with a little responsibility. Baseline observations needed include whether players look at the terrain, predict arrival conditions and ever change their plan. Do not infer boredom from a fast run alone.

**Design.** A parcel must stay dry. A canal is short, a ridge is sheltered and longer. Before the fork a pennant and reflected ripples predict whether a gust will reach the canal. Let the first parcel be replaceable. Keep payment identical. In a second trip move the fork and reverse the wind. One visible consequence is a wet postmark that changes how the recipient handles the parcel.

**Test.** Compare the original route with the fork under equivalent travel time. Let a fresh player choose before asking what they expected. Observe whether they read the pennant, change routes on the second trip, and can describe why. If they choose the canal every time because wet mail has no effect, change the consequence. If they understand the trade but resent delay, shorten the ridge. If they prefer sightseeing, keep a no-pressure delivery route. Do not call the design successful until reactions substantiate the intended feeling.

## Acceptance and handoff

- [ ] The promise names a player, context and feeling. The test distinguishes two plausible explanations.
- [ ] The observed action and its later consequence are legible. A different choice can make sense.
- [ ] Someone can decline the reward or stop without losing unrelated progress.
- [ ] The first, repeated and mastered experiences differ intentionally. A satisfying ending is an allowed result.
- [ ] Actual observations, designer expectations and commercial metrics are labeled separately.

Write the [core loop](../templates/core-loop.md), then use [difficulty](04-difficulty-and-pacing.md), [psychology](03-player-psychology.md), [retention](11-retention-and-long-term-engagement.md) or [playtesting](14-playtesting.md) for the suspected cause.

## Sources

Hunicke, LeBlanc and Zubek, *MDA*, sections on aesthetics, dynamics and mechanics. Koster, *A Theory of Fun for Game Design*, 2nd ed., chs. 2–5 on pattern recognition and learning. Crawford, *The Art of Computer Game Design*, chs. 1–2 and 5 on interaction and motivation. Bartle, *Hearts, Clubs, Diamonds, Spades*, player interests and their changing balance in MUDs. Salen and Zimmerman, *Rules of Play*, chs. 3 and 6 on meaningful action and interactivity. Sylvester, *Designing Games*, chs. 1 and 5 on emotional interpretation and decisions. The diagnostic table and mail route are original applications.

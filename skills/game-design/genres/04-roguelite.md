# Roguelikes and roguelites

The repeatable pleasure is revising a plan under new circumstances. Define what an attempt teaches and what survives failure. Distinguish knowledge gained by the player, horizontal unlocks and permanent power. An explanation like “random rooms” leaves the strategic value of variation unanswered.

## Compose a run

- **Room decision.** Introduce one readable problem, then let the build change how it is solved. Define enemy roles, clear space, entry safety, reward position and a recovery state. A turn-based variant can trade position for time. A real-time variant also needs readable recovery windows.
- **Route decision.** At a fork reveal the reward category and a truthful hint about risk. Give a damaged build a way to recover, and a healthy build a reason to risk an elite. Remove false forks where both branches lead to identical fights and rewards.
- **Build decision.** Offer a reliable pivot plus rewards that enable interaction. A wind coil pushes a stunned target. A copper hook pulls a target over a pressure plate. Their combination creates a new route through the encounter. If every reward is a multiplier, compare whether play actually changes.
- **Run end.** Explain the cause of defeat, show the build and one discoverable alternative. Offer a fresh start, a replayable seed where appropriate and a clean exit. A later unlock can widen the possibility space without turning early rooms into taxes.

## Model and test variation

For a three-act plan with three 70-second encounters per act, two 20-second route decisions per act and a 90-second boss per act, base duration is 3 × (210 + 40 + 90) = 1,020 seconds, or 17 minutes before shops and pauses. Track the time to the first build-changing choice and time spent replaying solved rooms. Shorten repeated dead time before reducing the number of meaningful decisions.

If a draft samples three distinct rewards uniformly from ten, of which two enable the desired build, the chance of seeing at least one enabler is 1 − C(8,3)/C(10,3) = 64/120 ≈ 53.3%. After adding ten unrelated unlocks it drops to 1 − C(18,3)/C(20,3) ≈ 28.4%. This is pool dilution. Consider a source category, a visible targeting choice or one protected slot. Recompute with actual rarity weights and exclusions. A larger catalog can reduce effective diversity.

## Acceptance and model

Validate fixed seeds containing the weakest start, no early healing, reward duplicates, hard counters, unusual combinations and a disconnected route. Check path reachability, economy bounds, minimum viable damage, reroll exhaustion, save/continue and final boss entry. Compare multiple policies and distribution tails. A successful automated path establishes possibility, not enjoyment. Ask whether the player can explain one adaptation and why a second run might differ.

Premium fits a complete replayable ruleset and optional substantial expansions. F2P needs fair repeat play, support for continuing balance and a viable non-paying build. Never condition a survivable seed or the only recovery route on spending.

## Separate an interesting seed from a merely survivable seed

Make a ledger for each decision point with the entering health, guaranteed actions, offered categories, money, safe exit and possible further destinations. Keep a distinct sequence for map generation, rewards, combat and cosmetic variation if the implementation supports it. A decorative change should not accidentally determine the next reward in a reproducible test. Store the generator revision with the seed. A replay of an old number under a new generator can be a different run.

Use three comparison policies. One stays on the safest visible path, one takes every high-value risk and one pivots when a complementary tool appears. Give each only the information a player could have at that point. A solver that knows the final boss in advance can expose a theoretical solution, but it cannot demonstrate that an uninformed person had a meaningful choice. Compare completion, remaining recovery, changes in action use and the earliest moment an initially bad path became understandable.

### Count the offers that actually help

In the ten-item example, missing both enablers in one draft has probability 56/120. If three drafts independently restore the full pool each time, the chance to see at least one enabler across all three is `1 - (56/120)^3`, about 89.84%. If taken items leave the pool, if a reroll excludes the previous offer or if one reward changes future eligibility, independence fails. Advance the pool and inventory state after every choice. Measure whether a proposed protected slot creates a genuine pivot or offers the same obvious answer in every run.

For the wind coil and copper hook, build a room with one pressure plate, an immovable opponent and an optional alternate exit. The coil alone should change a useful interaction. The hook alone should do something different. The combination can open the alternate route without becoming mandatory for the base exit. Inspect a room where neither tool acts on the enemy. Let the player interact with a movable prop or clearly predict why the build needs a different plan.

### Keep progress without making the early game disposable

Draw a first-run and a tenth-run timeline to the first meaningful choice. Compare a permanent damage upgrade, a starting tool selection and an alternate starting route. The first may shorten early fights until all their decisions vanish. A starting choice can let the player practice a plan immediately while preserving the underlying test. A new route can lower repetition at a larger content cost. Keep a substantial free decision at the start of every run.

Offer a save between encounters and test restoration at a reward choice, after a purchase and during an interrupted transition. Preserve the selected seed, remaining offers and earned unlocks. For premium additions, verify that installing a new pool does not dilute the original choices unexpectedly. For a recurring F2P event, disclose its changed rule, keep a stable comparison seed where appropriate and separate voluntary new starts from mandatory attempts to recover lost progress.

## Working references

Use [core loops](../references/02-core-loops-and-mechanics.md), [economy](../references/06-economy-design.md) and [progression](../references/05-numbers-and-balance.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

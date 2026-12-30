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

## Working references

Use [core loops](../references/02-core-loops-and-mechanics.md), [economy](../references/06-economy-design.md) and [progression](../references/05-numbers-and-balance.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

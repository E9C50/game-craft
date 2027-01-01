# Stealth and immersive simulation

Use when players infer how a fictional world reacts, arrange a sequence of actions and improvise after a plan changes. A stealth route is about managing what game characters know. An immersive simulation also lets physical, social and environmental rules combine across several approaches. For fear and pursuit as the main promise see [horror](16-horror.md). For traversal density see [open worlds](22-open-world.md).

## Give the world an understandable memory

In an original floating conservatory the player must bring a sleeping light-seed to a growth chamber. Curious clockwork moths approach bright or noisy objects and wake the seed if they inspect it closely. The player can wait for a revolving leaf screen, roll a resonant fruit into a side pool, carry an opaque flower shell or take the longer root path. Waking the seed starts a different care task. It need not end the entire run.

| Moth state | What it knows | Visible behavior | Transition and recovery |
|---|---|---|---|
| Tending | Its normal route and current flower | Repeats a wing rhythm and glows softly | A qualifying stimulus starts orientation |
| Orienting | Direction of a flash or a sound | Turns its antennae and pauses | Confirm evidence, lose it or receive a more relevant signal |
| Investigating | Last supported location, approximate source and age | Moves toward that location, searching locally | New observation updates belief, a quiet interval reduces interest |
| Inspecting | A visible source close enough to identify | Opens a characteristic halo | A verified seed wakes, a fruit is nudged, an empty shell gets left alone |
| Returning | Which tending task remains unfinished | Folds the halo and turns toward the garden | Resumes route without forgetting persistent environmental changes |

Separate the world state, what each moth has observed and what the player can infer from its animation. A sound heard through the pool can give a direction without revealing the seed's identity. A moth should continue toward the last place it observed when a leaf breaks sight. If several moths share information, show what was communicated and when. A partner should not react to an event it neither perceived nor received through an established game rule.

## Calculate a readable exposure window

For a paper test, let an individual suspicion meter range from 0 to 100. While the exposed seed is visible, add 40 points per second. In deep leaf cover with no new stimulus, remove 20 points per second down to zero. Begin orientation at 20, investigation at 60 and request close inspection at 100. Use visible changes at thresholds and a defined exit threshold or quiet time to prevent rapid toggling. These are authored game values, not a model of real perception.

At 2 m/s a 4 m patch of bright tiles requires two seconds to cross. Starting at zero, the meter reaches 80, enough to trigger investigation but below inspection. Two seconds of cover reduce it to 40. A subsequent 3 m crossing takes 1.5 seconds and adds 60, reaching 100 exactly. If crossing and cover entry share the last update, a tie policy determines the result. State whether reaching the threshold at that instant triggers inspection. Test one tick on either side at the actual simulation rate.

The same route at a slower supported speed of 1.5 m/s takes about 2.67 seconds across the first patch. Continuous exposure would reach 100 after 2.5 seconds. If the slower movement is an accessibility setting or a carried-object state, decide whether the intended challenge still works. Offer an earlier shade pocket, a control over light, a shorter route or different pacing. A cosmetic grass patch that looks like cover yet does nothing is a communication failure.

## Make systemic choices compose

Define reusable properties and simple verbs. A leaf blocks light, a hollow shell reduces emitted glow, a pool carries ripples and a resonant fruit creates a temporary stimulus. Define the order of updates, source lifetime, which objects can be carried and how partial completion survives a save. Then place an unfamiliar combination in a new room. A player should be able to predict something from prior learning without receiving a solution label.

| Route | Cost and risk | Recovery | Distinct evidence |
|---|---|---|---|
| Wait for moving shade | Time and reading a repeating interval | Retreat to a known pocket | Player predicts shade arrival at a second crossing |
| Use a fruit | Spend a limited local resource | Pick up another through a short optional route | Moth investigates the sound source and finds a plausible object |
| Carry a shell | One hand occupied and slower movement | Drop it onto a safe stand | Glow response and interaction availability update together |
| Take the root path | Longer travel and a traversal problem | Reach a midpoint resting place | Route remains viable without consumables or perfect timing |
| Continue after waking | New objective and a different emotional result | Calm the seed in the growth chamber | Completion and story acknowledge the change |

Test two interactions at once. A fruit reaches the pool as the leaf closes. The sound remains relevant even when the flash disappears. A shell drops into the shade while a moth approaches its former location. The moth should investigate the last supported evidence and update only when a new signal qualifies. A player who moves the shell later must see that it can still be used. Avoid bespoke exceptions for every combination. When a combination defeats the intended challenge, decide whether it rewards an understandable insight or removes all future decisions at no cost.

### Retest the entire state after interruption

Save while a moth is orienting, while the fruit is in flight and while the seed is waking. Reload into the same room, then approach from another entrance. Check object position, available resources, current task, stimulus lifetime, remaining cooldown, visible state and any committed reward. A remembered location should not turn into exact knowledge of a hidden item on reload. A finished care task should not reward twice. Test all useful items spent, the easiest legal route, the least readable weather and a player choosing to continue after a mistake.

## Retention and commercial fit

Reward alternative discoveries, creative combinations, understandable recovery and a second route with a different constraint. Record which rule players learned, where plans failed and whether they improvised or immediately reloaded. A perfect unseen run is one possible goal. Do not make it the only meaningful outcome if the design promises recovery.

For **premium**, a small set of dense spaces can support optional mastery routes and self-directed challenges. For **F2P**, sell transparent cosmetic variations or optional authored spaces. Keep information, usable tools, recovery and core paths available without purchase. Avoid selling awareness suppression or charging to reverse a misunderstood rule.

## Working references

See [systems](../references/02-core-loops-and-mechanics.md), [level planning](../references/08-level-design.md), [readability](../../game-art/references/04-gameplay-readability.md) and [sound](../../game-art/references/13-audio.md). The conservatory and its perception arithmetic are fictional design exercises. [All genres](_index.md).

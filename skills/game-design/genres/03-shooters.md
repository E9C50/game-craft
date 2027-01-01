# First-person and third-person shooters

A shooter lives in the relationship between aiming, movement, exposure and feedback. Specify the expected engagement distance, a firing model, one readable encounter and a target-acquisition test. A top-down shooter can use the same logic with cursor distance and visible projectile lanes.

## Calibrate one lane

Build a short lane with near, middle and long targets, a safe entry, a flank and a way to break line of sight. Record target screen size and time visible at the chosen camera. In third person test a camera peeking past cover while the muzzle is blocked. Resolve the difference visibly so the reticle does not promise an impossible hit. For first person inspect weapon and effect occlusion around the aiming region, comfort settings and input sensitivity.

| Range role | Choice to reward | Limiting factor | Counter-test |
|---|---|---|---|
| Close burst | Commit to a short opening | Reload and exposure | Can the opponent deny approach? |
| Sustained middle range | Track through movement and control cadence | Heat or recoil recovery | Does tap firing retain a reason to exist? |
| Deliberate long shot | Read a route and expose briefly | Acquisition time and missed-shot cost | Is there a legible alternate route? |

**Example.** Against 100 HP, a 26-damage weapon needs four unmitigated hits. At 600 rounds/min the interval is 0.1 s. From an initial 0.15 s ready delay, an uninterrupted perfect sequence kills at 0.45 s. At 24 damage it needs five hits and 0.55 s. A four-round magazine would also force a reload. Record whether the reload replaces or adds to the normal interval. Accuracy, cover, falloff, armor and player reaction can dominate the paper result. Test actual time exposed and ammunition consumed, including misses and interrupted bursts.

For projectiles at 30 units/s and range 15 units the ideal travel time is 0.5 s. A target moving sideways at 4 units/s travels 2 units during that interval. A leading solution changes the path length, so use a proper intercept calculation in the implementation or present this as an initial estimate. Communicate projectile speed through motion and trace. For instantaneous hits, clarify hit confirmation and cover rules consistently.

## Pacing and fairness

Teach target detection in isolation, introduce one flanking angle, then pressure the player's preferred position. Give the player information before exposure. Vary movement demands, firing opportunities and target priority independently. Prefer a new decision over more health on identical targets. In competitive play compare input methods and skill cohorts, latency, spawn exposure, repeated losses and response windows. For assists test target switching around allies and multiple overlapping threats.

Observe acquisition time, shots per exposed window, time to return to cover, comprehension of damage direction and repeated deaths by spawn. Remove camera shake and mute the game, then confirm danger remains recognizable. Test with reduced movement effects and accessible aiming settings. Avoid hiding actionable silhouettes with cosmetics.

**Return and model.** Premium supports finite campaigns and cooperative scenarios. Ongoing F2P requires server, population, abuse response and content capacity. Keep competitive power and necessary counters available without payment. Offer personal mastery routes, role changes, transparent challenges and fair rematches.

## Compare what the player can see with what the simulation resolves

Continue the fictional 100 HP lane with the four-round magazine. Assume the fourth shot is fired at 0.45 s, and the stated 1.20 s reload is measured from that shot to the earliest next shot, inclusive of the usual interval. The fifth shot can arrive at 1.65 s in the instantaneous-hit test. A change from 24 to 26 damage can therefore remove a reload and change the first possible resolution by 1.20 s under this configuration. If the reload starts after an additional recovery or projectiles have travel time, put those intervals on the actual clock and recalculate.

Now take the 26-damage setup with an illustrative independent hit chance of 80% on each of four identical attempts. Four hits are needed before the reload, so the chance of finishing in that magazine is `0.8^4 = 40.96%`. Actual misses can be correlated through camera movement, player learning and target behavior. Try a larger magazine with the same ideal hit time, and compare successful play, reload decisions and remaining response opportunities. A fraction from a toy model is a prompt for a test.

### Build a camera and feedback fixture

Place one stationary target, one moving target and a waist-high fictional barrier on a marked test lane. Compare the player camera, aim indicator, visual emission point and authoritative intersection. In a third-person view the camera can see a target while the character's action is blocked. Show that blocked state clearly. Check near-wall movement, shoulder swap, a camera obstruction, zoom, reticle scaling and a pause during reload. Record where the first damaging result occurs relative to the animation, visible trail, sound and controller feedback.

Use an alternate cue when vibration or audio is off. Verify the last accepted action before an equipment change, available ammunition after a canceled reload and the exact moment the reticle returns to a ready state. If every new player spends the first encounter watching a weak reload indicator, repair the feedback before increasing ammunition across the game.

A premium mission can repeat the same movement skill under a new objective, such as protecting a moving delivery drone. A competitive F2P mode needs transparent access to equivalent equipment and training. Test skins in direct light and backlight, across visual tiers and at the maximum relevant distance. Compare voluntary replay, time without agency, source of early exits and the amount of readable feedback in the busiest encounter. A shorter match caused by frequent invisible hits is a poor retention gain.

For competitive lanes compare [first useful action by spawn](../references/12-multiplayer-and-social.md) with the loadout timing. Keep the two sides separate until the difference is understood.

## Working references

Use [combat arithmetic](../references/05-numbers-and-balance.md), [multiplayer fairness](../references/12-multiplayer-and-social.md) and [readability](../../game-art/references/04-gameplay-readability.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

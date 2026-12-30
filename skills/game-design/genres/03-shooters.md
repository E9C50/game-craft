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

## Working references

Use [combat arithmetic](../references/05-numbers-and-balance.md), [multiplayer fairness](../references/12-multiplayer-and-social.md) and [readability](../../game-art/references/04-gameplay-readability.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

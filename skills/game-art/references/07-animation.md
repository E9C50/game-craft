# Animation for readable intent and responsive control

Build a timing sheet that connects player input, game state, visible poses, contact, sound and recovery. The implementation must resolve an action consistently even when display rate changes, a clip blends, or the player interrupts it. Return the poses and timings needed to execute the brief, with a test path and the first parameter to adjust.

## Separate animation time from game time

- **Simulation ticks** update rules. **Authored frames or samples** describe the motion. **Displayed frames** are what the device presents. A 12-drawing-per-second sprite can accompany a 60-tick simulation. One repeated drawing can span five ticks without delaying the input response. State every rate and use seconds or ticks for authoritative events.
- **Timing** specifies when poses happen. **Spacing** specifies where an object is between poses. Positions 0, 1, 4, 9, 16 over equal intervals accelerate. Positions 0, 4, 8, 12, 16 travel at constant speed over the same duration. Preserve the contact tick while editing spacing to change perceived weight.
- **Control response** includes acknowledgement, start of movement, commitment, hit, cancellation and return to control. Give an immediate visible or audible response when an action is accepted. A deliberate wind-up can follow. An enemy often needs a longer, clearer warning because the player did not initiate it.
- **Ownership.** Decide whether simulation motion drives an in-place pose or authored root motion drives displacement under gameplay constraints. Avoid applying both. Confirm how collision, slopes, pause, time scale and interruption affect displacement. A visual event must not deal a second hit during blending or replay.

## Twelve principles translated to a game task

| Principle | Apply it | Failure to test |
|---|---|---|
| Squash and stretch | Compress on loading and extend along force, preserving plausible volume unless stylized | Art suggests a smaller hit area while collision stays large |
| Anticipation | Expose a decision, pose or direction before commitment | An input feels ignored, or an enemy can no longer be read in time |
| Staging | Show one important thought or action in a clear silhouette | The working hand disappears behind a torso or effect |
| Straight ahead and pose to pose | Lock key poses and contacts, then explore irregular cloth, smoke or hair between them | A freeform pass drifts away from the timing contract |
| Follow-through and overlap | Let soft parts lag behind a change in the main mass | A cape leads an attack or hides recovery |
| Slow in and slow out | Place more samples near deliberate stops, fewer during acceleration | Uniform easing makes a strike decelerate before impact |
| Arcs | Trace the hand, head and weapon tip through space around plausible pivots | Linear interpolation cuts through the body or ground |
| Secondary action | Add breathing, a glance or grip change that supports the main idea | Idle movement looks like an attack tell |
| Timing | Vary duration to express mass, intention and urgency | A stronger hit only lasts longer after the player is ready to move |
| Exaggeration | Push the pose or spacing just enough to read at distance | Reach, danger or timing becomes misleading |
| Solid drawing | Maintain construction, balance, joint direction and volume through the turn | A limb changes length, a pivot jumps or the planted foot slides |
| Appeal | Give the figure a clear attitude, rhythm and distinct proportions | Every unit moves with the same silhouette and beat |

## Author a short attack

**Original example.** A hook tool snaps a floating crate onto a tow line. Simulation runs at 60 Hz. Tick 0 is the first update accepting the input. Intervals below are half-open, so [6,9) includes ticks 6, 7 and 8. These example values demonstrate event logic, not an ideal combat speed.

| Ticks | Duration | Pose and motion | Rule and cue |
|---|---:|---|---|
| [0,2) | 33.3 ms | Hand grips, shoulder dips, line follows | Acknowledge input, permit cancel before commitment |
| [2,6) | 66.7 ms | Weight moves to front foot, wrist accelerates in an arc | Direction locks at tick 2, target preview remains visible |
| [6,9) | 50 ms | Hook crosses capture area, readable contact pose | On first valid overlap, attach once, emit cue at the actual contact. A miss stays silent at the contact channel |
| [9,15) | 100 ms | Recoil with elbow leading, line settles behind | Branch to taut or slack line. Accept a buffered next input from tick 12 |
| [15,18) | 50 ms | Return to a movable stance | Movement may resume at 15. Consume the buffer once when the follow-up becomes legal at 18 |

Total to the next hook is 18 ticks, 300 ms. Earliest contact is 100 ms after acceptance. A clip sampled at 12 drawings/s cannot place every phase boundary on a uniform drawing interval. Give the contact drawing a deliberate hold, schedule the state event in simulation and use visual timing independent of drawing count. The hit can occur at tick 7 or 8. Hold the overlap pose through that window and synchronize the actual confirmation to the resolved event.

**Interrupt matrix.** Cancel before tick 2 clears the pending volume, sound and buffered follow-up. A stun during active time ends future capture checks while preserving any already resolved attachment. If a pause freezes simulation, schedule all gameplay events on that clock. When a visual hit pause freezes only presentation, confirm what happens to collisions, input buffering and the perceived reaction window. Never allow the same event ID to attach twice.

## Locomotion, weight and turning

1. Mark contact, down, passing and up on both sides of a walk. Trace the pelvis and weight shift over the supporting foot. A run adds a flight phase. A heavy lift begins with preparation and drives force from planted feet through torso to arms. Make the load affect balance after contact.
2. Define **stride** as one same-foot contact to the next. A 1.6 m stride in 0.8 s corresponds to 2 m/s with two steps per cycle. At 3 m/s the same stride would need 1.5× playback. If that ruins the weight, introduce a longer-stride run or adjust placement. Verify foot position in world space during stance rather than judging the looping preview alone.
3. Match compatible contact phases across transitions. Check start from rest, sudden stop, reversing direction, different slopes, small radii and a moving platform. Foot placement correction may help with terrain, but cannot repair conflicting movement authority.
4. For a key turn, check eyes or head, shoulders, pelvis and stepping foot in order appropriate to the intent. A guarded retreat differs from a fast pivot. Mark when aim and vulnerable orientation change. A mirrored sprite with an asymmetric shield needs a side-specific read.
5. Keep an idle alive through a subtle weight or breath change. Avoid constant full-body bobbing, perfectly synchronized crowds and a conspicuous loop seam. Remove repeated end drawings when the loop already returns to its first pose.

A three-dimensional contact needs a space and owner as well as a time. For skeletal and physical motion see [rigs, contact and recovery](15-rigging-skinning-and-physics-animation.md). For a delayed hem or unstable sleeve see [cloth and secondary motion](16-garment-modeling-and-cloth-simulation.md). Check the result on [the same captured action](../templates/character-acceptance.md).

## Troubleshooting and delivery

| Complaint | Inspect first | Try before adding effects |
|---|---|---|
| Floaty | Center of mass, support, takeoff, landing and spacing | Strengthen contact, shorten drift or show transfer of weight |
| Sluggish | Time from input received to accepted, acknowledged, movable and safe | Advance acknowledgement, permit a justified cancel or buffer, keep the contact rule honest |
| Unfair | First visible cue, actual active interval, reach and occlusion | Open the silhouette or fix the cue-to-hit offset |
| Robotic | Symmetric timing and simultaneous stops | Offset flexible parts and vary intent between poses |
| Sliding or popping | World displacement, pivots, contact phase and root ownership | Correct stride, align roots and test transitions at low display rates |

Deliver a clip list with source, loop boundaries, timebase, pivot or root, displacement, event IDs, transition guards, cancellation and fallback. Test at full speed first, then frame-step traces, then restore full speed. Include a miss, duplicate input, pause, interruption, stressed device, reduced motion, mute and repeated playback. Verify feedback from [VFX](08-vfx.md), [audio](13-audio.md), [game feel](../../game-design/references/07-game-feel.md) and the [handoff contract](../../game-director/production/roles-and-handoffs.md).

## Sources

Thomas and Johnston, *The Illusion of Life*, ch. 3, pp. 47–69, and chs. 15–17 on staging, acting and expression. Williams, *The Animator's Survival Kit*, expanded edition, sections on timing and spacing, walks, runs, weight, flexibility and anticipation. Swink, *Game Feel*, chapters on input, response and polish. Simulation, buffering and cancellation guidance is game-specific synthesis. All timings are original examples.

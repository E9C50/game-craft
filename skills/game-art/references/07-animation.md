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

## Author a walk and a run as different support patterns

Make a contact sheet before adding clothing or hand detail. Draw the ground, pelvis path, support foot, free foot, rib cage, head, gaze and carried load. Keep a top view for foot placement and a side view for timing. Label the space in which a foot is planted. A foot on a rotating deck can move several meters in world space while staying fixed relative to its support.

### Walk sheet at 60 simulation ticks per second

This original exercise uses a 48-tick same-foot cycle, 1.6 m of forward travel and constant root speed of 2 m/s. Each step covers 0.8 m in 0.4 s. An illustrative double-support interval of four ticks follows each contact. A different gait, character and movement speed justify different timing. Poses at the table entries describe the beginning of the interval. Tick 48 belongs to the next cycle.

| Tick | Time | Root travel | Pose landmark | Support task |
|---|---:|---:|---|---|
| 0 | 0 ms | 0.0 m | Left heel reaches, right foot trails | Both feet briefly support, weight begins moving left |
| 6 | 100 ms | 0.2 m | Left knee yields and pelvis lowers | Right toes have cleared, left bears weight |
| 12 | 200 ms | 0.4 m | Right knee passes under the body | Left remains fixed, maintain swing clearance |
| 18 | 300 ms | 0.6 m | Pelvis rises and left heel begins to leave | Pivot on the appropriate contact region |
| 24 | 400 ms | 0.8 m | Right heel reaches | Brief double support, transfer right |
| 30 | 500 ms | 1.0 m | Right side accepts load | Left toes clear and begin recovery |
| 36 | 600 ms | 1.2 m | Left knee passes | Right supports, shoulders counter the pelvis |
| 42 | 700 ms | 1.4 m | Right heel lifts as the body travels through | Preserve toe contact until release |

For the stated double support, one possible contact schedule is left `[0,28)` and right `[24,52)` with the right interval wrapping through `[0,4)`. This describes contact of the foot as a whole. The heel, ball and toe are different anchors. Do not lock a heel through a toe pivot. Plot the stable contact segment first, release its influence smoothly and place the next anchor in support space. Check both shoes from the rear for a sideways skate that the profile hides.

For a deliberately simple **full-sole interval**, suppose a contact must remain stationary for 12 ticks. At 2 m/s the root advances 0.4 m during the 0.2 s interval. In a straight in-place representation the planted point must shift approximately 0.4 m backward relative to that translating root, assuming no rotation. A drawing held for six ticks while the controller advances 0.2 m will visibly slip if no alternate compensation exists. Choose more drawings, shorter holds, a different stride, a procedural offset or a visual convention compatible with the style. A fixed origin marker alone does not keep a foot planted.

### Run sheet

In a second exercise choose 30 ticks per same-foot cycle and 2.5 m per stride. At 60 Hz this is 0.5 s and 5 m/s. Contacts occur at ticks 0 and 15. Let left stance occupy `[0,11)`, flight `[11,15)`, right stance `[15,26)` and flight `[26,30)`. There are eight ticks of flight per cycle and no double-support interval. This timing is a starting hypothesis for a particular sprint.

- At touchdown, verify the leg reaches a plausible location relative to the moving pelvis. A foot placed too far ahead on every contact can read as braking. A loaded run may justify a different stance duration or torso angle.
- Around tick 4, compress the supporting leg and carry the chest through. A run often reaches its low pose while supported. Let the free heel fold and clear. Watch knee and ankle spacing on both sides of the silhouette.
- Around ticks 8 to 11, extend through the supporting foot and give the pelvis forward and upward travel. Release the toe at the selected instant. The unloaded foot should visibly leave the surface.
- During flight preserve momentum and prepare the next contact. Reversing horizontal position at a held high pose produces a suspended look. A strong pose may be held in the drawing while the root continues to move.
- Repeat the opposite side with the correct asymmetry. A held lantern, injury or shield can change arm rhythm, torso compensation and the load on each contact. Loop from tick 29 into tick 0 of the next stride without inserting another copy of tick 0.

Compare the two sheets as side views, front views, shadow-only contact passes and silhouettes at the gameplay camera. At 3 m/s the walk would need a 1.5× speed-up while the run would need a 0.6× slowdown if stride length were fixed. Either can look implausible. Test a transition gait, stride adjustment or a deliberate speed band with phase-aware changes. Map the next foot that should land, the current support and the controller's velocity. Switching at equal clip percentage alone can plant the wrong foot.

## Time an interaction across multiple clocks

Record input sampling, simulation acceptance, pose evaluation, final skin or drawing, effect trigger, audio scheduling, display and perceived outcome. A 60 Hz simulation has a tick length of about 16.67 ms. A device presenting at 30 Hz may display only some of those poses. A one-tick draw that exists in the simulation can be absent from the displayed frames. If a cue needs to be seen before a decision, test the least favorable phase alignment and a missed presentation.

For the 18-tick hook above, a uniform 12-drawing-per-second cadence changes drawing every five ticks. The first four drawing boundaries are 0, 5, 10 and 15. The active interval `[6,9)` sits entirely between two boundaries. A rigid drawing schedule can show a recovery before it ever shows contact. Use a nonuniform exposure sheet and let the gameplay clock own outcomes.

| Drawing or key | Exposure | What the player sees | What can change independently |
|---|---|---|---|
| A | [0,2) | Immediate tightening | Input accepted, early cancellation |
| B | [2,5) | Shoulder prepares the arc | Direction committed |
| C | [5,6) | Fast transitional stretch | May be missed at low output cadence |
| D | [6,9) | Readable hook in the capture region | Attach at the first qualifying overlap, including tick 8 |
| E-hit or E-miss | [9,12) | Taut or loose line | Preserve prior result through interruption |
| F | [12,15) | Elbow draws back | Follow-up input can be stored |
| G | [15,18) | Ready stance with tail settling | Movement resumes, next hook still waits until tick 18 |

The exposure lengths sum to 18. The single-tick C is decorative. D carries the visual contact window and the actual event owns the confirmation. A miss still reaches D but has no success spark, confirmed sound or inventory effect. A visual trail should describe the path without promising a larger capture volume. Compare the collision shape with the drawn endpoint at ticks 5, 6, 8 and 9. If the shape crosses a small crate between sampled positions, ask the gameplay owner whether a swept test or a different authored rule is intended.

### Plan an interruption matrix

For each legal transition, identify which state owns the root, aim, contact, input buffer, animation layer, trailing effect and final result. Test the tick before a boundary, the boundary itself and the next tick. Use a stable event key for one attempt. Re-entering a blend or replaying a visual notify must not commit a second gameplay outcome.

| Boundary | Tests | Required observation in the exercise |
|---|---|---|
| Direction lock at 2 | Cancel at 1, 2 and 3 | The early path clears pending work, later attempts obey the stated lock |
| Capture starts at 6 | Target crosses on 5, 6 and 7 | Confirm only inside the active rule |
| Capture ends at 9 | Target enters on 8 or 9 | The last legal event survives, the next does not attach |
| Buffer opens at 12 | Press at 11, 12 and 13 | Only eligible inputs wait, with a specified replacement or expiry policy |
| Movement returns at 15 | Move on 14, 15 and 16 | Root authority changes once and the line still settles correctly |
| Follow-up at 18 | Hold versus press again | One buffered intent is consumed under the declared input policy |

Check slow motion, pause and resume, a display hitch, changing equipment, teleport, reload, disabled vibration and a different input device. A pause can freeze animation while a real-time input queue continues to age. Decide which behavior is intended. A missed beat after recovery often comes from two different clocks rather than a bad drawing.

## Polish from force to surface

Begin with support and the direction of force. A heavy pull starts from a stable base, shifts pelvis and rib cage, then loads the arm. In a miss the body needs a recovery step or active opposing force. In a hit the object resists, changing hand speed, torso rotation and follow-through. Draw both versions side by side with the same initial anticipation. The first frame of divergence is evidence of the result. A recoil that begins before an uncertain impact tells the player the outcome too early.

Trace the path of a wrist, tool tip, nose and swinging accessory. Uneven screen spacing can be intentional acceleration or a projection artifact. Compare world and screen trajectories before smoothing. Hold a silhouette long enough to read intent while using internal motion, a small grip shift or secondary cloth lag to maintain life. Controlled overshoot should settle at an understandable pose. If every layer overshoots by the same amount and on the same frame, separate their inertia, attachment and damping.

For [rigs and physical animation](15-rigging-skinning-and-physics-animation.md) preserve contact and event ownership when physics contributes. For [drawn sprites](details/code-pixel-motion.md) use the source grid, pivots and actual exposure sheet. For a [talking actor](18-digital-human-performance.md) align eyes, speech and body with a shared clock. Return a frame sheet, movement authority, collision and interruption cases, normal speed video if available and the earliest observed discrepancy. A frame-by-frame pass without a real-time play pass is incomplete evidence for responsiveness.

## Sources

Thomas and Johnston, *The Illusion of Life*, ch. 3, pp. 47–69, and chs. 15–17 on staging, acting and expression. Williams, *The Animator's Survival Kit*, expanded edition, sections on timing and spacing, walks, runs, weight, flexibility and anticipation. Swink, *Game Feel*, chapters on input, response and polish. Simulation, buffering and cancellation guidance is game-specific synthesis. All timings are original examples.

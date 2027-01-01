# Rigging, skinning and physical character animation

For facial controls, dialogue and gaze use [the performance workflow](18-digital-human-performance.md#build-a-face-that-can-act).

A useful rig preserves the intended pose, timing and contacts as an asset moves from the authoring scene to the game. When diagnosing a character, isolate the first failing layer. A foot can slide because of a badly timed clip, a moving platform, duplicate root motion, a retarget offset or the final blend. The fix depends on which representation first goes wrong.

| Symptom | Read first | Evidence |
|---|---|---|
| Mesh explodes on import or a sleeve twists shut | [Bind and skin](#establish-and-test-the-bind) | A known pose, joint map and the affected vertex before and after export |
| Shoulder collapses when reaching | [Deformation](#shape-deformation-for-motion) | Correct neutral, isolated bend and a combined pose |
| A hand misses the prop or a boot skates | [Reach](#solve-a-contact-that-can-actually-be-reached) and [motion](#author-and-retarget-the-action) | Local target transform and relative drift over the whole contact |
| Body goes limp, shakes or snaps upright | [Physics](#build-a-physical-puppet) and [recovery](#transfer-authority-without-a-snap) | First unstable step, root owner and collision state on both sides of the change |
| Body needs convincing weight or secondary motion | [Tissue](#choose-how-to-represent-soft-tissue) | A paired capture with the secondary layer disabled |
| Clothing alone fails | [Garment and cloth guide](16-garment-modeling-and-cloth-simulation.md) | Skinned baseline versus solver and render transfer |

## Define ownership before adding controls

Choose the project convention. The following is one workable contract for the Rain Exchange worker reaching a moving brake. Draw parent-child relationships and the direction in which each transform is read and written. A circular dependency such as “the hand drives the lever which drives the hand” needs an explicit driver switch or a coupled solve.

| Representation | Purpose | Example owner while pulling the lever | Main failure |
|---|---|---|---|
| Gameplay root and movement collider | Location, traversal and legal interactions | Character controller approaches and locks to a valid stance | Root motion also applied by the clip moves the character twice |
| Motion root | Authored displacement and facing | Source of an agreed delta or an in-place clip, selected per action | Wrong space or scale accumulates drift |
| Pelvis and spine | Body weight, local lean and balance | Animation layer with bounded offsets for feet and reach | Using the pelvis as the only movement root turns a weight shift into travel |
| Controls and constraints | Animator-friendly poses, targets and switching | Authoring rig, or selected runtime controls | An export silently drops a constraint that existed only in the editor |
| Deformation joints and shapes | Move the visible body | Final blended pose and approved correctives | A late retarget overrides a solved hand |
| Proxy bodies and joint constraints | Physical contact or secondary response | Follow the chosen pose or actively simulate a selected chain | Two transforms drive the same body or an attached collider starts in collision |
| Prop and its grip frame | Mechanical state and contact | The hinge supplies grip position during the pull | The hand remains attached after release or the prop triggers twice |
| Clothing, gear and effects | Follow or react to final movement | Fitted skin and optional simulation | Stale collision transforms produce one-frame lag |

Define one decision owner per phase. An authored contact can request an interaction. Game state determines whether it succeeds. A glove intersection, ragdoll bounce or delayed cloth vertex must not become an accidental second gameplay event. When physical contact itself is the game rule, follow the project's authoritative physics and event policy and use repeatable, deduplicated transitions.

### Skeleton and reference poses

1. Compare body proportions and articulation with [the modeling guide](14-character-modeling-and-anatomy.md). Declare measurement units, forward axis, local rotation axes, hierarchy, neutral stance and the difference between rest, bind, retarget and animation zero. Name stable joints and sockets. Record any root offset and scale conversion once.
2. Fit the pelvis and leg chains to standing, stepping and crouching. Locate the ankle joint separately from the heel and ball contact points. Fit the shoulder girdle, upper arm, elbow and wrist to both a neutral pose and the required reaching arc. Give the elbow and knee an unambiguous bend plane. Visualize local axes and a small positive rotation on each side. Mirrored names do not guarantee mirrored axis behavior.
3. Choose space for each control. A hand may follow the chest while gesturing and the handle while gripping. A foot may plant in the local frame of a moving support. Preserve world pose on a space switch by computing the new parent-relative transform before changing weight. Key the outgoing and incoming controllers to agree at the switch.
4. Separate animation controls from the deforming skeleton and physical shapes. Define twist helpers, facial joints, morphs, accessory joints, root, sockets and collision ownership. Derive a cheaper hierarchy only after recording the transforms that need to survive. Keep a map from source names to exported indices and from each removed influence to its replacement.
5. Export a minimal rig and one short motion. Reimport on a copy, draw joint bases, compare a known length and the first and last transforms. Validate units and orientation before filling an animation library. An existing production rig may use nonidentity reference transforms. Applying or freezing them after binding can invalidate the rest of the pipeline.

## Establish and test the bind

### Work a single vertex

In a simplified column-vector convention, let p be a bind vertex, Bⱼ a joint's bind transform, Gⱼ(t) its animated transform in the same common frame and wⱼ the associated weight. If p is already in that common bind space, linear blend skinning (LBS) gives

```text
p'(t) = sum over joints j of w_j * G_j(t) * inverse(B_j) * p
```

At bind, each product is the identity and weights summing to one reproduce p. If the renderer expects mesh-local results, apply the correct mesh-space conversion once. An exporter can already include the bind-shape conversion in the stored inverse bind matrices. Check the actual convention before adding another root transform. In [glTF](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html), joint indices on a primitive refer to the skin's ordered joint list. Compare with the [Khronos skin tutorial](https://github.khronos.org/glTF-Tutorials/gltfTutorial/gltfTutorial_020_Skins.html) when debugging that format.

Work a small example with bind identity. A point at (1, 0, 0) m receives 0.75 weight from a stationary joint and 0.25 from a joint translated 0.08 m upward on the second axis. Its target is (1, 0.02, 0) m. Seeing a 0.08 m move suggests a rigid attachment or discarded weights. Seeing 2 m suggests a unit mismatch. Seeing the parent translation twice suggests a space mismatch. Repeat with a rotation to expose a faulty pivot that translation alone cannot reveal.

### Audit the skin before sculpting over a problem

- Check weighted vertices in the bind pose, a single-joint perturbation, an isolated bend and the compound pose. Draw the affected vertices and the joint that contributes most. Inspect both sides of seams after export, where a split vertex can acquire different weights from its neighbor.
- Confirm indices belong to this skin. Check for negative or nonfinite weights, duplicate active joint assignments, missing pairs of joint and weight arrays, unweighted points and totals outside the declared precision. Count **all** influence sets. A four-component attribute may be followed by a second set. Compare against the actual target's influence limit.
- Quantization can change motion. For example a normalized unsigned-byte set with two equally weighted joints can use 128 and 127. Two values of 128 sum to 256. Adjust the residual in the exporter and check the pose. For glTF, the integer total must match the prescribed normalization scale. For float data use an explicit, justified tolerance.
- If a platform drops small influences, take a copy, keep the largest permitted weights, normalize and compare against the original across the worst poses. Starting weights 0.54, 0.26, 0.15, 0.05 become 0.675 and 0.325 at a two-weight limit. The discarded 0.20 can matter a great deal when those joints move oppositely. Inspect the maximum **position error**, its location, visible silhouette and contact error as well as the discarded sum.
- The [skin export check](../templates/character-acceptance.md#inspect-a-skin-export) examines a supported glTF or GLB subset offline. Use the [Khronos validator](https://github.com/KhronosGroup/glTF-Validator) for broader format conformance. A format-valid file can still break a project's influence budget. Neither check proves that a pose looks right.

## Shape deformation for motion

### Isolate the cause

| First failure | Inspect | Repair to try |
|---|---|---|
| The neutral pose changes on bind | Joint order, inverse bind matrices, rest offset, common space | Recreate the correspondence on a copy. Keep mesh and bind data from the same revision |
| The upper arm rotates correctly but the shoulder loses volume | Clavicle motion, shoulder center, weight gradients and supporting edge flow | Restore girdle movement, soften the transition, then add a pose correction for the remaining deficit |
| A forearm pinches during palm turn | Twist distribution, rotation decomposition and blending method | Test a twist helper or a compatible alternative skinning method |
| A knee collapses only when the hip is flexed too | Compound influence and pose-dependent tissue compression | Author a combined corrective and test intervening poses |
| The face closes in the editor but opens in game | Morph order, compression, missing curves, reduced bones | Compare the neutral basis, values and deformation order on import |
| Only a cheap tier fails | Removed joints, renormalization, missing socket or different time sampling | Remap weights and preserve the attachment and gameplay event |

**Linear blend skinning** is predictable and widely supported, but linearly averaging two different rotations can shrink a vertex toward the axis. Take a point one unit off the axis with equal weights on +90° and −90° rotations about that axis. The rotated positions cancel in the perpendicular plane. This is an extreme illustration of the twist problem. More polygons alone cannot recover the volume.

**Twist distribution.** Define a longitudinal axis in the joint's reference frame. Separate a swing that points the limb from the axial twist. Unwrap the twist over time to avoid discontinuities. Distribute a fraction along intermediate joints with weights appropriate to the anatomy and the sleeve. For a desired total of 90°, cumulative orientations at 30°, 60° and 90° require successive local increments of 30° in a simple aligned chain. Applying 30°, 60° and 90° as independent local additions would create 180°. Verify that the final wrist orientation, grip and both switch poses stay correct.

**Dual-quaternion skinning** blends rigid transforms and can reduce the loss of volume under twist. Check supported formats, quaternion sign continuity, nonuniform scale or shear support, bulging around elbows and differences between the authoring preview and runtime. A rigid-transform formulation alone does not encode arbitrary nonrigid transforms. Compare the same pose set before changing methods. [Kavan and colleagues](https://users.cs.utah.edu/~ladislav/dq/index.html) describe the method and limitations.

### Author a corrective that survives export

1. Preserve a skinned baseline, exact topology, joint pose and reference spaces. Find the smallest reproducible defect. If the shoulder is wrong before the arm rises, fix the base first.
2. Choose the driver in a stable local frame. Shoulder elevation alone may trigger a forward-reach fix during a side raise. Add direction or a second relevant joint when required. Select positive examples and nearby negatives.
3. Sculpt the desired result on the posed copy. Store the displacement in the space and evaluation stage the runtime expects. A shape added before skinning must be converted back through the supported deformation workflow. Simply subtracting two world-space surfaces can rotate the correction twice.
4. Test neutral, onset, peak and return plus nearby combinations. Drive a left and right pose separately. If a correction is asymmetrical, preserve that asymmetry. Check combined weights against overcorrection, eyelid gaps or a cuff disappearing.
5. Export the deformation and driver, bake to supported curves or use a deliberate fallback. Re-test after vertex reordering, quantization and LOD changes. Preserve pose and contact over skin wrinkles when the budget is tight. See [pose space deformation](https://scribblethink.org/Work/PSD/PSD.pdf) for the underlying idea of mapping poses to local offsets.

## Solve a contact that can actually be reached

**Forward kinematics (FK)** propagates local joint rotations along a chain. It is useful for arcs and free swings. **Inverse kinematics (IK)** chooses joint transforms to reach an end goal. Start with a goal on the actual object. Convert the desired contact to a wrist or ankle frame, accounting for the offset between the joint and the visible glove or sole.

With column-vector transforms, if `T_hand_grip` maps the grip frame into hand space and `T_world_grip` is the desired grip frame in the world, the required hand transform is `T_world_grip × inverse(T_hand_grip)`. Use the moving target's transform from the same simulation instant. A grip offset rotates with its owner. Subtracting a constant world vector will fail as the lever turns.

For upper and lower lengths a, b and shoulder-to-wrist distance d, an unrestricted two-link chain has geometric reach `abs(a−b) ≤ d ≤ a+b`. Limits, collision and orientation further constrain it. With a = 0.32 and b = 0.26 m the range is 0.06–0.58 m. The worker's initial 0.61 m goal misses by at least 0.03 m. Move the stance or the target. For a valid d = 0.51 m, the elbow's projection along the goal line is `x = (a² − b² + d²)/(2d)`, about 0.289 m from the shoulder. Offset perpendicular to that line by `sqrt(a²−x²)`, about 0.137 m, toward the chosen bend side.

A pole target or prior bend direction supplies the missing plane. Near full extension the plane is ill-conditioned. Keep a small visible bend where possible, preserve the previous valid orientation and limit changes across the singular region. Handle coincident targets without dividing by zero. Clamping the solve to a reachable position leaves an error. Report it and choose a fallback, such as shifting the feet, a two-handed grip or a different interaction. Check the entire curve of moving goals. Two reachable endpoints do not guarantee a clear path.

For a two-hand prop, choose one primary driver and solve the other hand relative to the prop, or use a defined shared constraint solver. When both boots, both hands and a gaze target compete, rank contacts by gameplay need. A foot can step to permit reach if the animation and rules allow it. Silently stretching the spine or teleporting the prop hides a design conflict.

### Decide what to bake and what to solve live

| Need | Candidate representation | Regression to keep |
|---|---|---|
| Fixed cinematic gesture in a fixed room | Authored or captured movement with baked constraints | Event phase and reimported contact |
| Same hand action on several lever heights | Authored base plus bounded IK or motion adjustment within the approach | Tallest and shortest users, failed approach, release |
| Unpredictable impact on the torso | Limited physical response on selected bodies | Control, camera and weapon attachment under repeated hits |
| Entire body loses support | A tested transition into ragdoll with recovery | Stairs, wall, platform, obstruction and respawn |
| Small accessory lag | Damped helper joints, a baked variant or a low-cost secondary solve | Teleport, extreme spin, pause and a disabled fallback |

Respect the game's timing and animation budget. If baking a fixed path is sufficient, it can preserve a carefully directed contact. If the environment changes, identify the smallest part that needs a live solution.

## Author and retarget the action

### Establish phase, then solve residual errors

| Phase | Authored intention | Runtime contact | Interruption rule in the example |
|---|---|---|---|
| Approach | Look first, place the leading foot and lower weight | Controller validates space and support | Back out freely, brake unchanged |
| Reach | Extend along a readable arc with elbow clearance | Blend to the moving grip as the pose approaches | Release before confirmation, return to the safe stance |
| Commit | Close the glove and take slack | Prop becomes the hand target, feet use platform-local contact | If interrupted, the last authoritative lever state persists |
| Pull | Shift body mass while maintaining grip | Lever sweep moves the wrist goal and the other hand stabilizes | One state transition at the detent, independent of visual oscillation |
| Release | Open fingers before separating, recover balance | Fade grip to a matched FK pose, return root authority | No duplicate brake event, including reload |

Author the main movement with contact and release markers. Use FK to shape the path and anticipation. Blend toward a matched IK target while the error is still small. Solve feet and pelvis coherently before the final hand solve where the hierarchy demands it. Apply secondary response after the last parent it depends on. If a physical torso can affect the hand, either solve the final contact against that result or give the grip a constrained role in the physical solve. Document the actual order.

For motion capture, preserve the raw take and calibration, identify reference orientation and floor, remove obvious spikes and label contacts before smoothing. Separate travel from local movement. Clean one turn, stop and grip at real speed before processing the rest. Filtering can move the first visible contact later. Compare event markers with the raw take, gameplay clock and the retargeted clip. Baked constraints, compression and resampling can each change timing.

For retargeting, map semantic chains and their endpoints, compare reference poses and local axes, adapt root displacement to the target motion policy, then re-establish contacts. A simple leg-length scale may make a reasonable first stride adjustment. A stair riser or mechanical handle remains fixed in world units. Verify a shorter and taller variant on the same set. Match phase, facing and grip under transitions and after a direction change. Check the [project's engine procedure](../../game-director/engine/engine-protocol.md) before using version-specific retarget features.

### Measure foot and hand contact

Choose actual contact points. A heel strike, full plant, toe roll and swing have different constraints. For each planted interval convert the visible marker into the support's local frame at each time. Compare to the intended support-local anchor. Report maximum tangential drift, normal gap or penetration and time of first failure. Track rotation separately for a grip that can twist without moving its center. Use a `grip` probe to separate position error, angular error and a target beyond the arm's geometric range. If a moving platform translates 0.30 m and a boot moves the same amount, world travel alone is no evidence of sliding. If it rotates, subtracting just its translation is insufficient.

Use [the probe sheet](../templates/character-acceptance.md#measure-contacts-and-fabric) for a short measured trace. Split intervals at release, support changes, teleport and resets. Compare source, retargeted, blended, compressed and runtime outputs. A stationary ankle with a moving toe can represent an intended roll. A sliding whole sole during load needs a different fix. [Kovar, Schreiner and Gleicher](https://graphics.cs.wisc.edu/Papers/2002/KSG02/) discuss contact cleanup.

For a walk cycle traveling 1.4 m in 0.8 s the authored average is 1.75 m/s. A controller moving 2.1 m/s covers 1.68 m in the same time. That 0.28 m discrepancy is a warning, not a measured foot error. Compare stride length, playback rate, root extraction and phase. A rate multiplier of 1.2 can match the average but will also shorten anticipation and change event spacing. Protect any combat clock and re-evaluate acceleration, turns and stops. Check the loop seam for a duplicated end sample and the first event firing twice.

## Build a physical puppet

### Separate bodies, joints and collision jobs

Start with a small set of rigid proxies that explain the desired contact. A gameplay capsule governs locomotion in many games. A set of hit regions can define a combat result. Articulated rigid bodies respond to impact. A cloth collider keeps fabric away from a thigh. They can share source measurements but need different filtering, detail and update rules. Draw them in different debug colors. For each, record who reads it and whether it is authoritative, cosmetic or disabled during a particular phase.

- Fit pelvis, torso, head and the required limb segments with simple shapes in local bone space. Keep inertia and mass consistent with scale and the intended distribution. Check a known length in physics space. A render-scale fix applied after cooking collision can leave the physics body wrong. Place joint anchors at meaningful rotation centers. Visualize both bodies' local frames.
- Define hinge or swing and twist axes before setting limits. Sweep the allowed range under animation. Avoid driving a target continuously beyond its hard stop. Use the character's reference motion and design limits. Generic angular ranges can be poor fits for bulky equipment or a stylized hinge.
- Inspect all unintended initial intersections, especially shoulders against chest, thigh against pelvis and hands against equipment. Filter adjacent shapes where intended joint overlap would otherwise create self-forces. Retain useful nonadjacent contacts. Test whether filtering also removes a necessary response on a wall or prop.
- Start with a single free joint under gravity. Verify passive swing, rest, impulse response, ground friction, then add the next link. Test a free drop and a supported pose before driving a full body. A violent separation on the first step calls for scale, overlap, joint frames or pose synchronization checks before damping.
- Choose the integration clock, maximum catch-up policy, contact mode and solver fidelity for the scene. Export synchronized pose, center, joint error, applied drive, contact and velocity traces. A stable 60 Hz display can hide an intermittent physics hitch. Replay an abrupt transition at several render rates and under a bounded frame stall.

### Drive a limited response

A passive ragdoll is useful for free motion. A physically driven character also tries to track a pose. For intuition, a one-axis proportional-derivative drive applies a restoring term from angular error and a damping term from the velocity difference.

```text
torque = clamp(kp * angle_error + kd * (goal_speed - speed), -limit, limit)
```

Use consistent angular units and the chosen shortest rotation convention. For several axes use the engine's supported joint-space representation and account for inertia. This expression explains a drive. It is not a stable integration scheme or a cross-engine recipe. For the ideal continuous scalar inertia I and a fixed target, a starting critical damping relationship is `kd = 2√(kp I)`. Contacts, discretization, saturation, coupled joints and solver details change that response. Some systems expose normalized gains or acceleration drives. Verify what the parameters mean. [Tan, Liu and Turk](https://www.jie-tan.net/project/spd.html) describe a specific stable controller that accounts for the next step.

For a shoulder hit, keep the root under controller authority, route a bounded impulse to the upper body and blend the selected chain toward the reaction. Measure maximum deflection, time to return within the agreed pose band and whether a locked grip or aim becomes dishonest. Test a hit from the opposite side, a second impact during recovery and a near-wall case. A stiff drive with a very low torque limit may lag. A powerful drive fighting the wall may chatter. Relax or redirect the impossible target before increasing solver work.

Distinguish the **physical target**, **physical response** and **visual blend**. Blending the visible output to animation can hide a physical body stuck behind a barrier. Keep the bodies synchronized when disabling simulation and inspect what the next activation reads. If a visual hand can differ from a gameplay hit test, bound that discrepancy or change the contact policy.

## Transfer authority without a snap

### From an authored action to a fall

1. Capture the final evaluated pose, root and per-body transforms at compatible times. Initialize physical bodies from the current pose. Estimate velocities from neighboring samples in the same frame of reference or use authoritative velocities. Account for platform motion once. A teleport invalidates the difference estimate.
2. Decide which grips release and whether an item stays attached. Preserve its world transform when detaching. Set collision filters and ownership on a defined simulation boundary. If the gameplay capsule stays active, prevent it from fighting the ragdoll. If it is disabled, keep a defined owner for location, interactions and camera.
3. Enable the chosen bodies and apply the intended impact once. A force acts over time. An impulse changes momentum directly. A repeated render callback can multiply the same event. Log the unique transition and the first physical frame. Check filtered pairs and spawn overlaps.
4. Evaluate the result in a step sequence. Does the pelvis stay connected, the shoulder stay in range and the visible body stay out of the wall? Test stairs, a moving support, a narrow doorway, a held prop and an interrupted reload. Limit expensive off-screen persistence according to the game rules.

### Return to controlled movement

Use a state sequence such as `falling → supported → align → rise → controlled`. Choose a supported surface and wait for a project-defined stable interval rather than a single low-velocity sample. Read the torso orientation in the support frame. Select a compatible face-up, face-down or side recovery. Compute the candidate root from the sampled pelvis and the recovery clip's starting pelvis offset. Preserve heading around the support normal where appropriate. A pelvis alone may have rotated independently of the upper body.

Check clearance for the capsule and the swept path of the rising body. Under a ledge choose a low recovery, remain supported, or move to a designed safe point if the game allows. Avoid snapping through walls. Match the clip to the sampled pose, then blend toward control with a single source of travel. Re-enable collision, controls and interactions at explicit markers. Reset secondary bones and cloth to a coherent pose when needed. A second impact must move to a defined state without a duplicate recovery reward or two active controllers.

For multiplayer, establish which side owns contact decisions, position and recovery state. Keep cosmetic secondary motion local when appropriate. If ragdoll position controls a pickup, obstacle or revival, replicate the authoritative state required by the rule, test delayed corrections and provide a consistent recovery target. Never assume matching initial positions make independent simulations identical across platforms. For save and restore choose a restorable state or a declared safe fallback and revalidate attachment and inventory.

## Choose how to represent soft tissue

A believable body combines movement of the skeleton, pose-dependent surface changes and delayed motion from inertia and contact. Decide which of these is missing. A shoulder that collapses identically when a frozen pose is loaded needs a pose solution. A convincing held pose followed by a rigid-looking landing may need a time-dependent layer. Compare the same pose entered slowly and quickly, then held. Separate a persistent shape error from a transient oscillation.

| Level of response | Method and inputs | Best use | Check and downgrade |
|---|---|---|---|
| Pose only | Weights, twist joints, local corrective shapes | Repeatable bends, hand closure, face, shoulder and hip volume | Combined poses and missing driver. Bake or keep only the biggest correctives |
| Secondary motion | Damped helper bones or filtered offsets relative to a stable anatomical frame | Local lag and settle on a stop, constrained movement under gear | Limit amplitude and energy. Reset on discontinuities, reduce chains at distance |
| Surface or volume proxy | Coarse elastic cage with attachments, volume response and contact | Compression under a strap or a strong change of momentum | Check inversion, clearance and transfer. Replace with keyed deltas on low tiers |
| Offline muscle and tissue | Animated skeleton, muscle forms and attachment regions, surrounding tissue and skin | Hero study, reference simulation, fixed shots and deformation targets | Check correspondence, cache phase and held-out poses. Bake an approved subset |
| Learned deformation | A supported model trained on authorized motion and shape examples | Recurring character-specific motion under known conditions | Verify unseen shapes and accelerations, latency, asset rights and fallback |

### Plan a credible high-detail pass

1. Start with approved body proportions and skeleton motion. Separate rigid bone volumes, muscle or soft regions, contact surfaces and exterior skin. Define where a region follows bone, where it slides and what compresses it. Mark attachment regions in rest space. Avoid coincident or inverted volumes.
2. For an offline reference, animate the skeleton, fit moving muscle forms between appropriate anchors, then couple surrounding tissue and the outer surface in the chosen solver. Track attachment slip, volume change, excessive stretching and intersections through bend, load and unloading. SideFX's [muscle and tissue overview](https://www.sidefx.com/docs/houdini/muscles/overview) illustrates one workflow. Do not assume a runtime engine implements it.
3. For a local secondary layer, drive from relative movement of the supporting body rather than raw world position. Remove discontinuities from teleport and camera origin changes. Constrain displacement along and away from the skin where appropriate. Compare one light step, a hard landing, an abrupt stop and an idle hold. Look for a short believable lag and a return toward the pose without energy growth.
4. Decide the delivery form. For a fixed shot cache a versioned sequence with vertex order, sample rate, start frame, transform convention, handles and restore path. For interactive actions use selected correctives, helpers, a supported deformer or a coarse runtime proxy. Sample the difference from the baseline in the correct space. Never apply both the full deformation cache and its source motion twice.
5. Test a held-out combination such as crouch plus reach, a different body shape and an outfit with tight straps. Refit the garment to the moving envelope if a new body deformation penetrates it. Recheck seams after LOD swaps. Compare peak and settled outlines at actual screen size and record cost.

A cage or learned shape approximation is a visual production technique. Avoid claims of anatomical accuracy without a validated target. [Dyna](https://virtualhumans.mpi-inf.mpg.de/papers/ponsmollSIGGRAPH15Dyna/ponsmollSIGGRAPH15Dyna.pdf) is a research example of time-dependent shape modeling. Its assumptions, data and implementation do not automatically carry over to a project.

## Acceptance and fallback

Separate **source correctness**, **motion quality**, **physics stability** and **gameplay truth**. For each supported tier compare the same deliberate action, a miss, a hard stop, a fall and an interruption. Check the marker and the rendered surface. Profile animation evaluation, constraints, skinning, physical bodies, collisions, cloth and bounds independently. Lowering update frequency can break a contact even when every stored key is right. Interpolate, predict within a tested scope or keep critical chains at the required rate.

Use a fallback ladder keyed to the camera and importance. Keep root, gameplay state, silhouette, contact phase and required sockets. Reduce distant shape combinations, helper joints, physical chains or facial detail before cutting the accepted motion. On transition, preserve contact points and phase, project compatible state or reset safely. On return to a hero view ensure the first frame is posed before the simulation advances. Record the first failing frame, probable layer, alternative explanation, corrective change and exact retest on the [acceptance sheet](../templates/character-acceptance.md).

## Compare motion after an influence cut

Use a [sampled skin comparison](../templates/character-acceptance.md#measure-the-effect-of-pruning) to measure the effect of an actual clip under a specified top-K policy. The middle of the two-joint strip gives the same discarded weight at every instant and a displacement that changes from zero to 32.23 mm and back. A vertex close to a pivot can tolerate a different cut from one farther away. Compare pose, lever arm and local contact before generalizing a threshold. A clean position comparison leaves normals, corrective shapes, compression and physical motion untested.

## Sources

Vaughan, *[digital] Modeling*, and Villanueva, *Beginning 3D Game Assets Development Pipeline*, support topology, rig preparation and handoff. Thomas and Johnston, *The Illusion of Life*, and Williams, *The Animator's Survival Kit*, support weight, anticipation, staging and overlap. The linked research, format specification and tool documentation supply the specialist methods. The reach arithmetic, incident response, state transitions, tiers and worker examples are original applications. See [the art source map](../SOURCES.md) for scope and [animation timing](07-animation.md) for action clocks.

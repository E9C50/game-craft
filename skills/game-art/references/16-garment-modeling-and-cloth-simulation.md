# Garment modeling and cloth simulation

For hair, breathing and body interaction see [secondary motion](18-digital-human-performance.md#give-secondary-motion-a-physical-cause).

Use this for clothing construction, drape, layering, clipping, unstable fabric, game-ready garment transfer and performance. Start with the wearer doing something. Decide which edges must follow the body exactly, where the fabric can move, what is visible at the target camera and how the outfit should behave without simulation.

| Task | Start here | Stop condition |
|---|---|---|
| A coat looks like molded plastic | [Fit and construction](#build-the-garment-around-an-action) | Tension and compression make sense under gravity and movement |
| A cloak stretches or floats | [Material tests](#calibrate-a-swatch-before-the-costume) | The same swatch reproduces the intended direction, bend and settling |
| A skirt passes through a knee | [Collision](#design-the-collision-envelope) | The first crossing is isolated to fit, motion, solver or transfer |
| A belt or lining tears away on export | [Asset layers](#separate-the-representations) | The body, simulation proxy, render surface and attachment agree through reimport |
| Teleport or low frame rate breaks fabric | [Runtime state](#manage-discontinuities-and-budget) | No explosive stretch or stale pose during supported transitions |
| A team needs one sign-off | [Raincoat example](#worked-example-the-station-raincoat) and [acceptance sheet](../templates/character-acceptance.md) | Critical phases, fallback, evidence and limitations are explicit |

## Choose the least complex representation that preserves the action

| Garment or part | Starting representation | Preserve | Failure to watch |
|---|---|---|---|
| Fitted undershirt, glove or tight cuff | Skinning plus pose corrections and wrinkle masks | Reach, grip, cuff and joint volume | Closest-point transfer weights a finger to its neighbor |
| Stiff collar, armor or rigid buckle | Attachment or a small set of articulated parts | Hinge, clearances and material thickness | A rigid part visibly bends or clips the jaw |
| Short hem or limited strap | Helper bones with bounded secondary response | Direction, delay and stop | A bone arc cuts through the wearer on a turn |
| Split coat, cape or loose skirt | Coarse simulated panels attached to a stable upper section | Opening, leg separation, swing and settling | Seams glued shut, crossing legs, trapped folds |
| Fixed cinematic action | Approved simulation baked to a compatible cache | Exact timing, matching environment and playback | Different timing or body shape invalidates the cache |
| Distant or low-cost variant | Fitted skin, a few joints or an authored motion variant | Recognizable outline, contact and gameplay timing | Abrupt change of shape or a missing attachment at the switch |

A garment can combine these approaches. For example the station coat has a skinned yoke, constrained sleeve near the hand, simulated tails and rigid snaps. Keep an exportable fully skinned fallback early. Testing it isolates fit and weighting before wind, collisions and moving surfaces are involved. For a user who asks for a pattern, concept or handoff, provide that artifact and mark what still requires a solver. For an existing asset work on a versioned copy and retain editability.

## Build the garment around an action

### Establish the wearer and fit envelope

Use the same scale, reference pose, body shape, joint revision, shoe profile and attachments as the [human model](14-character-modeling-and-anatomy.md). Capture cross-sections at chest, waist, seat, upper arm, cuff and any high-risk seam. Include the underlying layer and the swept shape of the action. A folded arm can occupy more local volume than the neutral arm. Test reach, crouch, large stride, twist, sitting and any contact with props before spending time on detail.

**Ease** is the difference between a garment measure and the corresponding body or underlayer measure at a specified line. Measure on the intended stitch line and distinguish seam allowance, overlap, lining and intended pleats from usable space. A 1.04 m closed garment circumference over a 0.98 m outer underlayer gives 0.06 m of circumference ease. For ideal concentric circles that corresponds to only 0.06/(2π) ≈ 9.5 mm of radial difference. Real cross-sections are irregular and the gap can approach zero at a contact point. Six centimeters of circumference does not make a six-centimeter collision margin.

Decide whether the material drapes freely, stretches to fit, or stays shaped by construction. A fitted elastic garment can deliberately use negative ease. It needs the intended stretch response or a fitted deformation solution. An inextensible panel cut smaller than its collision envelope has no valid resting state. Test the same cloth against a smooth proxy without wind. If it strains at rest, check units, rest lengths, fit and offsets before increasing stiffness.

### Pattern route

1. **Name panels and seam lines.** Give front, back, side, sleeve, yoke, collar, vent and lining clear identifiers. Mark inside and outside, grain direction, openings, fold lines, closure and attachment points. Label corresponding endpoints. Store an editable flat layout and a seam map.
2. **Verify construction.** Measure seam lengths along the sewing path. Match notches and direction. For a 0.42 m seam sewn to a 0.46 m edge there is 0.04 m to distribute, roughly 9.5% relative to the shorter side. Decide where this gathers, stretches or is a drafting error. Avoid forcing the difference into one endpoint.
3. **Place panels before solving.** Arrange outside the wearer, with facing and intended layers clear. Do not start a sleeve wrapped through the torso. Check left and right, crossed seam lines, cap and cuff pairing, mirrored winding and open boundaries. A diagonal twist that appears on the first solve often begins at a reversed seam.
4. **Join the load-bearing regions first.** Connect shoulder and side seams, settle the torso, then sleeves and collar, then lining, fasteners and accessories. Use temporary arrangement supports if needed, and remove them deliberately. An unintended pin can make an entire panel float. Preserve a split hem as an actual opening where it must separate.
5. **Fit in motion.** With calm air and simple contact, move through a blend from the reference pose to the first action. Inspect tension at the underarm, across the back, at the belt and behind the knee. Compare the garment open and closed. If raising the arm lifts the full coat, inspect the armhole, sleeve angle and an underarm gusset before stiffening the waist.
6. **Resolve resting folds before microdetail.** Draw vectors from attachment and contact points to the free load. Tension radiates from support, compression bunches inside a bend and hanging fabric falls with gravity. Seam reinforcement, pleats and lining can redirect folds. Keep the strongest structural folds in shape. Assign fine weave to material response.

### Sculpted or mesh route

Use a duplicate or retopologized shell over the wearer as a fitting start. Cut panel boundaries and openings deliberately. Move away from the skin where the fabric should bridge between forms. Preserve the original body and its editable layers. A uniform normal offset around the surface can glue a coat to the ribs, collapse the armpit and create a continuous membrane between the legs. Inspect cross-sections and opening topology.

Author the rest state in the production pose, relax accidental stretch and make seam, belt and attachment landmarks explicit. If the solver reads rest length from a reference mesh, a loose draped pose and a flat unstretched pattern encode different behavior. Choose the source and keep it under version control. A sculpted wrinkle should not be counted again as deep geometry, displacement and a strong normal map.

### Read folds as evidence

| Observed shape | Physical or construction cause to test | First comparison |
|---|---|---|
| Straight pulls from neck to cuff | Limited ease or an incorrect anchor path | Open the cuff and repeat the reach without simulation |
| Uniform vertical tubes all around a coat | Identical support, bend and spacing on every panel | Compare seam stiffness, hem weight, fastener placement and the reference |
| Creases never leave the elbow | Permanent sculpt, stale pose corrective or excessive friction | Compare the straight-arm baseline with wrinkle and collision layers off |
| Hem behaves like a rigid ring | Closed opening, thick double layer, excessive bend or over-wide pin region | Inspect connectivity and test a simple single-sided strip |
| Fabric feels weightless | Wrong scale, excess air coupling or slow movement relative to gravity | Release a swatch and inspect the actual simulation clock |
| Noise travels across a seam | Mismatched resolution, constraint conflicts or transfer errors | Draw the simulation surface without the render mesh and compare corresponding points |

## Separate the representations

A production garment can have at least five related artifacts. A change to one may invalidate only some of the others. Record their IDs and dependencies.

| Artifact | Contains | Rebuild or review when |
|---|---|---|
| Source pattern or sculpt | Editable cut, construction, rest lengths, reference shape and garment dimensions | Proportions, underlayers, openings or material direction change |
| Skinned base | Fitted motion and fallback, attachment weights and mask for body visibility | Skeleton, bind, corrective or outfit combination changes |
| Simulation mesh | A coarse surface with intended seams, regular elements, rest data, pins, motion limits and region IDs | Connectivity, resolution, solver scale or physical behavior changes |
| Collision set | Pose-driven body, accessories, optional environment or layer proxies | Body, pose, equipment, root ownership or update order changes |
| Render surface | Visible thickness, lining, trim, UVs, normals, materials and mapping from simulation | Topology, correspondence, thickness, seam or LOD changes |

### Prepare a useful simulation mesh

Keep a readable flow across folds and around openings. Prefer reasonably even, well-shaped triangles where a solver uses a triangular surface. Allocate more resolution at corners, vents, narrow straps and bending zones. Avoid extremely long skinny elements, duplicate vertices that should be shared, accidental nonmanifold junctions, degenerate triangles and isolated fragments. A decorative UV seam should not automatically split the physical cloth. Conversely, welding coincident boundaries can close a slit that must open.

Choose a coarse mesh that represents the narrowest required silhouette and contact, then test a refined copy. Halving the typical edge length over a fixed area can roughly quadruple the triangle count. Collision candidates and solver cost may grow differently. Record rest area, element quality, mass and material response after remeshing. An apparent material change can be a discretization change. Compare the same drop, fold and turn at both resolutions.

Separate **pinning**, **motion limits**, **attachment strength** and **blend weight**. A pinned point may be kinematic. A soft attachment can move toward a target over time. A distance limit can bound travel around a moving skinned reference. A final render blend can hide an unstable proxy while leaving it physically active. Record what a black or white mask means in this tool. Display the result on the imported mesh. Give an anchored seam a gradual transition where articulation demands it. Keep a firm region at a closure that cannot drift.

### Transfer to the visible surface

For a render point, store a source panel, triangle ID and barycentric weights on the simulation mesh, plus any signed normal offset required by the application. If a triangle has positions a, b and c, weights (0.2, 0.3, 0.5) give `0.2a + 0.3b + 0.5c`. Add the intended thickness offset in a consistently oriented local frame. Test the frame when the panel turns or folds. A collapsed triangle has an unreliable normal. Flag it and find the upstream failure.

Restrict correspondence by region and side before selecting the nearest surface. Otherwise a left tail can bind to the right tail, a lining can attach to the exterior, and a cuff can follow the chest in the bind pose. Check rest reconstruction error, distance to source, out-of-range weights if extrapolation is unintended, flipped normals, missing mappings and attachment drift. Draw lines between mapped points and their source triangles at rest and in a wide stance. Compare both sides of a seam after reimport.

For example, two simulation layers separated by 6 mm can still show render penetration when each transfers 4 mm toward the other. Increasing substeps cannot restore the missing 2 mm in that mapping. Reduce the visible offsets, alter the collision envelopes or represent the lining differently. Re-test silhouette, shading and contact. Rebuild correspondence when topology or vertex order changes. Reusing a cached map for a new LOD without a known remap is risky even if vertex counts match.

## Calibrate a swatch before the costume

Choose reference motion that can be reproduced. Record the dimensions, grain direction, mass per area, gravity, initial state, support, pin points, sample rate, solver step, iterations, collision thickness, friction, wind and observed result. Keep a still and a timed response. A single static drape cannot establish damping.

| Swatch experiment | Hold constant | What to measure | Candidate change |
|---|---|---|---|
| Hang a strip in each material direction | Length, width, loading and support | Rest and settled length, local extension | Stretch response along warp and weft |
| Load a rectangle diagonally | Edge lengths and mass | Change in angle and diagonal length | Shear resistance, grain alignment and bias cut |
| Clamp one end over an edge | Free length and areal density | Tip height and bend profile | Bending resistance and seam reinforcement |
| Lift and release a corner | Starting pose and support | Overshoot and time to settle in a stated band | Damping or air response after mass and stiffness are credible |
| Slide over an inclined proxy | Surface and load | Slip onset and travel while sliding | Contact friction and effective separation |
| Pass a moving smooth cylinder beneath | Radius, speed, time step and phase | First contact, peak penetration and recovery | Collision sampling, swept tests and solver work |

**Mass and scale.** For a 0.50 m × 0.40 m panel at 0.30 kg/m², area is 0.20 m² and mass is 0.060 kg. On a simple linear triangle mesh with uniform areal density, a common lumped approximation distributes one third of each triangle's mass to each vertex. Sum contributions before pinning. Keeping a fixed mass per point after refinement changes total mass. Check whether the solver handles density automatically or accepts inverse masses directly. A fixed point often has zero inverse mass. Confirm the convention.

**Direction and strain.** Woven cloth can stretch differently along warp and weft and shear under diagonal loading. Mark these axes in the physical rest representation. A packed render UV may be rotated or mirrored. Define engineering strain on a measured segment as `(current length − rest length) / rest length`. A 200 mm segment becoming 210 mm shows +5% extension. A shorter straight-line distance across several folds can be geometric bending rather than compression. Measure individual edges, a surface path or the appropriate deformation gradient. Avoid interpreting one diagonal as a full material strain tensor.

**Tune in a useful order.** Establish units, rest shape, gravity and mass. Fit stretch and shear, then bend, then damping and air response. Add contact and friction, then wind and secondary layers. Re-test earlier observations when changing a coupled property. Extra mass, less bending resistance and more gravity can all lower a hanging tip. The dynamic release and directional tests help distinguish them. A shared physical name need not imply shared units, parameter direction or resolution scaling across solvers.

Use [Marvelous Designer's warp, weft and shear discussion](https://support.marvelousdesigner.com/hc/en-us/articles/47358420149017-FABRIC-PHYSICAL-PROPERTIES-Adjust-Stretch-Weft-Warp-Shear) and [SideFX's mass and thickness guide](https://www.sidefx.com/docs/houdini/vellum/mass_thickness) as examples of specific models. Check the installed version and the project's target solver before transferring a preset.

## Design the collision envelope

### Start in a valid pose

Overlay body, skinned garment, simulated surface and final render geometry at rest. Record the minimum intended gap and whether each collision parameter is a radius, thickness, offset or combined separation. A proxy's surface can already include clothing allowance. Count each contribution once. For two layers with incompatible minimum distances, a forced pin inside a collider or trapped fabric between overlapping rigid surfaces, there may be no feasible solution.

Build a low-cost proxy set fitted across the **moving** body. Use a pelvis form and appropriate tapered or segmented limb shapes where supported. Cover gaps at shoulders, elbows and knees throughout the action. Oversized overlaps can snag fabric or force it outward. Tiny gaps can let it enter. Show proxies on both a deep bend and a wide stride. A single upright fit is insufficient. Add important accessories such as belt, pack or chair only when they materially change the result. Define which cloth regions collide with which shapes.

Calculate a useful signed clearance for a sampled point p against a capsule from a to b of radius R. Project p onto the segment with `u = clamp(dot(p−a, b−a) / dot(b−a, b−a), 0, 1)`. Use the nearest point `c = a + u(b−a)`. If the endpoints coincide, use a as a sphere center. **Raw clearance** is `length(p−c) − R`. **Margin** is raw clearance minus the required extra separation. A point 82 mm from an axis with R = 80 mm and 4 mm required separation has +2 mm raw clearance and −2 mm margin. It misses the clearance target while still outside the proxy.

Check more than one point. A triangle can cross an object with all three vertices outside. A moving surface can pass through and emerge between sampled frames. Use the project's triangle, edge, continuous or swept tests where available. Capture at solver frequency for fast cases. Keep visual thickness and actual body clearance separate from proxy clearance. For a short regression trace use [contact and cloth probes](../templates/character-acceptance.md#measure-contacts-and-fabric).

### Order the solve and diagnose the first crossing

1. Sample the final body pose, moving supports and colliders in one declared frame. If a root or ragdoll moved at a different rate, interpolate the relevant targets consistently. Compare the current and previous shape positions. One frame of proxy lag can be the whole defect.
2. Test the kinematic base with no simulation, then one unlayered garment against the body, then self-contact and finally other layers and environment. Retain structural seams when isolating effects. Disable forces only in a test copy. Identify the first frame and layer where the result differs.
3. Inspect the collision envelope, pinned target, previous position and relative speed at that frame. Test the same action slowly and at full speed. Failure in a static pose favors fit or conflicting constraints. Failure only at speed suggests sampling, abrupt attachment motion or insufficient solver response.
4. Check whether the simulated surface clears the proxy but the **rendered** cloth crosses the visible leg. If so, inspect physical-to-render mapping, visual thickness, skin blend and a collider smaller than the body. More collision iterations will not fix an offset assigned to the wrong side.
5. Re-run with an additional pose between the same endpoints and the actual game time step. If changing the sample rate fixes a capture but not the build, confirm which motion the solver actually received. Restore the original rate as the regression case.

### Layering and self-contact

Start with the inside layer. A fitted shirt can follow the body, a coat can simulate against a proxy including the shirt, and a belt can act as a stable attachment boundary. A small lining may be transferred from the same surface with an appropriate offset. If two layers must move independently, define separate panels, allowed contact pairs, their ordering and the physical space for separation. Test both directions of sliding, the inside of elbows and the instant a leg crosses the centerline.

Self-collision can be important on wide tails and folds. Choose which regions need it and inspect how adjacent particles or triangles are excluded. If effective thickness is too large relative to local spacing, neighbors can repel at rest. If too small relative to movement, a fold can cross undetected. Avoid relying on arbitrary layer order to resolve an already tangled initial condition. Restore a valid pose, let the solver settle, then repeat the action. See [Bridson, Fedkiw and Anderson](https://graphics.stanford.edu/papers/cloth-sig02/) on contact and friction and [Baraff, Witkin and Kass](https://graphics.pixar.com/library/UntanglingCloth/paper.pdf) on persistent intersection.

## Understand solver time and stability

A mass-spring model, an elastic surface solved implicitly and a position-based constraint solver can expose different controls for the same apparent property. Treat method, units and contact model as part of the material. [Baraff and Witkin](https://publications.ri.cmu.edu/large-steps-in-cloth-simulation) describe an implicit cloth approach. [Macklin, Müller and Chentanez](https://mmacklin.com/xpbd.pdf) address time-step and iteration dependence in position-based constraints through compliance.

- **Time step** is the amount of simulated time advanced in one integration step. **Substeps** divide an interval into shorter advances. **Iterations** revisit constraints within a step. Passing more often over constraints at the same predicted state can improve convergence without observing an intermediate collision.
- In a common XPBD formulation, compliance measures how readily a constraint yields. For step h the scaled term is `compliance / h²`. At half the time step that term quadruples for the same compliance. A solver may do this internally. Do not apply the scaling again or assume that a UI stiffness value is compliance. Persistent stretching can still come from coarse discretization, conflicting contacts or incomplete convergence.
- At 60 updates per second a relative speed of 6 m/s travels 100 mm in one update. Four equal substeps reduce the linear travel to 25 mm per substep if the targets are advanced accordingly. This can still cross a narrow feature. Swept contact, a better proxy or smoother movement may be necessary. This estimate is a diagnostic, not a sufficient collision guarantee.
- Compare a fixed total budget of constraint evaluations across smaller advances and additional iterations. Keep collider sampling, damping and the reference motion visible in the record. Measure CPU or GPU time and penetration, stretch and phase lag. [Small Steps in Physics Simulation](https://mmacklin.com/smallsteps.pdf) motivates the experiment for suitable solvers. Different systems update broad-phase contact, self-collision and animation targets at different frequencies.
- Separate display frequency from simulation frequency. A render hitch may generate a large impulse if a pinned goal jumps directly to its latest position. Use the project's fixed stepping, capped catch-up and interpolation policy. Decide when to reset or fall back instead of forcing a large step. Record time dropped and the effect on gameplay synchronization.

### Failure isolation table

| Complaint | Check first | Try next | What to hold constant |
|---|---|---|---|
| Coat explodes on frame one | Scale, intersecting start, sign of offset, inverted seam, stale solver velocities | Restore rest state and blend poses from a valid start | Air, animation speed and solver clock |
| Sleeve vibrates under a strap | Pin target inside collision, conflicting contacts, duplicated thickness | Refit strap boundary and inspect masks | Same pose, time step and body shape |
| Fabric stretches during turns | Rest lengths, material axes, solver sampling, collision drag | Record edge strain while varying one property | Trajectory, region and edge IDs |
| Fold tunnels through a knee | Proxy lag, fast relative travel, missing contact pairs | Substep actual motion or test a swept method | Same limb path and total duration |
| Coat sticks like rubber | Friction, excessive drag or a near-zero motion mask | Slide the swatch and examine allowable displacement | Mass, stiffness and shape |
| Back panel follows the wrong thigh | Cross-panel transfer, wrong weights or accidental weld | Visualize source triangle IDs and reset correspondence by panel | Same simple motion without wind |
| Cloth looks correct in the solver only | Render offset, seam normals, post-skin blend or wrong vertex revision | Compare exported simulation and visible vertices in one space | Same camera, time and body frame |
| Shadow detaches before the garment | Bounds, shadow mesh, motion vectors or lower tier | Isolate the shadow path and expand verified animated bounds | Camera and actual displacement |
| Cheap tier pops on close-up | State transfer, changed silhouette, missing anchors | Enter a matched pose, warm up then blend visible output | Same action phase and target position |

## Manage discontinuities and budget

### Decide what state should survive

| Transition | Preferred policy to evaluate | Test |
|---|---|---|
| Normal movement or a rotating support | Update positions, velocities and anchors in consistent coordinates | Stop and turn, then compare to a stationary support |
| Coordinate origin shift without physical motion | Transform both current and previous history coherently | No artificial impulse, relative offsets unchanged |
| Teleport, respawn or distant network correction | Rebase coherent state if supported, otherwise reinitialize to a safe fitted pose, reset invalid velocities and settle | Immediate sprint, camera cut and repeated teleport |
| Pause and resume | Stop the relevant simulation clock and synchronize attachments before resuming | No accumulated wind impulse or catch-up explosion |
| Off-screen suspension | Preserve or discard history under an explicit policy | Return directly to a close-up with a changed pose |
| Outfit swap or new body | Initialize the matching proxy, skin and transfer data, then swap visibility as one operation | Try an incompatible accessory and a failed load |
| Ragdoll or recovery | Move colliders with the current owner, constrain or suspend loose parts when needed | Repeat a hit during recovery and inspect the first controlled frame |

For a fixed shot record time base, frame range, initial state, garment and body revision, solver version, pin and material masks, collision settings, coordinates and cache correspondence. Include a pre-roll that starts clear of the body. Sample the first visible frame and the tail. A cache replayed at a different speed, on another body or after changing the shot needs review. Use stable names and checksums for dependencies. A separate runtime fallback remains useful if the cache is unavailable.

### Scale by visible contribution

Measure number of active characters, simulated points, constraints by region, colliders and contact pairs, self-contact, substeps, budgeted and actual solve time, mapping cost, memory and draw submissions. Compare the same crowded route with simulation disabled, one hero, all nearby actors and a camera turn. Report warm and first-use costs, the busiest interval and visible losses. The vertex count alone cannot predict the cost of layered contact.

Keep necessary neck, wrist and belt anchors stable. Simplify distant lining and accessories, reduce collision pairs, move from panels to helpers and then to a skinned variant as appropriate. A lower update rate may require compatible interpolation or different stability settings. Test entering and leaving each tier, especially during a fast turn. A crossfade between two individually valid poses can still take an intermediate vertex through the body. Measure the blend as well as its endpoints. Keep the gameplay collider, interaction reach, timing and primary silhouette consistent across tiers.

## Worked example the station raincoat

**Brief.** The worker must climb a step, reach the lever, pull against resistance, turn and stop. At close range the gloved wrist must clear the grip. At ordinary distance the two coat tails need to separate on a stride. The fallback has to keep the step visible. No target hardware or actual mesh is assumed.

1. **Pattern and body.** Fit the shoulder and sleeve on the specified body and underlayer. Place a vent through the back hem. Keep the yoke and cuffs fitted. Make separate tail regions with an intentional shared attachment at the waist. Check the open and closed coat over the same high step.
2. **Physical plan.** Simulate the lower panels only. Use an explicit waist attachment band and a graded transition. Represent pelvis and legs by fitted proxies updated after the final body pose. Provide a bounded clearance around the belt lamp. Check whether the lamp needs its own collider or can be moved slightly to avoid catching the tail.
3. **Diagnosis.** In a test turn, the fitted coat works but a hem point at 82 mm from an 80 mm thigh axis fails the desired 4 mm clearance. The probe is 2 mm outside the proxy and still misses the extra margin by 2 mm. Render thickness can consume the remaining gap. Determine whether the proxy follows the thigh, whether the pin can move out and whether the visible layer adds offset before changing stiffness.
4. **First revision.** If the physical point follows a valid trajectory but the lining crosses, remap the lining on the right panel and correct its offset. If the moving proxy itself is late, synchronize it. If the rest pose is infeasible, adjust fit or the boundary. Keep an unchanged comparison. Retest the exact sample and one held-out turn.
5. **Fallback and verification.** Prepare a skinned tail with a small driven swing that preserves step clearance. Use the same contact and event track as the simulated version. Check stillness, start, full stride, crouch, reverse turn, stairs, lever, impact, teleport, suspend and both detail changes. Run [the acceptance sheet](../templates/character-acceptance.md) and report which checks used synthetic data, imported assets or the target build.

For panel and mapping examples see [Epic's panel cloth overview](https://dev.epicgames.com/documentation/unreal-engine/panel-cloth-editor-overview). Treat it as one implementation. Use the [official documentation procedure](../../game-director/engine/engine-protocol.md) before prescribing controls, packages or renderer support in any project.

## Sources

Vaughan and Villanueva inform modeling, topology and export. Williams and Thomas and Johnston inform follow-through, timing and overlap. The linked cloth papers and official software documentation support the specialist methods. The panel specification, swatch protocol, sample arithmetic, raincoat and fallback ladder are original production exercises. See [source coverage](../SOURCES.md), [body and skinning](15-rigging-skinning-and-physics-animation.md) and [AAA production](../styles/aaa-3d.md).

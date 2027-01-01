# High-fidelity 3D production track

Use when the requested target is AAA-like surface fidelity, acting, environments and real-time presentation. Define quality through a repeatable shot, measured device performance and a sustainable asset pipeline. A single hero render can establish direction. It does not demonstrate that a game can sustain that standard.

For a broad request, pick one route through a real location and one action that joins disciplines. For a narrow request, go directly to the faulty handoff. Keep the source asset, imported representation, rendered image and target-device measurement distinct.

| Problem | Start here | Proof to bring back |
|---|---|---|
| Which lighting features matter? | [Light transport](../references/19-light-transport-and-atmosphere.md) | Separate material, light path and algorithm. Test one visible contribution at a time |
| Choose a rendering pipeline | [Pipeline and frame](../references/17-rendering-pipeline-and-performance.md) | Versioned configuration, comparison shot, fallback and device evidence |
| A digital human needs to act | [Face, materials and performance](../references/18-digital-human-performance.md) | One authored beat, second take, contact, relighting and tier check |
| The scene looks artificial | [Reference and calibration](#calibrate-the-look-before-producing-variants), then [lighting](#light-for-a-changing-camera) | A controlled comparison with a falsifiable cause |
| A world kit looks repetitive or breaks travel | [Environment](#build-the-station-as-a-system) | A grid-tested route with a second junction and a return pass |
| One object needs close inspection | [Hero prop](#take-a-hero-prop-through-the-pipeline) and [materials](#run-a-material-library) | Matched neutral and in-game views plus a reimport check |
| A moving person looks wrong | [Character handoff](#connect-the-person-to-the-environment) | Contact poses and a trace through skinning, physics and cloth |
| The shot misses its budget | [Performance](#performance-and-fallback-ladder) | Per-tier evidence, a one-variable comparison and first safe cut |
| A team needs a reproducible pipeline | [Production gates](#organize-production-and-acceptance) | A second asset built from the approved package |

The example throughout is **Rain Exchange**, an original station scene. The player follows a maintenance worker, reads a failing signal, and watches the worker pull a brake handle as a carriage rolls in. The route, dimensions and budgets below are design proposals. Actual compatibility, frame time and appearance need a build. Use the [engine procedure](../../game-director/engine/engine-protocol.md) for every version-sensitive part of the workflow.

## Define a representative slice

Choose one demanding route. For example, the player enters a wet station from daylight, passes a close speaking character, equips a tool, looks back through steam and sprints into a crowd. Include the nearest permitted camera, ordinary traversal and a poor visibility state. Define target devices, actual internal and output resolution, frame target, display mode, memory allowance and expected co-visible characters. Unknowns must be labeled.

| Evidence | Pass condition to agree | Failure to inspect |
|---|---|---|
| Neutral turntable | Proportions, scale and material identity hold under neutral light | Grading or a single pose hides shape errors |
| Hero interaction | Eyes, grip, lips, prop contact and cloth sell the intention at closest framing | Gaze misses partner, fingers pass through a handle, clothing collapses |
| Ordinary movement | Silhouette, equipment and actionable detail survive motion | Temporal blur, shimmering hair, shadow instability and late streaming |
| Crowded low tier | Critical threats, controls and identity remain legible within the agreed device budget | Visual fallback removes the gameplay cue or changes hit readability |
| Production proof | A second related asset moves through the same process at a recorded effort | A one-off asset relies on an unrepeatable manual fix |

### Translate a reference into a test

Define what “realistic” means for this project. A documentary reference may ask for plausible scale, restrained contrast and tool wear. A dramatic target may keep those materials but use improbable lighting to separate a face. A reference board earns its place when it changes an asset decision. Separate observation, inference and chosen exception.

| Reference question | Collect or measure | Apply to the station | Reject when |
|---|---|---|---|
| How large and how reachable? | A known span in the same plane, camera position, body and hand dimensions | Height and sweep of the brake handle, clear space for a boot | Perspective makes a short handle look long and the grip misses |
| What is it made from? | A clean and a used surface under more than one light direction | Enameled steel, exposed metal at a worn edge, rubber grip | A fixed bright stripe follows the grip when the light moves |
| What happened here? | Typical contact paths, rain shelter, maintenance order and drainage | Gloss changes in the palm zone, runoff below the hinge | All upward and protected planes receive identical dirt |
| What does movement reveal? | A matched shot before, during and after effort | Coat follows the pelvis, wrist clears the lever, feet hold the platform | The still is convincing but the body floats on commitment |
| What can be bent for play? | Timed approach from each legal camera | Keep one clear signal shape against steam | The only successful view is a promotional angle |

Use licensed, commissioned, captured or supplied material within its scope. Keep a source ID, owner, permitted use, subjects' permissions where applicable, restrictions on distribution, and the location of editable files. Separate approval for internal reference, reconstruction, likeness and distribution. If evidence is missing, use an original provisional asset and flag the dependency. Avoid embedding private captures in briefs going to outside vendors.

## Calibrate the look before producing variants

### Capture and compare

1. **Establish a reference frame.** For controlled capture, place a known length and a neutral gray and color chart under the same illumination as the subject. Record lens, distance, sensor or framing, exposure, white balance, light direction, weather, time and any polarization. Preserve a clean frame without the chart. For an existing image, mark unknowns. A gray patch in shade cannot calibrate a painted panel in direct sunlight.
2. **Separate shape from camera.** Match horizon, vanishing lines, vertical field of view, aspect ratio and camera height with boxes. Use several views when inferring depth. For a supplied photo with unknown cropping, compare ratios in a shared plane and give a range. Do not compensate for the wrong lens by stretching the object.
3. **Separate illumination from surface.** Examine broad form under diffuse light, then a smaller moving source for edge radius and highlight breakup. When controlled and appropriate, compare polarized and ordinary captures to separate reflection components. A photograph is evidence of the combined result. Extracted base color needs an explicit illumination and camera assumption.
4. **Build a neutral look-development scene.** Put a known-scale object, diffuse gray, chrome and roughness samples next to the work. Fix the lens, focus, light rig, exposure and output transform for comparisons. Use a broad source to judge value, a grazing source for normals, and a high-contrast environment for reflections. Save settings and one reference render. Avoid a new light rig for every object.
5. **Move into the game early.** Keep the same object and record the bright entrance, dim hall and wet platform with the game camera and normal exposure behavior. Compare on a still frame and in motion. The neutral scene isolates a cause. The game view decides acceptance. A deliberate art-direction exception needs a reason and a boundary.

### Maintain one color path

Record how each source enters the renderer, where lighting is computed, how the look is applied and which output transform reaches the display. For a typical physically based renderer a base color encoded in sRGB is decoded to linear values before shading. Data such as roughness, weights and masks must arrive as the numbers the shader expects. Never apply a camera color conversion to a normal map. Confirm primaries, transfer function, exposure, display target and any baked preview transform. Treat color textures and numeric channels separately even when a packing tool previews both as images.

A useful diagnostic patch is an encoded sRGB mid-gray of 0.5, approximately 0.214 in linear light. A numeric roughness mask of 0.5 should still represent 0.5 at the shader input for a direct mapping. Compare the decoded values before grading. If the material reads correctly but the final display is too dark, isolate exposure, display conversion, capture tagging and the viewing application. A screenshot of a graded highlight is a poor input for inferring reflectance.

A scene-referred pipeline such as [ACES](https://docs.acescentral.com/background/overview/) distinguishes transforms into a working space from a transform to the chosen output. Record the actual configuration and version. A renderer offering a filmic curve with a familiar name may implement only one part of such a workflow. For SDR and HDR, review the same framing on each supported output, including UI, fog, clipped highlights, shadow detail and a saved frame with its encoding identified. If only SDR was checked, label the HDR result open.

### Decide what earns the close-up

Rank components by nearest projected size, motion, unique identity, deformation, frequency and interaction. A moving edge against a bright opening can dominate a static surface occupying more pixels. Keep silhouette in geometry, use surface relief where changing light reveals it, and let fine variation converge under filtering. A small face at dialogue distance can deserve expensive eyelids. An unseen underside might need only a cheap material yet still require collision or shadow closure. Confirm every cut under reflections, alternate outfits, damage and legal camera paths.

## Allocate detail from projection and use

For a screen-parallel 1.8 m actor 12 m down the camera axis, a 1080 px viewport with 50° vertical field of view gives about 174 displayed pixels of height. At 3 m the same figure projects to about 695 px. Near dialogue or separate first-person arms may require a dedicated treatment. Use [the projection helper](../scripts/art_budget.py) and verify actual pose, crop and resolution. A close camera needs better deformation, eye response and edge quality as much as more texture detail.

An **illustrative** starting plan for a test hero could allow 65,000 triangles for the clothed body including head, 15,000 additional triangles for carried gear, two 2048² material sets, a separately measured hair solution and a lower-detail crowd variant. A matching environment could start with reusable trim sheets, tiled structural material and unique detail on the ticket machine. These are planning examples, not industry targets. Count actual section splits, transparent passes, shadows and animation cost. If the selected target fails, change the plan before ordering a whole cast.

### Memory example with explicit assumptions

For one 2048² texture encoded as 16 bytes per 4 × 4 block, the base level is 512 × 512 × 16 = 4,194,304 bytes. A full mip chain down to 1 × 1 is 5,592,432 bytes, about 5.33 MiB under whole-block sizing. Three such maps across two unique sets are roughly 32 MiB if fully resident. This excludes driver alignment, streaming duplicates, render targets, mesh data, animations, intermediate source files, shared materials and any additional maps. At 4 bytes per uncompressed texel the same base level alone is 16 MiB. Specify actual platform format and residency.

Run `python scripts/art_budget.py texture 2048x2048 4x4-16 --mips` from game-art. A rough 4/3 multiplier is useful for large square uncompressed textures. Thin rectangles and tiny block-compressed mips can deviate. Measure the actual package, peak runtime memory and streaming behavior separately.

## Production sequence and stop conditions

1. **Reference and rights.** Establish scale, lens and light conditions where possible. Collect material, wear, tool use, anatomy and movement references for separate questions. Record permissions for scans, likenesses, textures and capture. Review an original shape and silhouette before expensive processing.
2. **Primary forms.** Block skeleton proportions, weight, functional contacts, silhouette, negative space and equipment reach. For architecture lock floor levels, door clearances, traversal metrics and structural load. Review in motion at the target camera. Stop if the pose or route fails.
3. **Secondary construction.** Add seams, panels, muscle and fat masses, fastening methods, compression and functional wear. Check thickness at cuffs, panel edges and openings. Define what deforms, simulates, detaches or stays rigid. Review extreme poses before microdetail.
4. **Runtime mesh.** Retopologize according to deformation and silhouette. Verify normals, smoothing, triangulation, joint loops, seam strategy, tangent agreement and UV coverage. Keep sufficient padding at the lowest intended mip. Use controlled bake groups and cage distances. Inspect waviness, gradients, mirrored seams, missed rays and material IDs in neutral light.
5. **Material calibration.** Separate base appearance, normal detail, roughness, metalness and occlusion. Use the workflow expected by the renderer. Treat color and data textures appropriately. Test dry/wet, direct/indirect and bright/dim views. Paint wear where people and materials interact. Uniform edge noise makes unlike surfaces look identical.
6. **Acting and secondary motion.** Test shoulders overhead, elbow compression, head turns, eyelid contact, speech extremes, eye focus, gripping, climbing and outfit variants. Capture foot slip, cloth intersection and hair silhouette at speed. Reserve simplified movement or stable proxies for lower tiers. A face can be convincing in a still while losing its intention between expressions.
7. **Integration.** Publish a versioned source, runtime export, import settings, dependent materials, collision, animation hooks, variant rules, LODs and an automated or manual inspection route. Validate the exported result in a clean scene and in the dense slice. Verify save compatibility if asset identifiers affect persistence.

## Build the station as a system

### Validate the route in graybox

Carry the gameplay metrics into the environment. Use movement speed, capsule extents, stopping distance, step and slope limits, traversal reach, companion spacing, door sweep, camera orbit and near-plane clearance from the project. Reserve space for a failed attempt, an assist and a reverse approach. If those values are undecided, keep a visible metric rig in the working scene. A gap that a modeling camera can pass through can still trap a player or a shoulder camera.

For an illustrative test, the doorway has 1.4 m clear width before trim. Adding 0.12 m pilasters on both sides leaves 1.16 m. Two actors each needing 0.60 m cannot pass side by side even before clearance. Keep the trim outside the usable opening, increase the module, or choreograph a single-file passage if the game permits. Walk an equipped pair both ways with doors opening, then test the camera near the frame. Preserve the tested opening as a named kit constraint.

Block the entrance, waiting hall, platform and service alcove first. From the entrance, the silhouette of the signal identifies the destination. A diagonal rail leads to the worker. A deep value break behind the moving handle signals the action. Test the route in flat materials with the sign text removed. Turn around and verify the exit is equally clear. If the landmark disappears behind a required crowd, move its large shape before adding animation or glow.

### Prove the kit on a second junction

| Piece family | Contract | Test assembly |
|---|---|---|
| Structure | Bay dimensions, elevation datum, pivot on a common corner, socket forward and up | Close a rectangular loop, stack a second floor, inspect inner and outer corners |
| Openings | Clear volume, hinge axis, handle point and navigation state | Open from each side with a companion, verify collision after closing |
| Surfaces | Edge profile, trim orientation, UV scale, blend channels and baked-light needs | Join two independently authored panels under grazing and dim light |
| Services | Pipe radii, connector plane, bend radius and head clearance | Route across a bay, reverse, add an end cap and pass a camera underneath |
| Transitions | Steps, platform edge, threshold, slope and drainage | Sprint, stop, backpedal and load the neighboring segment |
| Landmark or exception | Unique read from several approaches, attachment to shared structure | Swap an ordinary bay back in and check that no invisible blocker remains |

Pick a local grid that fits the authored metric. With a 0.25 m grid, a 3 m bay spans 12 cells and a 1.5 m half-bay spans six. Model snapped endpoints and reserve fractional detail for trim. Keep a pivot diagram and export orientation with the kit. At the second junction vary the sightline, height, traffic and light, while retaining the tested interfaces. Build one small awkward corner before committing to all variants. Check for light leaks, duplicate faces, z-fighting, negative scale, gaps behind bevels and accumulated pivot error over a long run.

### Assign detail by reuse

Use **tiling surfaces** for broad repeating structure, **trim sheets** for shared edge profiles and directionally repeated moldings, **decals** for localized markings, **vertex blends** for broader surface transitions and **unique maps** for meaningful close inspection. Match texel density at adjoining surfaces unless the exception is intentional. A vertex mask cannot resolve a sharper border than the supporting geometry and interpolation allow. For a fine tide line on a coarse wall, use a texture mask or a decal and inspect projected stretch, clipping and overlap.

Give a trim sheet a labeled strip map with scale, material family, normal orientation, ends, padding and intended repetition direction. Test the narrowest stripe at a distant mip and on a rotated piece. Keep material declarations consistent across variants. If an arrow decal is the sole navigation cue, verify it survives streaming, occlusion, damage state and the cheapest tier. Anchor navigation in large form before layering details.

Group props by the activity that produced them. A tool rack, a missing wrench and a handprint near the jammed lever tell one story. A pile of unrelated props creates search noise. Place an interaction proxy first, add traces of use along plausible paths and keep maintenance clearance. Remove one group and replay the route. If the decision reads sooner, move that group to the pause area. Maintain a distinction between decorative handles and usable ones at all tiers.

### Integrate scans without importing the capture conditions

A scan is an input with limitations. For a weathered pier stone, plan overlapping photographs with coverage of sides and recesses, steady illumination and a physical scale. Check focus, moving shadows, reflective patches and ownership at capture. Align images, reconstruct, inspect omitted surfaces and scale against an independent measure. Mask moving people or props according to permission and the capture plan. Re-shoot missing critical regions if possible. Mark reconstructed undersides as authored.

Keep a high-resolution source and a cleaned working copy. Remove floaters, repair holes, make the base seat on the module, distinguish permanent color from illumination and remove unwanted baked lighting before authoring the relightable surface. Compare a rotating light and a rotated object. A fixed shadow on the stone under a reversed key indicates residual capture lighting. A flattened cavity can mean too much was removed. Rebuild roughness and exposed material behavior from reference. Generate the runtime representation, collision, scale and fallback together. See the [photogrammetry workflow](https://unity.com/blog/engine-platform/photogrammetry-real-world-objects-into-digital-assets) for a production example. Verify current tools before relying on specific features.

### Terrain, foliage and boundaries

Establish macro slopes and drainage, then paths and playable cover, then the material transition from ballast to soil. Fix collisions and line of sight before scatter. Constrain placement by slope, water exposure, traffic and maintenance. Seed procedural placement for repeatable review and keep an exclusion volume around signals, grips, traversal points and rescue routes. Inspect the navigation and physics representation separately from the rendered terrain, including holes, tile seams and distant collision.

Build a plant family with a recognizable silhouette, variation in age and credible support. Use restrained wind with coherent root attachment. Test thin leaves at grazing angles, against sky, under temporal reconstruction and in shadow. A cheaper distant version can have fewer moving layers, a simpler shader or an impostor. Compare projected coverage, shadow cost, overdraw and popping while turning. An alpha-heavy distant card can cost more than a compact mesh. Preserve the approved occlusion of anything used for cover. Test the instant new cells stream in and again when turning back.

## Take a hero prop through the pipeline

The brake lever is a useful vertical slice because it combines a hard-surface asset, a hand, a physical hinge, sound, a gameplay event and changing reflections.

1. **Define the mechanical contract.** Place the shaft center, rest stop, engaged stop, grip socket, finger clearance and interaction volume. Make a box and cylinder version with a real pivot. Animate the sweep. Record the hand pose relative to the moving grip. Decide which simulation state authorizes the brake and where the handle remains after an interruption.
2. **Author the source.** Separate fixed base, rotating arm, rubber grip and small fastening hardware. Choose edge widths from manufacturing, material and viewing distance. Shape the silhouette and the worn bevels that catch a moving light. Keep the contact surface smooth enough for the glove. Capture the clean state before wear and protect a version of the approved mechanism.
3. **Make the runtime mesh.** Spend geometry on moving boundaries and close silhouettes. Keep parts that move independently addressable. Check the pivot after export, consistent tangent space, normals, triangulation and thin edges. Test the lowest intended detail level with the same grip and event. A cheaper handle that rotates around a new center fails even if its triangle count is ideal.
4. **Lay out surfaces.** Use a checker to inspect scale, packing and distortion. An example 0.5 m long visible strip occupying 512 texels along its length has 1,024 texels per meter in that direction. At mip level two it has roughly 256 per meter. Check across the strip too. Align brushed material direction. Reserve unique space where handling differs. Avoid mirrored lettering and asymmetric grease repeated on the opposite side.
5. **Bake deliberately.** Match high and low parts by group and isolate close pieces where projection could cross. Use a cage that reaches the intended bevel without hitting the bracket. Keep a small reference patch with a sharp edge, a curved grip and a UV seam. Compare a flat normal, the bake, and a fresh import under a moving light. If the flat version already waves, fix the low mesh or its normals before repainting the bake.
6. **Build wear from use.** Start with intact paint. Expose metal at a credible edge, keep rubber a separate surface, vary its roughness under the palm and let runoff follow gravity from the hinge. Reserve the brightest moving highlight for a shape that helps locate the grip. A wear mask should not scatter identical silver lines across wood, paint and rubber.
7. **Review and round-trip.** Play a neutral turntable, a hand close-up and an ordinary approach under dry and wet conditions. Save the lever engaged, re-open, release it and reimport an unchanged source. Confirm identifiers, collision, grip, socket, material assignments and the single event. If the levering hand travels through a neighboring panel, resolve the spacing before revising the fingers.

For exact retopology, UV and transfer steps use [the 3D guide](../references/11-3d-modeling-and-asset-pipeline.md). Carry the disputed physical dimension and the first failing stage with any request for a correction.

## Connect the person to the environment

Give the worker a job, a recognizable stance and a reason for each layer. A short raincoat with a split back clears the steps. A reinforced glove changes grip clearance. A lamp hangs from a rigid belt attachment. Record the reference pose and working distances for the unencumbered body, the clothed body and the equipped variant. Match the foot plane to the actual platform, including boot sole. Record which hand is free, how the other stabilizes the action and where the worker looks before the lever moves.

| Gate | Shared artifact | Rejection case | Specialist path |
|---|---|---|---|
| Form | Scaled proxy, face and hand studies, garment envelope and reach test | A longer sleeve hides a hand too short to grasp the lever | [Human modeling](../references/14-character-modeling-and-anatomy.md) |
| Deformation | Skeleton map, bind transforms, weight diagnostics, bend and expression set | A correct pose in the authoring tool collapses after influence reduction | [Skinning and physical animation](../references/15-rigging-skinning-and-physics-animation.md) |
| Wardrobe | Pattern, seam and support map, collision proxies, animated fallback | The coat rests correctly but crosses the thigh on a turn | [Clothes and cloth simulation](../references/16-garment-modeling-and-cloth-simulation.md) |
| In-game action | Time-coded contact and release, rollback state, high and low tiers | A simulated cuff triggers the brake twice or blocks the warning | [Character acceptance](../templates/character-acceptance.md) |

Make the hero a benchmark for reuse. Try the same skeleton on a shorter worker, the coat over a bulkier underlayer and the action on a moving support. Preserve semantic contacts, adjust the reach or stance, and provide a fallback when a character cannot perform the interaction. A facial close-up needs eyelid contact, stable gaze, mouth closure and a material response that holds under the platform's changing light. For crowd work verify which of those details remain readable before duplicating hero costs.

## Run a material library

Create a small set of material families whose parameters and behaviors are shared. Keep opaque painted surfaces, layered wet surfaces, fabrics, skin, hair and translucent panes distinct where shading or ordering differs. Use parameterized instances for repeatable changes. Before adding a switch to a shared master, count actual variants built and tested on each target. A single giant shader can make a local change expensive to compile, test or use on an inexpensive asset.

| Contract field | Example for the lever | Audit |
|---|---|---|
| Family and IDs | Opaque painted metal with stable base, arm and grip slots | Check after reimport and in all lower variants |
| Color and data | Color in declared sRGB, normal and masks sampled as data | Inspect channel views and a known patch |
| Packed maps | Example R occlusion, G roughness, B metalness with shader agreement | Test constant red, green and blue separately. Check defaults for missing channels |
| Surface model | Intact paint dielectric, bare metal conductor, rubber dielectric | Compare the response of each material under the same neutral rig |
| Detail layers | Base, wear, grime, wetness and optional fine normal | Toggle one layer at a time, check the lower mip and cut order |
| Exceptions | Custom gripping zone for a close shot | Record owner, allowed range, cost and fallback |

Use [material and PBR guidance](../references/12-materials-pbr-and-tech-art.md) for map conventions and reference ranges. In a common metalness workflow a nonmetal's normal-incidence reflectance often lies around 0.02–0.05 in linear units. This is a specular property. It is not a minimum base color, a roughness value or an encoded byte. Review measured exceptions against the actual shader. For example [Filament's material documentation](https://google.github.io/filament/main/materials.html) describes one renderer's parameterization. A different renderer can map a similarly named slider differently.

Run a consistency pass on an array of related objects under shared light and exposure. Compare the same material across a large panel, a handle and a distant prop. Check scale and orientation of fine normals, directional scratches, roughness range, occlusion and transitions between layered materials. On wet surfaces distinguish a water film, absorbed moisture, droplets and a standing puddle. Test the dry baseline first. A uniformly darkened base color plus low roughness everywhere will miss the dry sheltered edges, depth and changing reflections that explain the rain.

## Light for a changing camera

Set the actor, signal and walkable edge with large values first. Choose the motivated sources in the scene, then test whether they support the intended hierarchy. An overhead roof blocks sky, a wet platform reflects the opening, a passing train changes both. Record what is **allowed to disappear** in silhouette and what remains actionable. Delay local fill and bloom until the basic source directions, material response and exposure are credible.

- **Reference the source.** A warm practical might begin near 2,700–3,400 K, daylight near 5,500 K and a cool overcast reference around 6,500–7,500 K. These are illustrative source comparisons adapted from a [color temperature table](https://learn.foundry.com/modo/16.1/Content/help/pages/shading_lighting/lights/light_material.html). White balance, spectra, bounce and the display affect appearance. Kelvin alone does not set brightness, tint or the final color. Match the reference and record exposure before shifting hues.
- **Choose indirect lighting by what changes.** Baked indirect light can give stable interiors with predictable runtime cost in exchange for build time, storage, UV requirements and limited response to change. Dynamic indirect light can follow moving geometry, weather and time of day at the cost of trace quality, noise, temporal behavior and target-specific constraints. A hybrid may use a baked static structure plus a supported dynamic response for the worker. Check light leaking, moving shadows, double contributions and the dark carriage entering a bright volume.
- **Control adaptation.** Establish a fixed-exposure baseline, then record an ordinary approach and an abrupt turn with exposure behavior enabled. Log when the next threat first becomes legible. If adaptation hides the signal until after the choice closes, constrain the transition or restore local value contrast. Check when the camera points at the sky and immediately back toward the lever.
- **Check what the reflection knows.** Rotate the camera until the reflected source leaves the frame. Compare screen-space, local capture and supported traced alternatives. A local cubemap can have wrong parallax, a screen trace can lose off-screen information, and tracing carries cost and fallbacks. Keep a stable highlight and readable floor boundary under the cheapest supported method.
- **Use atmosphere for depth.** Compare the same silhouette with dry air, thin steam and the maximum weather state. Reduce density or stacked light shafts where they flatten foreground contrast. A passing cone of steam must not become a mandatory blind input. Check temporal trails after camera cuts and behind moving limbs.
- **Plan transitions as shots.** Record dawn, bright day, rain at dusk and night with the same framing. Test intermediate states and both directions of a transition. Interpolate light intensity and sky consistently with exposure and wetness. Preserve where water collects and how it dries. Sudden changes in probes or visibility can be more disruptive than a slightly simplified sky.

If the scene looks synthetic, toggle the grade, then isolate the largest mismatch under neutral light. Perfectly sharp edges suggest missing bevels or wrong scale. Floating feet suggest support, shadow or timing. Uniform response suggests material or transfer errors. Sparkle calls for filtering and temporal checks. Restore layers one by one. A new cinematic grade is a poor fix for any of those underlying problems.

## Performance and fallback ladder

Measure frame times after warm-up and through first use. Report device, camera, internal/output resolution, quality tier, scene load, sample duration, median and high-percentile CPU/GPU time, peak memory and recurring hitches. A 60 fps budget is about 16.67 ms. A mean below budget can coexist with perceptible spikes. Check frame pacing and streaming separately. Do not sum overlapped CPU and GPU durations into a fabricated frame time.

| Suspected limit | Hold constant and compare | First downgrade that protects play |
|---|---|---|
| Skinning or animation | Same crowd and camera, vary update detail on distant figures | Simplify distant rigs and secondary bones while retaining attack timing |
| Hair, fog or particles | Compare pass time and affected screen area | Simplify layered transparency and distant effects, retain decisive silhouettes |
| Texture residency | Repeat a fast turn and level boundary after cold and warm starts | Prioritize visible key surfaces, reduce distant unique sets and check mip transitions |
| Shadow or reflection cost | Toggle only the expensive contribution on the same route | Reduce secondary lights and distant shadow coverage, retain contact and navigation |
| Submission or geometry | Compare visible sections, instance grouping and detail tiers | Reuse compatible pieces and simplify distant outlines after checking culling |

Set transitions by measured screen impact, cost and stability. Check a slow zoom both ways, camera cut, sprint and first encounter with an uncached object. Preserve interaction silhouettes, contact and essential UI at every tier. If an ambitious approach fails the device or team budget, present a narrower high-quality area, a different rendering strategy or a reduced visible cast with explicit consequences.

### Profile a route, including first use

Use a fixed input or recorded camera path and freeze the variables you can. Repeat cold entry separately from warm loops. Mark the first reveal, crowd crossing, first wet material, high-speed turn and transition back to daylight. Track frame intervals, CPU and GPU passes, shader or pipeline preparation, animation, simulation, submission, transfers and residency. Report sample count and how percentiles were computed. Treat a single slow frame at a reproducible event as actionable even if it disappears in a percentile.

| Device, tier, build and route | Internal → output, rendering options | Target frame interval and headroom | CPU, GPU and displayed interval distributions | Resident / peak bytes and streaming delay | Crowd, simulation and sections | First reversible cut and evidence |
|---|---|---|---|---|---|---|
| Minimum supported | | | | | | |
| Typical | | | | | | |
| Highest or optional capture | | | | | | |

Track triangles and vertices after splits. Estimate submissions from visible sections, participating passes and view count, then inspect actual batches, culling and instancing. Count shadow, depth and secondary views. A shared material may still issue multiple draws. Use a shader complexity view as a lead and profile the pass on target. If lowering internal resolution helps, isolate expensive pixel work and bandwidth. If CPU time dominates with a crowded scene, compare a constant pose, reduced animation updates and fewer distinct sections separately.

Set level of detail (LOD) by projected error. Preserve the lever pivot, grip and switch outline across variants. Test entering and leaving thresholds with hysteresis. A distant impostor can save geometry while losing parallax or increasing transparency cost. A virtualized geometry system such as [Nanite](https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine) can change cluster selection and streaming. Check current material, deformation, platform, collision and fallback support for the actual project. It does not budget shader, cloth, visibility or memory for you.

For a streaming lead estimate, multiply fastest approach by measured request-to-ready delay and add turn or visibility margin. At 8 m/s and 0.75 s that is 6 m before margin. Test an instant camera cut where distance provides no warning. Keep a resident, readable substitute. Verify whether aggressive prefetch evicts the next room or raises peak memory beyond the tier. Repeat while re-entering from the opposite direction.

## Organize production and acceptance

**Asset brief.** Use the [asset sheet](../templates/asset-spec-sheet.md) per family. A tracker row should identify an asset's function, owner, dependency and last approved evidence. Keep provisional budgets separate from measured costs.

| Stable ID / revision | Use and nearest shot | Units, pivot, interfaces | Dependencies and rights | Cost target / measured | Owner, gate, next proof | Fallback and restore revision |
|---|---|---|---|---|---|---|
| station/brake/arm · example | Moving glove close-up | Hinge at base, moving grip socket | Arm alloy, wet mask, mechanic skeleton | Proposed, awaiting build | Tech artist, test grip sweep | Simple rigid arm, approved graybox |
| | | | | | | |

Use the project's naming and source-control conventions. An example lineage is `station/brake/arm/source` → `station/brake/arm/export` → stable runtime ID with variant and revision metadata. Keep heavy editable files in the team's authorized binary versioning system, using locking for nonmergeable assets where available. Track dependency versions, import recipes and a reproducible build. Avoid submitting caches, raw private scans and unrelated work. Try a clean checkout with the intended permissions before promising an external handoff.

**Review gates.** Record pass, fail or unverified alongside the evidence. Combine gates on a small team when the same pass proves multiple things.

| Gate | Demonstration | Reject or narrow scope if |
|---|---|---|
| Graybox | Walk the route at scale, operate the hinge and recover after interruption | A legal approach, socket or camera cannot fit |
| First look | Neutral and game light, one wet transition, a working lower variant | The material only works in one light or the cheap version loses the cue |
| Deformation | Reach, step, grasp, turn, fallback and costume change | The action depends on a fragile camera or a missing corrective |
| Content final | Stable export, clean bake and channels, provenance, reimport and dependency check | Reimport changes IDs, bounds, tangent basis or poses unexpectedly |
| In-engine approval | Cold and warm route on target, one constrained tier and an input regression | The timing, memory, performance or readability target fails |
| Repeatability | A second related asset completed from the packet with measured turnaround | Delivery relies on an undocumented personal scene or hidden dependency |

An outsourcing packet includes the approved anchor asset where sharing is permitted, scale and axis sample, camera file, naming rules, textures and channel conventions, editable deliverables, tier table, deformation clips, rejection examples and revision process. Ask for one representative return before multiplying orders. Track review time, fixes, integration and re-export time in the estimate. Keep approvals, licenses and private source access separate from the visual brief.

Automate stable checks at export or import where the project supports them. Compare expected IDs, positive dimensions, module spans, pivots, relative material paths, missing maps, triangle and section limits, density of marked UV regions, required detail levels, influence counts, unsupported bone references and stale collision. For skins start with [the export check](../templates/character-acceptance.md#inspect-a-skin-export). Surface violations with asset, revision, field, expected unit, observed value and an example element. Avoid automatic repair on a source asset. Human review still owns acting, believability and whether the route is readable.

## Handoff

Use [asset specification](../templates/asset-spec-sheet.md), [character design](../references/05-character-design.md), [3D pipeline](../references/11-3d-modeling-and-asset-pipeline.md), [technical art](../references/12-materials-pbr-and-tech-art.md) and [lighting](../references/10-lighting-and-mood.md). For each sign-off distinguish a target, a measured result and any untested fallback. Look up engine-specific systems in [current official docs](../../game-director/engine/engine-protocol.md).

## Sources

McDermott, *The PBR Guide*, parts 1–2 on physical behavior and material workflows. Villanueva, *Beginning 3D Game Assets Development Pipeline*, stages covering modeling, baking, materials and export. Vaughan, *[digital] Modeling*, chs. 7–10. 3dtotal, *Anatomy for 3D Artists*, anatomy and sculpting sections. Akenine-Möller et al., *Real-Time Rendering*, 4th ed., sections on shading, texturing, acceleration and pipeline optimization. Targets and route are original examples.

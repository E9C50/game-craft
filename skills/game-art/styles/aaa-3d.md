# High-fidelity 3D production track

Use when the requested target is AAA-like surface fidelity, acting, environments and real-time presentation. Define quality through a repeatable shot, measured device performance and a sustainable asset pipeline. A single hero render can establish direction. It does not demonstrate that a game can sustain that standard.

## Define a representative slice

Choose one demanding route. For example, the player enters a wet station from daylight, passes a close speaking character, equips a tool, looks back through steam and sprints into a crowd. Include the nearest permitted camera, ordinary traversal and a poor visibility state. Define target devices, actual internal and output resolution, frame target, display mode, memory allowance and expected co-visible characters. Unknowns must be labeled.

| Evidence | Pass condition to agree | Failure to inspect |
|---|---|---|
| Neutral turntable | Proportions, scale and material identity hold under neutral light | Grading or a single pose hides shape errors |
| Hero interaction | Eyes, grip, lips, prop contact and cloth sell the intention at closest framing | Gaze misses partner, fingers pass through a handle, clothing collapses |
| Ordinary movement | Silhouette, equipment and actionable detail survive motion | Temporal blur, shimmering hair, shadow instability and late streaming |
| Crowded low tier | Critical threats, controls and identity remain legible within the agreed device budget | Visual fallback removes the gameplay cue or changes hit readability |
| Production proof | A second related asset moves through the same process at a recorded effort | A one-off asset relies on an unrepeatable manual fix |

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

## Handoff

Use [asset specification](../templates/asset-spec-sheet.md), [character design](../references/05-character-design.md), [3D pipeline](../references/11-3d-modeling-and-asset-pipeline.md), [technical art](../references/12-materials-pbr-and-tech-art.md) and [lighting](../references/10-lighting-and-mood.md). For each sign-off distinguish a target, a measured result and any untested fallback. Look up engine-specific systems in [current official docs](../../game-director/engine/engine-protocol.md).

## Sources

McDermott, *The PBR Guide*, parts 1–2 on physical behavior and material workflows. Villanueva, *Beginning 3D Game Assets Development Pipeline*, stages covering modeling, baking, materials and export. Vaughan, *[digital] Modeling*, chs. 7–10. 3dtotal, *Anatomy for 3D Artists*, anatomy and sculpting sections. Akenine-Möller et al., *Real-Time Rendering*, 4th ed., sections on shading, texturing, acceleration and pipeline optimization. Targets and route are original examples.

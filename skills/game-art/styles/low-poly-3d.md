# Low-poly 3D production track

Build the silhouette, planes and motion that carry the idea at the gameplay camera. Count actual imported triangles, split vertices, material sections and draw cost together. Low geometry alone does not guarantee a coherent style or a fast frame.

## Agree on the visual rules

For a hillside courier game, try broad planar forms, a dominant sloping roof direction, muted terrain groups, brighter handholds and a single high-contrast mail pennant. Let chipped corners and leaning posts show use. Omit dense micro-wear and scattered sparkles. Test an early morning view and a rainy dusk view. If the package blends into the character, change its silhouette or the surface behind it before adding another saturated hue.

| Decision | Illustrative starting point | Revisit when |
|---|---|---|
| View and scale | Orthographic, 12 world units high at 720 px. One unit represents one meter | Camera zoom, a tall actor or a slope changes projected size |
| Main figure | 1.6 units tall, about 96 px when screen-parallel. Prototype near variant around 2,400 triangles, one main material | Bent hands collapse, rotations look boxy or crowd performance misses budget |
| Repeated prop | 360 triangles near, 140 middle, 40 distant | An outline pops or the transition saves no measurable cost |
| Palette and finish | One shared color palette, matte surfaces, a controlled edge highlight on metal | Highlights crawl in motion or a color serves two conflicting functions |
| Environment kit | 1-unit grid, corner pivots, 0.5-unit fillers, separate simple collision | A complete loop will not close or characters snag at seams |
| Frame target | 60 fps means about 16.67 ms per frame, measured on named hardware | Worst busy view or sustained device conditions miss the target |

These are test inputs. A different camera, player count, lighting solution or hardware class can justify a different allocation.

## Author a representative set

1. **Block three related props.** Try a mailbox, a gate and a handcart. Repeat a design trait, such as an inset handle and clipped top plane. Make their interaction zones visibly different. Stage each beside the actor and against the sky, the ground and a similar neighbor.
2. **Spend geometry where the outline changes.** Add segments to a turning wheel or a profile-facing handle before a hidden flat back. Test a small bevel where a key light should travel. At a screen radius R a regular n-sided circle has a maximum edge-to-arc error of roughly R × (1−cos(π/n)). At R = 20 px an octagon deviates about 1.52 px and a 12-sided ring about 0.68 px. Decide whether the visible facets are intentional. The estimate omits perspective distortion and slanted views.
3. **Set the shading grammar.** Hard edges emphasize flat planes. Selective smoothing can keep faces, limbs or a turned handle supple. Weighted normals may protect broad planes on beveled props. Check the exported triangulation and tangents under a moving light. A smoothing split, material boundary or UV seam can create additional runtime vertices. A flat look should be a choice rather than a broken normal.
4. **Pick color storage.** Vertex colors are compact when vertices support the intended boundaries. Interpolation can bleed across a hard transition. A shared palette texture can align many assets but needs spacing, stable sampling and mip tests. A small atlas gives finer motifs at the cost of authoring and memory. Match color-space handling across the import path. Avoid an unnecessary unique material for every swatch.
5. **Test deformation early.** Use extra loops where elbows fold, shoulders rotate and knees bend. Keep rigid objects separate when a hinge is sufficient. Check compression, extreme poses, shared skeleton scale, attachments and planted feet. A bulky mitten still needs a credible grip.
6. **Assemble the kit.** Normalize units, axes and pivots. Build a closed courtyard, a height transition and one irregular junction. Verify backfaces, overlapping coplanar surfaces, gaps, collision and snapping in the runtime view. Decorative grass should not create an invisible barrier.

## Budget the scene as seen

For the courier example, a visible set with 12 figures at 2,400 triangles, 80 mid props at 140 and 40 distant props at 40 totals 41,600 submitted triangles for a simple single pass before terrain, shadows, repeated passes and hidden work. An asset viewer's triangle count is only an input. Inspect the actual frame for extra sections, duplicate passes, animation cost, transparency and costly per-object state.

Use screen coverage to select level of detail (LOD). Try transitioning the prop below 70 px and 28 px height and use a small return margin so camera tremor cannot flip it each frame. Preserve handles, interaction silhouettes, color blocks and contact shadows. Check the lowest tier from above, below and the nearest permitted zoom. A distant outline may deserve more triangles than a nearly flat foreground panel. The transition criterion is visible loss against measured saving.

**Performance triage.** Hold the camera and replay the same movement. If a lower pixel count helps substantially, investigate shading or fill. If many duplicate props cause trouble even with cheap shading, inspect submission and state changes. Test sharing the mesh and material, compatible instancing, or combining pieces that are normally visible together. Over-large combined meshes may defeat culling. If the slow case happens while characters move, isolate rig evaluation and skinning. Preserve the cause and result of every comparison.

## Review the intended style

- [ ] The silhouette reads at minimum size with flat neutral material. Deliberate plane changes survive a moving light.
- [ ] The same shape family appears across the cast and environment. Critical characters still separate from similar props.
- [ ] Test the largest equipment variant in an extreme pose and inspect contact and collision in the actual build.
- [ ] Count exported triangles, vertices, sections, visible instances and memory by tier. Measure transitions, overdraw and frame-time distribution.
- [ ] Deliver an [asset sheet](../templates/asset-spec-sheet.md) showing source and import versions, axes, scale, pivots, normals, palette, LOD triggers, collision and sign-off route. Use the [3D pipeline](../references/11-3d-modeling-and-asset-pipeline.md) and [materials](../references/12-materials-pbr-and-tech-art.md) for rework.

## Choose a plane language that survives a production kit

Low-poly can mean hard-cut facets, smooth simplified volumes, flat graphic masses or a deliberate mixture. Write the intended relationship between shape, shading and motion before targeting a triangle count. The courier's face may need a soft cheek transition while the mailbox benefits from a broad lit top plane and a crisp front. A repeated direction of cuts or recognizable proportion can bind the two assets more effectively than a single universal smoothing rule.

Build a small **family board** for the courier, mailbox, gate, retaining wall, wheel, tree and rain shelter. Show each without a texture, in neutral light, then under the route's dusk light. Measure the silhouette at the smallest useful height. Annotate which planes define the object, which planes show direction, which moving piece signals interaction and which edges should never pick up a distracting glint. Simplification is a process of selecting these landmarks.

| Family | Protected geometry | Shading policy | First reduction | Failure to watch |
|---|---|---|---|---|
| Courier | Head, projecting satchel, gesture gap, boots, hand-to-handle contact | Broad cloth groups, selective continuous transitions at joints | Hidden folds, tiny buckles, secondary rig detail | A moving hand disappears into the bag |
| Mailbox | Roof cut, posting slot, raised flag pivot | Clear front and top planes with limited metallic edge | Hidden underside and interior decoration | Flag position changes or slot looks sealed |
| Gate | Hinge, latch, opening envelope and diagonal brace | Strong planar separation without noisy grain | Back trim that never enters an approved view | Opening reads as a solid wall |
| Cart | Wheel radius, axle height, handle separation | Deliberate facets at distance, stable shading on rotation | Inside spokes and hidden brackets | Faceted wheel bobs or changes speed visually |
| Tree | Crown masses, trunk lean, player clearance | Few grouped normals, contrast from the main path | Tiny branch tips, distant leaf layers | Jittering cutout leaves overpower the player |
| Shelter | Roof slope, entrance, visible support and footing | Quiet large faces with a readable sheltered side | Decorative rafters and distant fasteners | Light leaks or a false entrance appears |

Use a neutral material on the complete set. If the mailbox and house become identical silhouettes after removing color, change the slot, post or roof overhang. If a high-contrast satchel makes the character turn appear reversed, clarify attachment and facing. If a path is obvious only in one weather state, preserve its shape or local edge independent of the sky.

## Allocate geometry by projected error

A circular silhouette can be estimated using the midpoint difference between a circular arc and its inscribed chord. For a projected radius R and acceptable error e with `0 < e < R`, a regular polygon needs at least `ceil(pi / acos(1 - e/R))` sides under the simple front-facing circle approximation. Use radians. At R = 20 px and an error limit of 1 px, the result is 10 sides. Nine give about 1.21 px of error. Ten give about 0.98 px. The choice to show visible facets may justify a larger error. A rotating wheel may need additional sides to prevent a distracting pulse.

Work through a mailbox rather than distributing the same density across every face.

1. **Outline and use.** Place the roof at the desired angle, open a slot only as far as the camera can see it, give the flag enough area for its two states and put the actual hinge at the correct center. Replace small recesses with a value change if the camera never sees depth or an object entering them.
2. **Broad surfaces.** Compare one large flat face and a face with a deliberate fold. Keep the fold if a moving light reveals useful form. A broad face that relies on a nonplanar quad may break differently when triangulated. Select the diagonal intentionally and test the exported mesh.
3. **Bevels.** Begin with a single restrained bevel on a touched edge. If the highlight is narrower than a pixel at the review distance, test removing it, widening it or representing the edge with a controlled color strip. Avoid giving every distant block the same expensive bevel treatment.
4. **Inside and back.** Inspect the camera volume before dropping faces. An apparently hidden underside may be visible over a hill, in a second camera, through a reflection or in a shadow. Test the open state, damage state, photo mode and fallback if supported. Document assumptions.
5. **Collision and interaction.** Give the stationary base a simple stable shape. Give the moving flag its own pivot and an explicit interaction rule. Do not inherit dozens of tiny convex shapes from the decorative mesh. Verify the route with a carried item and a second actor.

The exported representation can contain more vertices than the modeling view suggests. A cube has eight geometric corners, but six hard-shaded faces can require 24 unique position-normal tuples before other splits, with two triangles per face and 36 indices. UV seams, colors, tangents and skin data can create additional distinctions. A hypothetical 32-byte vertex and two-byte index would use `24 × 32 + 36 × 2 = 840` bytes for those arrays alone. This excludes mesh metadata, alignment, multiple buffers, acceleration structures and memory copies. Inspect the importer and device before forecasting actual memory.

## Make shading do the intended work

### Compare three normal treatments

Create the same gate post with hard face normals, a selectively smoothed shaft and a beveled version with a controlled normal treatment. Rotate a directional light and then the object. Hard faces should break where the design requires. Smooth transitions should turn continuously without implying a melted box. A weighted normal approach can preserve a broad flat highlight on a beveled face, subject to the toolchain. Compare after export, negative scale correction, mirroring, normal-map import and a detail transition.

An unexpected diagonal on a large flat roof can come from nonplanarity, a split normal, differences in triangulation or a mismatched tangent basis. Inspect geometry, normals and untextured shading before editing a texture. A seam present only with the normal map enabled merits a separate tangent and UV check. A seam that appears only in a baked light may belong to chart padding or lighting resolution. A dark edge with no light change can be overlapping surfaces. Isolate the first failing representation.

### Pick a color system

- **Vertex color.** Useful for broad planes, fades along a slope or controlled variation on repeated assets. Interpolation requires appropriate vertices. A sharp transition sharing a single vertex may need a split or another representation. Confirm how the authoring tool and renderer encode values.
- **Palette lookup.** Useful for a small family of reusable colors. Verify sample positions, texture import, neighboring texels, filtering, mip behavior and palette variant changes. A coordinate at a swatch border can select a different material after reduction. A dedicated data lookup and a color texture have different encoding requirements.
- **Trim or atlas.** Useful for shared roof edges, warning stripes, serial marks and the mail emblem. Give separate islands sufficient padding at the smallest supported mip. Check repeated patterns at an angle and at distance. A shared atlas that forces a large texture resident for one small visible asset can be a poor streaming choice.
- **Unique material detail.** Reserve for the few distinctive objects whose role depends on it. If a new accent requires an additional draw section across hundreds of copies, compare a vertex channel, a shared lookup or a separate rare hero version first.

Run all three lighting situations. In overcast light, the plane rhythm must still describe form without a bright rim. At sunset, the pennant should remain distinguishable from warm roofs. Under night lighting, the actor needs enough broad separation to show a turn and a handoff. A controlled graphic ramp can serve the style better than a complex surface. Where the material is meant to look physically credible, test [the light path](../references/19-light-transport-and-atmosphere.md) on the simplified geometry.

## Keep motion and detail levels compatible

For the 2,400-triangle trial figure, consider a provisional allocation of 500 to head and hair masses, 600 to torso and coat, 480 to both arms and hands, 500 to both legs and boots and 320 to bag and strap. These sum to 2,400. Change the allocation after testing a speaking close-up, a carried parcel, a crouch, a sprint and a greeting. A hat seen against the horizon may justify moving triangles from a hidden coat panel. A hand that never fills the screen may still need a gap to identify the carried item.

Block the figure in a relaxed pose, then test the greatest bend before adding final detail. A low-density elbow can fold into a point. Add a ring that preserves the outside arc, adjust the pivot or use a deliberately rigid sleeve break. Test shoulder elevation, satchel collision and hand closure. A smoother joint that makes the mesh look inflatable may conflict with the plane language. Use [rigging and physical animation](../references/15-rigging-skinning-and-physics-animation.md) to choose between a weighting change, rigid segmentation and a corrective.

For an orthographic camera with a fixed vertical span, apparent height does not decrease merely because an object moves farther along the view direction. A distance-only detail switch can therefore simplify a prop while it still occupies exactly the same number of pixels. Drive transitions by projected significance, zoom, visibility and motion, or keep a single suitable mesh. In a perspective view, compare the projected heights before changing tiers.

A trial prop might reduce from its near representation below 70 px and return to it above 76 px. It might enter the distant representation below 28 px and leave it above 32 px. Test gradual approach, repeated motion inside both bands and a sudden cut. Check whether the implementation supports hysteresis or needs an authored policy. Inspect shadow, normal direction, pivot and socket alignment with every change. A cross-fade can hide a silhouette pop while briefly drawing both objects and introducing dither. Measure it. See [one engine's mesh detail guidance](https://docs.godotengine.org/en/stable/tutorials/3d/mesh_lod.html) for implementation context.

### Compare the full courtyard

In the sample crowd, reducing all 80 middle props from 140 to 100 triangles saves 3,200 triangles per simple pass, about 7.7% of 41,600. It does not establish a 7.7% reduction in frame duration. If the frame is limited by hundreds of individual submissions, grouping compatible repeated instances may matter more. If a translucent canopy fills the screen, fragment work may dominate. If twelve rigs update while off-screen, animation or transform work can dominate. Repeat the same camera and movement with a single changed factor.

Build a crowded uphill view and a downhill return. Compare cold and warm intervals, visible instances, actual imported geometry, material passes, shadow submissions, texture pressure and animation cost. Turn off a candidate improvement and confirm that the expected cost or artifact returns. Keep the cheaper version only if it preserves the character's facing, mailbox state, gate clearance, route and silhouette. Document the device, build, worst visible failure and untested situations in the [asset sheet](../templates/asset-spec-sheet.md). That gives the next artist a usable allocation and a reason to revisit it.

**Second-artist test.** Hand over only the family board, model sheet and import specification. Ask for a notice stand with one moving panel. Compare the new object's scale, cut direction, palette roles, interaction cue, collision, pivot and draw behavior beside the mailbox. If the artist must reverse engineer the first model, improve the kit instructions before commissioning another district. If the asset fits visually yet the notice panel adds an expensive material to every copy, change the shared construction rule and repeat the courtyard capture.

## Sources

Vaughan, *[digital] Modeling*, chs. 3 and 7–10, for reference, form and topology. Villanueva, *Beginning 3D Game Assets Development Pipeline*, modeling, UV and export sections. Akenine-Möller et al., *Real-Time Rendering*, 4th ed., geometry, visibility and optimization sections. Block, *The Visual Story*, chs. 4–6. All example budgets, geometric checks and style decisions are independent production guidance.

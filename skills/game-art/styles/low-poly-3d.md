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

## Sources

Vaughan, *[digital] Modeling*, chs. 3 and 7–10, for reference, form and topology. Villanueva, *Beginning 3D Game Assets Development Pipeline*, modeling, UV and export sections. Akenine-Möller et al., *Real-Time Rendering*, 4th ed., geometry, visibility and optimization sections. Block, *The Visual Story*, chs. 4–6. All example budgets, geometric checks and style decisions are independent production guidance.

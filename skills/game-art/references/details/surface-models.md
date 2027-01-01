# Surface models and lighting choices

[Surface types](#1-lightsurface-model--material-classes) · [Shader terms](#2-painters-light-anatomy--shader-terms) · [Workflows](#3-pbr-workflows-metalroughness-vs-specularglossiness) · [Surface state](#4-classify-the-surface-state-first) · [Detail](#5-detail-tiering-geometry-or-texture) · [Lighting](#6-baked-vs-dynamic-lighting) · [Render paths](#7-rendering-path-what-art-can-and-cant-do) · [Stylization](#8-stylized-shading-models)

Choose a material and lighting model for the target camera. Verify renderer-specific behavior with the [engine procedure](../../../game-director/engine/engine-protocol.md). Return to [the main guide](../12-materials-pbr-and-tech-art.md) for the working steps, checklist and chapter references.

## 1. Light–surface model → material classes

| Class | What light does | What the eye sees | How to author |
|---|---|---|---|
| **Opaque dielectric** (plastic, wood, stone, paint, fabric, most organics) | About 2–5% reflects colorless at the boundary. The rest scatters just under the surface and exits near where it entered, carrying the albedo color | Colored body with a neutral highlight. Strong reflections only at grazing angles | Metallic 0, albedo in base color, varied roughness |
| **Raw metal (conductor)** | Reflects most light. Anything that enters is absorbed, so there is no diffuse. Some wavelengths are absorbed selectively, which tints the reflection (gold reflects yellow) | No "body" color. Mirror metal shows no core shadow and simply reflects its surroundings | Metallic 1, reflectance color in base color (bright) |
| **Translucent / subsurface** (skin, wax, marble, jade, leaves, milk) | Light travels inside and exits noticeably far from where it entered | Soft shadow edges, glow where thin or backlit, tinted cast shadows | Subsurface or wrap shading plus a **thickness map** |
| **Transparent** (glass, clear water) | Light may reflect, refract and be absorbed along its path | View-dependent edge reflections, distortion and thickness-dependent tint | Check transmission, index of refraction, thickness, sorting and a cheaper fallback |
| **Emissive component** | Adds emitted radiance to a surface that may also reflect light | Visible in shadow. Lighting nearby geometry depends on renderer support | Check working color space, intensity, scene contribution and bloom separately |

Sources: McDermott Pt.1; Akenine-Möller ch.5, ch.9; Robertson HtR ch.10.

**Where the basic model breaks:** iridescence and thin films, smoke and fog (volumetrics), sparkly glints (snow, metallic flake), cloth sheen, clear coat, brushed-metal anisotropy. These need extra shading lobes or special shaders. Check which ones your engine supports **(verify in current official docs)** (Akenine-Möller ch.9; McDermott Pt. 2).

## 2. Painter's light anatomy → shader terms

Use this table to translate an art director's notes into renderer settings and back. Robertson describes what painters see; the renderer computes the same things.

| What a painter sees (Robertson HtR ch.2–3, 7) | What the renderer does | What it means for authoring |
|---|---|---|
| The lit side darkens on a curve, not in a straight line | Diffuse falloff with the angle to the light | Never paint shading gradients into albedo |
| **Passive** highlight (stays fixed to the light) vs. **active** highlight (moves with the camera) | Diffuse peak vs. specular lobe | Specular depends on view direction, so it can't be painted in |
| Terminator and core shadow | Light angle hits zero, plus ambient fill | For stylized looks, control this with ramps or wrap lighting |
| Bounce light tints the shadow side | GI, lightmaps, probes | Without bounce, shadows look detached and "floating" |
| Contact and crevice darkening | Ambient occlusion | Put AO in the AO slot only |
| Cast shadow softens the farther it falls from the caster | Shadow softening that scales with distance (e.g., PCSS) | Razor-sharp shadows everywhere make things look miniature |
| Daylight shadow sits about halfway between the surface's value and black | Exposure and the sun-to-sky ratio | Use it as a gut check on lit renders. It is a gamma-space painter's rule, not a texture rule |
| Glossy black reads as a mirror, glossy white reads matte, glossy mid-value saturated colors are hardest | Fresnel specular laid over albedo | Saturated mid-value gloss flattens form. Fix it with roughness variation or lighting |
| Reflections come from the surroundings | Reflection probes, SSR, image-based lighting | Build or capture a matching environment. An outdoor sky reflected in indoor metal gives the fake away |

## 3. PBR workflows: Metal/Roughness vs. Specular/Glossiness

The two workflows store the same physical information in different maps (McDermott Pt.2):

| | **Metal/Roughness** | **Specular/Glossiness** |
|---|---|---|
| Maps | Base Color (RGB, sRGB), Metallic (gray, linear), Roughness (gray, linear) | Diffuse (RGB, sRGB), Specular (RGB, sRGB), Glossiness (gray, linear) |
| Dielectric F0 | Common default 0.04. Verify how the target shader stores reflectance | A 0.02–0.05 linear range encodes to roughly 39–63 in 8-bit sRGB when the map is sRGB encoded |
| Raw-metal diffuse | The shader zeroes it automatically | Must be painted black (0) in Diffuse |
| Raw-metal F0 | Measured reflection color in Base Color | Measured reflection color in Specular |
| Surface map direction | 0 = smooth, 1 = rough | 0 = rough, 1 = smooth (inverted) |
| Energy conservation | Usually enforced by the shading model. Verify layers and extensions | Ensure the diffuse and specular terms share an energy budget |
| Memory | One RGB and two scalar inputs before packing | Two RGB and one scalar before packing. Compare actual formats and residency |
| Edge artifact at low texel density | **White** fringe where metal meets non-metal | Dark fringe (less visible) |

**Decision:** use **Metal/Roughness by default**. It is lighter on memory, harder to get wrong and more widely supported. Switch to Specular/Glossiness only when you need tinted reflectance on a non-metal, when the target shader requires it, or when low texel density makes the white edge fringe unacceptable. Akenine-Möller (ch.9) agrees on the trade-off: the metalness setup cannot express tinted dielectric F0, and it can produce artifacts where values blend between 0 and 1.

## 4. Classify the surface state first

| State | Physically | Metallic | Base Color |
|---|---|---|---|
| Exposed, raw, polished or brushed metal | Conductor | 1.0 on an unmixed surface | Material-specific reflectance |
| Paint, powder coat, rust, oxidation, thick dirt, plastic, wood, stone | Dielectric | 0.0 | Albedo, inside the albedo guardrails |
| Patchy residue or oxide over metal | Mixed coverage or coating | Filtered area coverage for a simple blend | Check coating behavior separately. Use a layered model for thickness-dependent effects |

Sources: McDermott Pt.1–2.

## 5. Detail tiering: geometry or texture?

| What you need | Technique | Limits |
|---|---|---|
| Changes the outer silhouette | Real geometry (or tessellation plus displacement) | Costs triangles |
| Flat surface relief (bolts, seams, pores) | Tangent-space normal map | Edges look flat at grazing angles |
| Moderate depth (bricks, planks) | Parallax offset from a height map | Swims at steep angles |
| Deep relief that shadows itself (cobbles, masonry) | Parallax occlusion mapping | Silhouette stays flat, costs per pixel, breaks depth perception in VR |
| Detail smaller than a pixel at distance | Roughness (fold in normal variance) | Must be handled when building mips |

Sources: Akenine-Möller ch.6, ch.9; Villanueva ch.6 (anything that changes the silhouette goes on the low-poly mesh; anything inside the silhouette goes into the high-poly bake).

## 6. Baked vs. dynamic lighting

| Approach | Moving objects? | Moving lights? | Works with normal maps? | Strength / cost |
|---|---|---|---|---|
| **Plain lightmap** | Lit through probes only | No | No | Cheap, sharp bounce light. Needs unique UV2. Looks flat in shadow |
| **Directional lightmap** | No | No | Yes | Brings normal-map relief back inside baked light |
| **Precomputed transfer** | Limited | Yes (geometry must be static) | Yes | Time-of-day bounce light. Long bakes, uses a lot of memory |
| **Light probes / irradiance volumes** | Yes (they receive light) | Only if probes are updated | Yes | No UV2 or seams. Light leaks through walls if placed badly |
| **Screen-space GI** | Yes | Yes | Yes | Only local light bleed. Changes as the camera moves |
| **Voxel / volume dynamic GI** | Yes | Yes | Yes | Fully dynamic, but heavy and leaky **(verify in current official docs; ray-traced and engine GI systems postdate the source)** |

Source: Akenine-Möller ch.11. **Rule:** static scenery gets lightmaps (with baked AO), dynamic objects get probes, and probe brightness and tint must match the lightmaps (Akenine-Möller ch.11).

## 7. Rendering path: what art can and can't do

| Path | Transparency | MSAA | Decals | Many lights | Typical fit |
|---|---|---|---|---|---|
| Forward | Native | Cheap | Awkward | Poor | Stylized, low-poly, mobile, VR |
| Deferred | Needs a separate forward pass | Hard / costly | Excellent | Good | Many opaque PBR lights |
| Tiled / clustered | Clean in forward variants | Native (forward) | Unified, including on transparents (clustered) | Very high | Modern desktop and console |

Source: Akenine-Möller ch.20. Engines usually choose the path. Check which one the project uses before promising MSAA, transparent decals or many lights **(verify in current official docs)**.

## 8. Stylized shading models

| Model | Look | How it works | Watch out for |
|---|---|---|---|
| **Toon / cel** | Flat color bands, crisp terminator | Light angle runs through a stepped 1D ramp texture. A 2D ramp can also soften bands with distance (Akenine-Möller ch.15) | Banding noise on dense normals. Posterize in HSV or luma, never per RGB channel (RGB shifts hues) |
| **Gradient ramp** | Painterly color shifts in shadow (warm light, cool shadow) | The ramp holds colors, not just values | Ramps must stay readable under every light color |
| **Outlines** | Ink lines | Inverted hull, screen-space edge detection, or normal-based (see How to do it, step F) | Hulls split at hard corners. Edge detection draws lines on grass and other noise |
| **Unlit / vertex color** | Flat graphic color, very cheap | Color stored on vertices or a palette texture; no lighting | Form must come from painted value or geometry |
| **Flat / faceted** | Low-poly facets | Split normals, or no interpolation between vertices (Akenine-Möller ch.5) | Don't use geometry shaders for this (slow on mobile) |
| **Stylized PBR** | Exaggerated palette and shapes, consistent lighting | Principled BRDF with art-directed values (McDermott Pt.2) | Stay inside the albedo and F0 guardrails, or lighting breaks |
| **Hatching** | Pen-and-ink strokes | Tonal art maps (stroke textures stored by density) (Akenine-Möller ch.15) | Hatching fixed to the screen "swims" as the camera moves (the shower-door effect) |

Akenine-Möller (ch.15) names five edge types an outline system can draw: boundary, crease (a common starting threshold is about 60°), material, contour and silhouette. Decide which ones the style needs before picking a method.

## Sources

McDermott, *The PBR Guide*, parts 1 and 2, and Akenine-Möller et al., *Real-Time Rendering*, 4th ed., sections on texture filtering, shading and non-photorealistic rendering. The parameter examples depend on the shader. See [the source map](../../SOURCES.md) and [the material guide](../12-materials-pbr-and-tech-art.md).

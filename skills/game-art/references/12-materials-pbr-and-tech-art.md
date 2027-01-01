# Materials, PBR and Technical Art

[Models](#choose-a-model) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Estimates](#numbers-and-rules-of-thumb) · [Applications](#genre-and-style-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

For scene lighting choices and calculations see [diffuse response, reflections, indirect light and air](19-light-transport-and-atmosphere.md).

Use this guide to author and check a surface, choose a texture budget and diagnose an expensive or unstable frame. Start with [material and lighting models](details/surface-models.md) if the choice of workflow is open. Record the renderer, color pipeline, target camera and a repeatable test scene. Verify settings and features against [current official documentation](../../game-director/engine/engine-protocol.md).

---

## Key ideas

1. **Start with an opaque surface.** Some light reflects at the boundary. The rest may scatter, transmit or be absorbed. Common dielectric interfaces give a nearly neutral reflection under white light. Colored metals, thin films and transmission require their own treatment (McDermott Pt. 1, Akenine-Möller ch. 9).
2. **Fresnel reflectance varies with angle.** A common dielectric reflects more at grazing angles. Inspect the face-on reflectance (F0) and the silhouette while rotating the object. Keep view-dependent reflections out of base color.
3. **Roughness changes the reflection profile.** A rougher surface typically gives a wider, dimmer highlight. Inspect how handling, abrasion or residue changes that response. Energy behavior also depends on the shader.
4. **Metal vs. non-metal is close to a yes/no choice.** Raw metal has no diffuse, a tinted reflection and high F0. Non-metals have colored diffuse and a gray reflection of about 4%. **Paint, rust or dirt on metal counts as non-metal** (McDermott Pt.1–2; Akenine-Möller ch.9).
5. **The point of PBR is consistency.** One material should look right in any lighting, whoever made it. Approve materials only after checking them under several lighting setups (McDermott Pt.2).
6. **Identify the source encoding.** Decode sRGB-encoded color into linear light before shading. Treat masks and vector data according to their packing. HDR or already linear color needs an appropriate source-specific path.
7. **Keep lighting separate in a relightable workflow.** Exclude painted shadows from base color. Check how the shader handles indirect occlusion and whether more than one pass applies it.
8. **Detail exists at three scales.** Silhouette lives in the mesh (macro). Bumps and grooves live in normal and height maps (meso). Fine surface texture lives in roughness (micro). As the camera pulls back, normal detail has to fade into roughness, or it sparkles (Akenine-Möller ch.6, ch.9).
9. **Stylized still has rules.** Stylized games run on the same linear pipeline. Principled shading lets you push palette and form while lighting stays consistent (McDermott Pt.2; Akenine-Möller ch.5).
10. **Value shows form.** Whatever the shader, check the frame in grayscale. A clear light / mid / shadow read (Robertson's "1-2-3") matters more than surface detail (Robertson HtR ch.3).
11. **Inspect post-processing in order.** Exposure, blur, bloom, grading and display conversion interact. Their actual sequence and working spaces depend on the renderer and output.
12. **Performance is a budget in milliseconds per frame, and the slowest stage sets it.** Find the bottleneck before you cut art (Akenine-Möller ch.2, ch.18).

---

## Choose a model

[Surface models and lighting choices](details/surface-models.md) — Compare material classes, painting terminology, metal/rough and specular/gloss workflows, material state, geometry versus texture, lighting, render paths and stylization.

## How to do it

### A. Author a PBR material (Metal/Roughness)

1. **Gather reference** for the real material in at least two lighting conditions. Start from measured values or a validated preset library, not guesswork (McDermott Pt.2). Libraries must be licensed for the project (industry practice).
2. **Classify each region.** Identify the exposed surface. Compare paint, clean metal, oxide and mixed pixels with the [material models](details/surface-models.md).
3. **Metallic.** Use 0 for intact opaque paint and 1 for an exposed conductor in a standard metalness workflow. Mixed coverage and filtering can yield intermediate values. A physical thin film may need a layered shader.
4. **Base color.** Use diffuse color for dielectrics and measured reflectance color for exposed metals in the chosen convention. Check individual channels against a documented material sample. Avoid painted shadows and highlights in relightable surfaces.
5. **Roughness:** start from the base surface, then layer the history: handling polish on raised edges and grips, dust and matte buildup in crevices, wet patches. Line roughness changes up with normal detail. Check the "story" by looking at the roughness map on its own (McDermott Pt.2; Robertson HtR ch.10: polish on convex, high-wear spots, grime in concave ones, drips follow gravity).
6. **Normal:** bake from high-poly or derive from height. Match the green-channel convention to the engine (step B). Confirm the tangent space matches the engine's (Villanueva ch.7; McDermott Pt.2).
7. **AO:** bake it and put it in the AO slot only (McDermott Pt.2).
8. **Height** (only if parallax or displacement is used): for real-time, blur out the high-frequency detail. Height handles large shapes; the normal map handles fine detail (McDermott Pt.2).
9. **Emissive.** Check the input encoding, radiance scale, exposure and any bloom threshold separately. Verify whether a separate lighting source is needed.
10. **Validate:** run a value-range check (a heat-map validator if your tool has one), then look at the material under at least three lighting environments (bright sun, overcast, dark interior) without retuning between them. Then check it in the engine at gameplay distance (McDermott Pt.2).

> **Disagreement: is there a floor for dark albedo?**
> - **PBR Guide (McDermott Pt.2):** keep dielectric albedo between **30–50 sRGB** (dark floor; 30 is tolerant, 50 strict) and **240 sRGB** (bright ceiling, e.g., fresh snow). Never use pure 0 or 255. Going too dark kills bounce light and usually means painted-in shadow.
> - **Real-Time Rendering (Akenine-Möller ch.9):** the floor is a **myth**. Real matte blacks measure far lower (a standard safety black is about 0.0035 linear, roughly sRGB 11). Older floors came from measurements that included the specular reflection. Real albedos: concrete, stone and soil around 0.15–0.40 linear, white paint about 0.70, fresh snow 0.80 and up.
> - **Recommendation.** Treat the ranges as warnings. Investigate baked shadows and clipped values before changing them. Preserve supported measured exceptions and document the capture conditions.

**Deliverable: material spec sheet** (one per master material or material family):

```
Material: <name>            Workflow: Metal/Rough | Spec/Gloss | Unlit | Toon
Zones: <zone → conductor / dielectric / transitional>
Base color range (sRGB): <min–max>   Exceptions (dark albedo etc.): <reason>
Metallic: <0 / 1 / transitional zones>   Roughness range: <min–max, wear story>
Maps: BaseColor | ORM-packed (R=AO, G=Rough, B=Metal) | Normal (+Y or −Y) | Height? | Emissive?
Resolution / texel density: <px, px/m>   Tiling or unique: <…>
Shader features: <SSS / clear coat / aniso / alpha cutout / alpha blend>
LOD behavior: <features stripped at LOD1+, e.g., parallax, detail normals>
Validation: range check ✔  3-lighting test ✔  in-engine at gameplay distance ✔
```
(The channel layout of the packed map is an industry convention and differs by engine. Verify in current official docs.)

### B. Texture import plan: color space, channels, compression

| Map | Color space | Channels | Typical compression family | Notes |
|---|---|---|---|---|
| Base color / albedo | **sRGB** | RGB (+A for cutout) | BC7 (quality) or BC1 (opaque, cheaper). ETC2/ASTC on mobile | No lighting baked in |
| Metallic | **Linear** | 1 | BC4, or packed | Must not be tagged sRGB |
| Roughness / smoothness | **Linear** | 1 | BC4, or packed | Some engines want smoothness (1 − roughness), sometimes packed into an alpha channel **(verify in current official docs)** |
| AO | **Linear** | 1 | BC4, or packed | Confirm indirect occlusion behavior and avoid duplicate darkening |
| Normal (tangent space) | **Linear** | 2 (X, Y; Z rebuilt) | **BC5** (fallback BC3 with X in G and Y in A). Two EAC channels on mobile | Import as "normal map" type |
| Height | **Linear** | 1 | BC4 (16-bit source if used for displacement) | Blurred for real-time |
| Emissive | Decode the encoded input, typically **sRGB** for ordinary color textures | RGB | Choose an appropriate color or HDR format | Confirm whether intensity is separate |
| Masks, IDs, flow maps | **Linear** | 1–4 | BC4/BC5/BC7 | Don't put unrelated masks in BC1–BC3 channels: those formats share block endpoints across RGB, so masks bleed into each other |
| Lightmaps, HDR probes, skyboxes | Linear HDR | RGB | **BC6H** | Lightmaps: no mipmaps |

Sources: McDermott Pt.1; Akenine-Möller ch.5, ch.6, ch.11.

- **Green-channel convention:** normal maps come in **OpenGL style (+Y, green up)** or **DirectX style (−Y, green down)**. If the convention is wrong, bumps render as dents. Export with the engine's convention and confirm on a test asset with clear bumps (Villanueva ch.7). Engines differ **(verify in current official docs)**. If an exported map renders inverted, flip the green channel at import or re-export it. Don't hand-paint a fix.
- **Check the encoding at both ends.** A dark texture needs the correct source transform, enough precision and suitable compression. Verify a midtone and a dark patch through the actual importer. Avoid changing the transfer function based on image brightness.
- **Channel packing.** If masks share resolution, UVs, filtering and mip behavior, one linear texture can store occlusion, roughness and metalness. Verify channel layout at both ends. In glTF 2.0, check [the material specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#materials). Other pipelines can differ.
- **Source quality:** author and keep sources at 16 bits per channel, especially smooth gradients and height. Compress only on export or import (Akenine-Möller ch.6). Keep textures as separate files, not embedded in the model, so they can be version-controlled and re-compressed (Villanueva notes, modern practice).
- **Compression is lossy, fixed-rate and per block.** The GPU decodes 4×4 texel blocks on the fly, saving memory and bandwidth. Artifacts show up as blocky smears on smooth gradients, crisp pixel art and hard color edges, and as crosstalk between packed channels (Akenine-Möller ch.6). Which formats a platform supports changes over time **(verify in current official docs)**. Newer supercompressed or transcoded container formats exist but postdate the sources.

### C. Resolution and texel density

1. **Choose density by camera and tier.** Compare a known surface with its projected size. A 2048-wide map across 4 m at full UV width supplies 512 texels/m. Halving the UV width halves the available density. Test a close view, a typical view and an oblique surface.
2. **Check with a checkerboard** preview. Squares should be the same size and undistorted across the asset (Villanueva ch.5).
3. **Compare source texels with screen pixels.** Near one texel per pixel can be a starting point for a front-facing view. Check anisotropy, filtering, camera motion, format, memory and readability before changing resolution.
4. **Use tiling textures plus unique detail for large surfaces.** Repetition becomes noticeable after about 3 tiles, so break it up with decals, vertex blending or detail maps (Akenine-Möller ch.6).
5. **Keep enough density where metal meets non-metal.** Low density causes white halos on Metal/Roughness edges, even on 2048 px maps (McDermott Pt.2).
6. **Lightmaps** have their own density. Akenine-Möller (ch.11) gives about **20 × 20 cm per texel** as a baseline.
7. **Use power-of-two sizes** for mipmapping and compression (industry practice). Cut resolution before cutting texel consistency.

### D. Filtering and mipmaps by content type

| Content | Magnification filter | Mipmaps | Wrap | Compression |
|---|---|---|---|---|
| 3D world surfaces | Trilinear plus **anisotropic (8×–16×)** for floors and other oblique surfaces | On, built in linear space with a good filter (Kaiser/Lanczos/Gaussian, not a 2×2 box) | Repeat | Per Step B |
| **Pixel-art sprites and tiles** | **Point / nearest** | **Off** on a pixel-snapped orthographic camera | **Clamp** (avoids edge bleed) | **Uncompressed or lossless.** Block compression smears pixels |
| Pixel art with smooth sub-pixel camera motion | A "sharp bilinear" approach (nearest-looking but filtered at texel edges) instead of plain bilinear, which looks mushy | Off | Clamp | Uncompressed |
| Pixel sprites in 3D scenes (HD-2D) | Nearest magnification | As needed for distance | Clamp | Uncompressed or lossless. Edge-dilated, premultiplied alpha |
| Alpha-cutout foliage and fences | Trilinear | On, **with coverage preserved** (rescale alpha per mip) so foliage doesn't thin out at distance | Repeat or clamp | Color dilated into transparent pixels |
| Glossy normal-mapped surfaces | Trilinear + anisotropic | On, **with normal variance folded into roughness mips** (specular anti-aliasing) | Repeat | BC5 normals |
| Lightmaps | Bilinear | **Off** (mips bleed charts into each other); half-texel gutters | Clamp | BC6H |
| UI shown at 1:1 | Bilinear or point | Off (industry practice) | Clamp | Lossless or high-quality |

Sources: Akenine-Möller ch.5, ch.6, ch.9, ch.11, ch.13. The pixel-art and HD-2D rows are applied from Akenine-Möller's filtering mechanics, not stated in the book. Import-setting names vary by engine **(verify in current official docs)**.

**Alpha rules:** for cutouts and sprites, fill transparent pixels with the nearest opaque color so no black fringes appear. Premultiply color by alpha before filtering or blending. Trim sprite quads to a tight 4–8 vertex outline to cut wasted transparent pixels. Alpha *test* (cutout) needs no sorting but disables early depth rejection. Alpha *blend* needs back-to-front sorting. Tinted glass should multiply, not use "over" blending (Akenine-Möller ch.5, ch.6, ch.13).

### E. Specular aliasing (sparkle) fix
Distant bumpy, glossy surfaces sometimes sparkle or look shinier than they should. When mips average a normal map, the bumpiness is lost but the roughness stays low. Fix it by adding the lost normal variation into roughness as the mips are built (Toksvig-style filtering). On very curved meshes, bake curvature into roughness or turn on geometric specular anti-aliasing if the engine has it (Akenine-Möller ch.9) **(verify in current official docs)**.

### F. Stylized shading recipe (toon / cel)

1. **Lock the value bands first:** 2–3 bands plus an optional highlight. Paint a grayscale key frame to confirm the 1-2-3 read (Robertson HtR ch.3, ch.5).
2. **Build the ramp:** light angle feeds a stepped 1D ramp. Tint the shadow color (often cooler than the light), and soften or merge bands at distance with a 2D ramp (Akenine-Möller ch.15).
3. **Keep albedo flat.** Shading comes from the ramp. Use painted AO only if the style calls for it, and keep it consistent.
4. **Outlines:**
   - Smooth characters and props: **inverted hull** pushed out along averaged normals and scaled by depth. Weld or average normals at hard corners, or the hull splits (Akenine-Möller ch.15).
   - Environments and hard creases: **screen-space edge detection** on depth, normals and material ID. Mask out grass and noisy surfaces.
   - Hero ink: combine a thick hull silhouette with thin crease lines. Add stroke variation if the style wants hand-drawn wobble.
5. **Apply anti-aliasing after the outlines** (FXAA/SMAA or TAA) so lines stay clean (Akenine-Möller ch.15).
6. **Signs, logos and text in 3D:** use SDF/MSDF textures so they stay crisp at any size (Akenine-Möller ch.15).
7. **Shadows:** stylized art usually wants clean, smooth shadow edges, not noisy grain (Akenine-Möller ch.7).

### G. Lighting setup

1. **Decide what moves.** Static world, static lights: lightmaps. Time of day: precomputed transfer or dynamic GI. Destructible or procedural worlds: dynamic. Most games mix approaches (Framework 6).
2. **Lightmaps:** unique, non-overlapping UV2 charts with half-texel margins, seams hidden, mipmaps off. Use directional encoding where normal maps matter (Akenine-Möller ch.11). UV2 creation is covered in [11-3d-modeling-and-asset-pipeline.md](11-3d-modeling-and-asset-pipeline.md).
3. **Probes:** cluster them at lighting transitions (doorways, corners) and keep them out of walls. Use room boundaries or clip planes to stop leaks. Match probe exposure and tint to the lightmaps (Akenine-Möller ch.11).
4. **Reflections, layered:** screen-space reflections (sharp, but miss anything off-screen), then box- or sphere-projected reflection probes, then a global sky probe. Save planar reflections for hero mirrors and water (Akenine-Möller ch.11).
5. **AO:** baked (with a maximum distance, so enclosed rooms don't go black) plus screen-space AO for dynamic contact. Apply it only to indirect diffuse. Brighten multi-bounce AO on light albedos so creases don't look grimy (Akenine-Möller ch.11).
6. **Shadows:** for the sun, use 3–4 cascades, each covering about 2–3× the range of the last, and **snap them to world texels** so edges don't shimmer. Set the camera near plane as far out as you can, keep shadow bounds tight, and drop non-casters (sky, flat ground). Soften with filtered sampling, use contact-hardening where affordable, and add screen-space contact shadows for faces and clutter. Give shadows only to the brightest and closest local lights (Akenine-Möller ch.7).
7. **Exposure:** set it per zone, or let the engine set it automatically from the middle or upper part of the scene's brightness range, ignoring outlier flashes. Middle gray should map consistently (Akenine-Möller ch.8).
8. Mood, color temperature and key/fill design live in [10-lighting-and-mood.md](10-lighting-and-mood.md).

### H. Post-processing stack

**Trace the actual render path.** Record the order and working space of antialiasing, exposure, depth of field, motion blur, bloom, color grading, tone mapping, upscaling, UI composition and output encoding. Toggle one stage at a time. Capture the same camera in the intended SDR or HDR output. Confirm the renderer version against the official manual.

| Effect | Artistic use | Risk | Guardrail |
|---|---|---|---|
| **Tone mapping** | Sets the overall contrast "film stock". A filmic S-curve with a soft highlight roll-off | Hue shifts in bright saturated colors (fire, magic). Neutral curves can wash out authored color | Choose it early and approve all art through it. Check bright VFX colors (Akenine-Möller ch.8: one studio had to add optional hue shift back after artists objected) |
| **Color grading (LUT)** | Mood, time of day, faction or zone identity, flashbacks | Crushed blacks hurt gameplay readability | Grade before tone mapping (scene-referred) through the target display transform. Re-check gameplay readability after grading |
| **Bloom** | Signals brightness beyond display white: emissives, sun glints, magic | Haze over everything, mushy pixel art | Bloom only HDR values above white, using a soft threshold (a hard one pops and flickers) and multi-level blur. Robertson: glints and bloom on the brightest peaks only (HtR ch.10) |
| **Depth of field** | Focus attention, add cinematic depth, make diorama or miniature scenes | Blurs gameplay information. Sharp halos around blurred foregrounds | Blur near and far fields separately, with blurred alpha on the near field. Use a narrow focus band for a tilt-shift miniature look. Turn it off or keep it subtle on the playable plane |
| **Motion blur** | Smooths low frame rates, conveys speed | Nausea from camera-rotation blur, smeared readability | Per-object blur is fine. Make **camera-rotation blur optional or off** in gameplay. Off in VR (Akenine-Möller ch.12) |
| **Anti-aliasing** | Clean edges and stable shading | MSAA: costly in deferred, misses shading shimmer. FXAA/SMAA: blur text, miss thin wires. TAA: ghosting and softness | Pick per project: MSAA for forward, crisp stylized or VR; TAA for deferred PBR with shimmering shaders; SMAA for ink lines. Pixel art: usually none, use integer scaling (industry practice) (Akenine-Möller ch.5) |
| **Fog / atmosphere** | Separates depth planes, hides LOD pops and the far clip | Flattens contrast if too heavy | Height fog to fill valleys, plus distance fog in planned value bands (Akenine-Möller ch.14; Robertson HtR ch.2) |

### I. Performance budget

**Procedure (Akenine-Möller ch.2, ch.18, ch.19):**
1. **Set the frame budget:** 16.67 ms at 60 Hz, 33.33 ms at 30 Hz. Measure in **ms/frame with VSync off**, not average FPS. Averaging FPS hides spikes (frames at 50, 50 and 20 FPS average about 33 FPS, not 40).
2. **Find the bottleneck:**
   - Shrink the viewport. If frame time doesn't change, you are CPU or draw-call bound.
   - Halve the resolution. If frame time drops sharply, you are pixel bound (shaders, overdraw, bandwidth).
   - Swap textures for 1×1 versions to tell shader math apart from texture fetching.
   - Turn off blending to test framebuffer bandwidth (particles, post).
   Fix the biggest cost, then measure again.
3. **Draw calls:** many tiny separate meshes choke the CPU. **Instance** repeated props (foliage, crowds, debris) and combine static same-material kits locally (not map-wide). Fewer materials, atlases or texture arrays, and vertex-color palettes all cut state changes (Akenine-Möller ch.6, ch.18).
4. **Overdraw:** stacked transparent layers (particles, foliage, glass, smoke) are the usual pixel cost. Trim sprite and particle quads, render particles and bloom at ½–⅛ resolution, and prefer opaque or cutout where you can (Akenine-Möller ch.12, ch.13).
5. **Shader complexity:** heavy shaders limit how much work the GPU can overlap. Branches that differ from pixel to pixel run both paths. Strip expensive features (parallax, subsurface, detail normals) on far LODs. Keep variant counts in check (Akenine-Möller ch.3, ch.5).
6. **Tiny triangles:** GPUs shade pixels in 2×2 blocks, so a one-pixel triangle costs four pixel shader runs. Dense meshes at distance waste pixel work as well as vertex work. That is why LODs exist (Akenine-Möller ch.3, ch.23).
7. **LODs:** build 3–4 levels, baking normals from LOD0 and simplifying mesh, textures, shader and bones. Swap to impostors or billboards at range. Switch based on **screen size with hysteresis** (e.g., drop below 10% coverage, return above 12%) and hide the swap with a short dither fade or fog (Akenine-Möller ch.19).
8. **Culling:** frustum, then portals (indoors), then occlusion, then small-object, then backface (watertight meshes only, and watch out for negative scale flipping winding). Artists help by building closed meshes, sensible object sizes for culling, and occluder-friendly layouts (Akenine-Möller ch.19).

**Deliverable: budget table template.** Fill it in from profiling on the minimum target hardware. The sources give no universal numbers, so don't copy figures from other projects.

```
| Budget item                        | Target (min spec) | Measured | Owner | Notes                           |
|------------------------------------|-------------------|----------|-------|---------------------------------|
| Frame time (ms) GPU / CPU          | __ / __           |          |       | 16.67 @60, 33.33 @30            |
| Draw calls per frame (scene / UI)  | __ / __           |          |       | instancing on for repeats       |
| Triangles on screen                | __                |          |       | LOD switch at __% screen size   |
| Unique materials in view           | __                |          |       | master materials + instances    |
| Texture memory (resident)          | __ MB             |          |       | texel density __ px/m           |
| Shadow-casting dynamic lights      | __                |          |       | cascades: __                    |
| Overdraw (worst view, layers)      | __                |          |       | particles at __ res             |
| Post-processing cost (ms)          | __                |          |       | AA type: __                     |
| Shader variants (build)            | __                |          |       |                                 |

```

---

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Albedo looks washed out or dark | Incorrect transfer function, double decoding or exposure | Confirm source encoding, texture sampling, scene exposure and output transform independently |
| Roughness mid-tones behave strangely; metal looks odd | Data map tagged sRGB | Re-tag as linear (McDermott Pt.1; Akenine-Möller ch.5) |
| Bumps look like dents | Green channel convention or tangent space doesn't match the engine | Flip green at import or re-export with the engine's preset (Villanueva ch.7) |
| Metal looks like dark plastic | Missing reflected environment, incorrect roughness, encoding or metalness | Test a known environment and check the reflected color against a measured reference before editing |
| Rust looks mirror-like | Exposed surface tagged as metallic | Treat opaque rust as dielectric and verify mixed edges in the mip chain |
| White halos along metal/paint edges | Metal/Roughness at low texel density, blurred by filtering | Raise texel density, sharpen mask edges, or switch to Spec/Gloss (McDermott Pt.2) |
| Shadows in the texture don't move with the light | AO or lighting baked into base color | Remove it. Use the AO slot (McDermott Pt.2) |
| Crevices go black even in direct sun; metal reflections dulled | AO applied to direct light or specular | Apply AO only to indirect diffuse (Akenine-Möller ch.11) |
| Sterile, plastic look | Uniform roughness; tinted dielectric specular | Add a roughness wear story and keep dielectric F0 gray (McDermott Pt.1–2) |
| Material looks great in one scene, wrong in another | Tuned to one lighting setup, or roughness widened to fake a large light | Test under three environments. Don't fake area lights with roughness (McDermott Pt.2; Akenine-Möller ch.10) |
| Distant floors or armor sparkle and crawl | Specular aliasing; normal mips without roughness compensation | Variance-to-roughness mips, geometric specular AA (Akenine-Möller ch.9) |
| Distant textures blurry at grazing angles | No anisotropic filtering | Turn on 8×–16× anisotropic (Akenine-Möller ch.6) |
| Moiré or shimmer on fine patterns | Missing mips, or more than one texel per pixel | Turn on mips. Reduce frequency in the source (Akenine-Möller ch.5–6) |
| Pixel art blurry, or edges bleed or smear | Bilinear filtering, mips, wrap mode or block compression | Point filter, no mips, clamp, uncompressed (Akenine-Möller ch.6, applied) |
| Dark fringes around sprites and foliage | Transparent pixels hold black; no premultiplied alpha | Dilate color into transparent pixels, premultiply (Akenine-Möller ch.6) |
| Foliage thins out or vanishes at distance | Alpha coverage lost in mips | Coverage-preserving mips, alpha-to-coverage (Akenine-Möller ch.6) |
| Speckled stripes of self-shadowing (shadow acne) | Not enough shadow bias | Small constant + slope-scaled bias plus normal offset (Akenine-Möller ch.7) |
| Objects look like they float above their shadows (Peter Panning) | Too much bias | Reduce bias. Use normal-offset bias instead (Akenine-Möller ch.7) |
| Shadow edges shimmer as the camera moves | Cascades not snapped to texels | Snap cascade projections to world texels (Akenine-Möller ch.7) |
| Blocky, blurry shadows near the camera | Near plane too close; cascade splits poor | Push the near plane out, tighten cascades (Akenine-Möller ch.7) |
| Light leaks through walls onto dynamic characters | Probes inside walls or across rooms | Move probes, add room clip volumes (Akenine-Möller ch.11) |
| Characters look brighter or darker than the baked scene | Probe exposure doesn't match the lightmaps | Match probe brightness and tint to the lightmaps (Akenine-Möller ch.11) |
| Lightmap seams and bleeding | Missing gutters, or mipmapped lightmaps | Half-texel margins, mips off (Akenine-Möller ch.11) |
| Bloom pops and flickers | Hard brightness threshold | Soft threshold over HDR values (Akenine-Möller ch.12) |
| Sharp halo around a blurred foreground object | Single-layer depth of field | Separate near-field blur with blurred alpha (Akenine-Möller ch.12) |
| Ghosting trails behind moving objects | TAA history not rejected on disocclusion | Tune TAA, provide correct motion vectors (Akenine-Möller ch.5) |
| Fire or magic colors turn odd at peak brightness | Tone curve's hue handling | Choose or tune the tone mapper. Author VFX through the final transform (Akenine-Möller ch.8) |
| Toon outline breaks at cube corners | Inverted hull pushed out along split normals | Use averaged or baked smooth normals for the hull (Akenine-Möller ch.15) |
| Ink lines all over the grass | Unmasked screen-space edge detection | Mask foliage out of the edge pass (Akenine-Möller ch.15) |
| Low FPS that doesn't change with resolution | CPU or draw-call bound | Instancing, local merging, fewer materials (Akenine-Möller ch.18) |
| Low FPS that scales with resolution | Pixel bound: overdraw, heavy shaders | Cut transparent layers, simplify shaders, use LODs (Akenine-Möller ch.18) |
| Backfaces missing or mesh inside-out after mirroring | Negative scale flips winding | Freeze transforms, fix normals (Akenine-Möller ch.19; Villanueva ch.4) |

---

## Checklist

**Material validation (every material before approval)**
- [ ] Each zone classified: conductor, dielectric or transitional. Paint, rust and thick dirt are dielectric.
- [ ] Pure regions, mixed coverage and layered coatings follow the chosen material model.
- [ ] Raw-metal reflectance matches a documented sample. Check individual colored-metal channels.
- [ ] Review unusually bright and dark albedo values. Keep measured exceptions documented.
- [ ] Face-on reflectance agrees with material type and the selected shader.
- [ ] No lighting, AO, shadow or painted highlight in base color.
- [ ] Roughness varies and tells a wear story. Its direction (roughness vs. glossiness) matches the shader.
- [ ] Normal-map green channel and tangent space match the engine. Verified on a test bump.
- [ ] Occlusion is applied deliberately and only once per intended contribution. Height filtering preserves the target shape.
- [ ] Verify the encoding of each color source. Masks and normal channels do not receive an unintended color transform.
- [ ] Packed channel layout matches the engine's expectation (verify in docs).
- [ ] Compression chosen per map type. No block artifacts at gameplay distance.
- [ ] Texel density matches the project target. Metal/dielectric edges have no fringes.
- [ ] Holds up under three lighting environments without retuning.
- [ ] Checked in-engine at real gameplay distance, in motion. No sparkle or shimmer.
- [ ] LOD versions strip expensive shader features. Switch distances set.
- [ ] Original work: no copied textures, scans or looks without licenses.

**Scene and tech-art review**
- [ ] Grayscale frame keeps a clear 1-2-3 value read with gameplay elements standing out.
- [ ] Lightmaps: unique UV2, margins, mips off. Probes outside walls, brightness matched.
- [ ] Shadows: no acne, no floating, no shimmer. Softness suits the style.
- [ ] Post-processing runs in linear HDR. One tone map. Grade approved through the final display transform.
- [ ] Camera-rotation motion blur is optional or off. Depth of field doesn't hide gameplay info.
- [ ] Profiled in ms/frame on minimum spec. Bottleneck identified. Budget table filled in.
- [ ] Repeated props instanced. Overdraw hotspots (particles, foliage) checked in an overdraw view.

---

## Numbers and rules of thumb

All of these are heuristics from the sources. Confirm them against the target engine and hardware.

| Item | Value | Source |
|---|---|---|
| Typical dielectric F0 | 2–5% linear reflectance corresponds to roughly 39–63 in 8-bit sRGB. 4% maps to about 56 | McDermott Pt. 1–2 and sRGB conversion |
| Liquids / gemstones F0 | 2–4% / 5–17% | McDermott Pt.2 |
| Water / glass F0 | About 2% (IOR 1.33) / about 4% (IOR 1.52) | McDermott Pt.1 |
| Raw-metal F0 | Use a measured RGB triplet. For reference, 0.5 linear encodes to about 188 in 8-bit sRGB | Metal/rough workflow |
| Unusual F0 | Investigate mixed coverage, layering, absorption and the input encoding | Material review |
| Dielectric albedo | Treat 30 and 240 sRGB as example review flags. Check measured exceptions | McDermott Pt. 2 and Akenine-Möller ch. 9 |
| Metallic for raw metal | 235–255 on an 8-bit scale (about 0.92–1.0) | McDermott Pt.2 |
| Transfer function | Use the piecewise [sRGB definition](https://www.w3.org/TR/WCAG22/#dfn-relative-luminance). A single exponent is approximate | W3C relative luminance definition |
| Middle gray | A scene reference of 0.18 linear maps to different display values depending on exposure and view transform | Color pipeline review |
| Texel density example | A 2048 px width over 4 m at full UV coverage gives 512 texels/m | Camera and UV calculation |
| Lightmap density | About 20 cm per texel | Akenine-Möller ch.11 |
| Texels per displayed pixel | Start near 1:1 for one front-facing view. Verify the closest expected motion, filtering, anisotropy and memory | Sampling check |
| Visible tiling | Repetition noticeable after about 3 tiles | Akenine-Möller ch.6 |
| Anisotropic filtering | 8×–16× for oblique surfaces | Akenine-Möller ch.6 |
| Sprite quad trimming | 4–8 vertex outline | Akenine-Möller ch.13 |
| Shadow cascades | 3–4, each covering 2–3× the previous range | Akenine-Möller ch.7 |
| Crease outline angle | About 60° starting threshold | Akenine-Möller ch.15 |
| Smoothing-group / crease split | 20–50° | Akenine-Möller ch.16 |
| LOD count / hysteresis | 3–4 LODs. Example: switch down at 10% screen coverage, back up at 12% | Akenine-Möller ch.19 |
| Bloom / particle buffers | ½ to ⅛ resolution | Akenine-Möller ch.12 |
| Screen-space AO samples | 1–20 per pixel (often 1 at 60 FPS, plus blur and temporal reuse) | Akenine-Möller ch.11 |
| Frame budget | 16.67 ms (60 Hz), 33.33 ms (30 Hz) | Akenine-Möller ch.18 |
| Sun shadow penumbra | Widens with caster-to-receiver distance | Robertson HtR ch.3 |

---

## Genre and style notes

| Style / context | Specific guidance |
|---|---|
| **Pixel 2D** | Point filtering, no mips, clamp, uncompressed. Integer scaling and a pixel-snapped camera (industry practice). Lighting, if any, through flat normal maps on sprites or palette swaps. Keep bloom off or tiny so edges stay crisp. See [../styles/pixel-2d.md](../styles/pixel-2d.md) |
| **HD-2D (pixel sprites in lit 3D)** | Nearest-filtered sprites with dilated, premultiplied alpha on upright or tilted world-oriented quads. Ground them with cutout shadow cards or contact blobs. PBR or stylized-PBR set dressing. Tight near-and-far depth of field for the miniature look, with separate near-field blur and soft bokeh on lights. Restrained, soft-threshold bloom on lanterns and water. Height fog plus distance fog. Soft particles (Akenine-Möller ch.6, ch.12–14, applied). See [../styles/hd-2d.md](../styles/hd-2d.md) |
| **Low-poly 3D** | Flat or faceted shading via split normals. Vertex-color or palette-atlas texturing cuts textures and material switches. Forward rendering with MSAA for crisp edges. Smooth, clean shadows. Strong 1-2-3 value design and fog bands instead of micro-detail. Few materials, lots of instancing (Akenine-Möller ch.5, ch.7, ch.20; Robertson HtR ch.3, ch.5). See [../styles/low-poly-3d.md](../styles/low-poly-3d.md) |
| **Toon / cel / painterly** | Ramp shading, hull plus edge-detection outlines (mask foliage), HSV posterization, anti-aliasing after the ink. Hatching via tonal art maps. Stylized PBR keeps lighting consistent across zones (Akenine-Möller ch.15; McDermott Pt.2) |
| **AAA-quality 3D** | Full Metal/Roughness with validation, specular AA, layered materials (clear coat, sheen, anisotropy, subsurface where supported). Linear HDR, scene-referred grading, filmic tone mapping. Cascaded and contact shadows, layered reflections, AO, TAA. Strict texel density, LOD and culling discipline (Akenine-Möller ch.7–12, ch.19–20). Ray-traced lighting, virtualized geometry and ML upscaling postdate the sources **(verify in current official docs)**. See [../styles/aaa-3d.md](../styles/aaa-3d.md) |
| **Mobile** | Lower texel density, ETC2/ASTC (verify support), fewer texture samples and shader variants, no geometry shaders. On tile-based GPUs, sorting draws by state matters more than front-to-back order. Avoid heavy transparency stacks. Watch power and heat as well as ms (Akenine-Möller ch.3, ch.6, ch.18, ch.20) |
| **VR** | Stable high frame rate before anything else. MSAA-friendly forward rendering. No camera motion blur. Avoid parallax occlusion mapping (it breaks stereo depth) and screen-space effects that differ between the eyes (Akenine-Möller ch.6, ch.12, ch.19) |
| **Open world / time of day** | Dynamic or precomputed-transfer GI rather than static lightmaps. Cached distant shadow cascades. Fog to hide LOD transitions. Texture streaming and memory discipline (Akenine-Möller ch.7, ch.11, ch.14, ch.19) |
| **Characters (skin, cloth, hair)** | Subsurface for skin (blur the lighting, not albedo or specular). Sheen lobe for cloth. Anisotropic highlights for hair and brushed metal. Glossy reflective overlay on eyes (Akenine-Möller ch.9, ch.14; Robertson HtR ch.9–10) |

---

## Pitfalls

- **Carrying over old diffuse/specular habits:** painted Fresnel, fake shadows, arbitrary white specular. These break as soon as lighting changes (McDermott Pt.1–2).
- **Grime marked as metal**, or **raw metal that's too dark**: the two most common PBR errors (McDermott Pt.2).
- **White diffuse plus white specular** in Spec/Gloss breaks energy conservation (McDermott Pt.2).
- **Widening roughness to fake a big soft light.** The asset then looks wrong everywhere else (Akenine-Möller ch.10).
- **Decals writing every channel.** Decals should usually write color only, or the channels they actually change, so they don't overwrite height, roughness or metallic underneath (Villanueva ch.7).
- **High-frequency noise in real-time height maps** causes aliasing and wastes parallax steps (McDermott Pt.2).
- **Plain lightmaps on normal-mapped surfaces** look flat. Use directional lightmaps (Akenine-Möller ch.11).
- **Post effects after display encoding**, or **grading after tone mapping** when you need strong looks (Akenine-Möller ch.5, ch.8).
- **Turning effects up because they're available.** Bloom, depth of field and motion blur must serve focus and readability (Robertson HtR ch.10).
- **Optimizing by guesswork or average FPS** instead of measuring ms and the bottleneck. Forcing a depth pre-pass or other "best practice" without profiling (Akenine-Möller ch.18).
- **Needless alpha test or depth writes on opaque meshes** disables early depth rejection (Akenine-Möller ch.3, ch.23).
- **Merging the whole map into one mesh.** It defeats culling. Merge locally (Akenine-Möller ch.18).
- **Pixel art through a 3D-default import pipeline** (bilinear, mips, compression) ruins it silently.
- **Copying a shipped game's materials or grade.** Derive a look from principles and the project's style bible. Use licensed or original scans and textures only.
- **Trusting old platform numbers.** Verify current format support and profile draw calls, state changes and frame time on target hardware. Past examples provide no device guarantee.

---

## Related modules

- [01-visual-fundamentals.md](01-visual-fundamentals.md): value, light anatomy and color theory behind every shader decision
- [10-lighting-and-mood.md](10-lighting-and-mood.md): key/fill design, color temperature, time of day, color scripts
- [11-3d-modeling-and-asset-pipeline.md](11-3d-modeling-and-asset-pipeline.md): topology, UVs, texel density setup, baking, export, LOD meshes
- [../styles/pixel-2d.md](../styles/pixel-2d.md): pixel-art budgets and import rules
- [../styles/hd-2d.md](../styles/hd-2d.md): sprite-in-diorama look, depth of field, lighting
- [../styles/low-poly-3d.md](../styles/low-poly-3d.md): flat shading, palette texturing, budgets
- [../styles/aaa-3d.md](../styles/aaa-3d.md): full PBR pipeline, quality bars, budgets

---

## Check a handoff before changing the shader

For a supplied glTF or GLB, inspect the [actual material bindings](../templates/material-import.md). Separate a missing UV from a map sampled with the wrong transfer function, a zero multiplier, or a tangent mismatch. Compare a neutral patch before and after import and hold exposure fixed. If a normal map is correct in the source but seems inverted only along mirrored seams, inspect tangent handedness and split vertices before globally changing its green channel. Budget unique resources and record whether the engine creates separate views or copies.

## Sources

- Wes McDermott (Allegorithmic), *The PBR Guide, Part 1 & 2*, 3rd ed., 2018 (cited as McDermott Pt.1 = theory, Pt.2 = authoring).
- Tomas Akenine-Möller, Eric Haines, Naty Hoffman et al., *Real-Time Rendering*, 4th ed., CRC Press, 2018 (cited as Akenine-Möller ch.N).
- Nova Villanueva (with Natalie Asport), *Beginning 3D Game Assets Development Pipeline*, Apress, 2022 (cited as Villanueva ch.N).
- Scott Robertson & Thomas Bertling, *How to Render: The Fundamentals of Light, Shadow and Reflectivity*, Design Studio Press, 2014 (cited as Robertson HtR ch.N).

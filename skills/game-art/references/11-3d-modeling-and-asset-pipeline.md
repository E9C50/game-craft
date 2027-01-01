# 3D Modeling and Asset Pipeline

[Frameworks](#frameworks) · [Procedure](#how-to-do-it) · [Specializations](#specialized-workflows) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Estimates](#numbers-and-rules-of-thumb) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

Use this module to plan, build, review and hand off real-time 3D assets in a tool-agnostic way: what order the stages run in and which ones can run in parallel, how to set polygon and texel budgets, the topology, UV and baking rules that stop rework, how to name, scale and export so the engine accepts the file the first time, how to build LODs, collision meshes and modular kits, and how to model believable characters with correct proportions. It covers both **low-poly 3D** and **AAA-quality 3D**, and notes where the two differ. Material and PBR authoring is in [12-materials-pbr-and-tech-art.md](12-materials-pbr-and-tech-art.md). Every design must be original: study other games for principles only, never to copy meshes, silhouettes or layouts.

---

## Key ideas

1. **The pipeline is a dependency graph, not a waterfall.** Some stages lock others (topology → UVs → bake → texturing; skeleton → skinning → animation). Others can run in parallel once the low-poly topology freezes, e.g. texturing and rigging (Villanueva ch.1, ch.5, ch.9).
2. **Get assets into the engine early and often.** Push a graybox, then an untextured low-poly, then a textured and rigged version through to the engine before polishing anything. Late integration finds scale, lighting and collision bugs only after expensive baking and rigging are done (Villanueva ch.1, ch.9; Vaughan ch.13).
3. **The silhouette decides where detail goes.** Anything that changes the outer silhouette belongs on the real-time mesh. Anything inside the silhouette (bolts, vents, dents, bevel highlights) is baked from a high-poly source (Villanueva ch.6).
4. **The budget is in triangles.** Renderers triangulate everything. A quad is 2 triangles, an n-gon with n sides is n−2 triangles, and subdivision cages hide huge counts (Vaughan ch.6).
5. **Put density where things deform or get looked at.** Joints, face, hands and silhouette curves get loops. Flat areas and distant surfaces stay lean (Vaughan ch.6, ch.10).
6. **Every edge loop needs a job:** it shapes the silhouette or it supports deformation. Delete the rest (Villanueva ch.3).
7. **Agree on deformation specs before topology is final.** The modeler, technical animator and animator agree joint bends, rest pose and rigid part splits first. Changing topology after UVs or skinning forces re-bakes and weight transfers (Villanueva ch.1, ch.3, ch.8).
8. **Keep texel density consistent across the whole game.** Mismatched density looks blurry next to sharp. Low density also causes visible fringes at metal/non-metal borders (Villanueva ch.5; McDermott Pt.2).
9. **Preserve the asset contract.** Use project units, declared transforms, stable names and checked pivots. Keep editable history and bind data. Verify winding and tangent handedness when mirroring (Villanueva ch.4, Vaughan ch.6, Akenine-Möller ch.19).
10. **LODs follow screen size.** Each LOD switches at a projected screen coverage, with hysteresis so it doesn't flicker back and forth. Simplify shaders and textures as well as triangles (Akenine-Möller ch.19).
11. **Stylized assets need the same rigor as realistic ones.** Stylization changes where vertices sit, not how clean the topology or how good the reference has to be (Vaughan ch.4, ch.10).

---

## Frameworks

### 1. Pipeline dependency graph

```mermaid
flowchart LR
  A[Concept + refs] --> B[Blockout / graybox]
  B --> E0{{Engine check 1: scale, camera, collision}}
  B --> C[Base mesh]
  C --> D[Topology locked]
  D --> F[UVs]
  C --> H[High poly / sculpt]
  H --> R[Retopology]
  R --> D
  F --> K[Bake]
  H --> K
  K --> T[Texturing]
  D --> G[Rig + skin]
  G --> N[Animation]
  T --> X[Export]
  N --> X
  X --> V{{Engine integration + validation}}
```

- **Locked chains:** references → low poly → UVs → bake → mask-driven texturing; rest pose → skeleton → constraints/skinning → animation (Villanueva ch.1, ch.9).
- **Two routes to a low poly:** *low-first* means modeling the low poly and then adding support loops to make the high (hard surface). *Sculpt-first* means sculpting the high and then retopologizing (organic) (Villanueva ch.1, ch.6; Vaughan ch.12–13).
- **Split hybrid assets by component.** An armored human uses the organic route for the body and the hard-surface route for the armor (Villanueva ch.1).
- **This fails when** proportions or topology change after UVs or skinning without a planned re-bake or weight transfer. Freeze topology at an explicit sign-off gate.

### 2. Pipeline vertical slice (staged engine integration)
Push **one representative asset** through every stage into the engine before mass production. Do it at 4 fidelity levels: primitive graybox → untextured low poly → textured and rigged → polished (Villanueva ch.1, ch.9). Each pass checks scale against the player, camera framing, collision, the material slot contract, the normal-map convention and clip import. Once the slice is clean, freeze the conventions into the asset spec sheet ([template](../templates/asset-spec-sheet.md)).

### 3. Three detail scales
| Scale | Carried by | Example |
|---|---|---|
| Macro | Mesh silhouette | Limb shapes, roofline, gun profile |
| Meso | Normal map, parallax, decals, crevice AO | Panel lines, rivets, wrinkles |
| Micro | Roughness (BRDF) | Polish, scratches, pores at distance |

From Akenine-Möller ch.6, ch.9. As the camera pulls back, meso detail drops below pixel size, so far LODs and mips should give that variation to roughness (see module 12).

### 4. Hard-surface vs. organic
| | Hard surface (man-made) | Organic (natural) |
|---|---|---|
| Build | Polygon/box modeling + support loops or bevels; primitives/kitbash; splines for hulls | Sculpt → retopo; box modeling for stylized characters |
| UVs | Planar/auto projection + sewing | Seams + unfold |
| Rig | Rigid parts, constraint-driven | Smooth skin binding |

From Villanueva ch.1, ch.6, ch.8 and Vaughan ch.4–5. Vaughan says the labels blur in practice: model each sub-part with whichever of the six methods is fastest for it (build-out, primitive, box, patch/spline, sculpt, scan), then merge (Vaughan ch.5).

### 5. Primary → secondary → tertiary
Lock the silhouette and big masses while the mesh is still light. Then add anatomy and secondary forms, then surface detail. Subdividing or detailing too early freezes the proportions in place (Vaughan ch.10, ch.12, ch.13).

---

## How to do it

### Step 0: Set the budget before modeling
1. Fill in the [asset spec sheet](../templates/asset-spec-sheet.md): role (hero/secondary/tertiary), camera distance, 360° or fixed view, triangle cap, texture set and resolution, texel density, LOD count, rig and animation list (Vaughan ch.6, ch.13).
2. Budgets depend on camera distance, how many copies are on screen, the frame-rate target and the art style. No universal polycount exists (Villanueva ch.6). **Set project-specific numbers**, prove them in the vertical slice, and write them down.

### Step 1: Reference and project setup
- Collect photos from several angles, orthographic front/side/top views, and motion footage. **Never model from memory**: you will leave out functional parts that players notice subconsciously (Villanueva ch.1). Use sharp, evenly lit real photos rather than other artists' renders, and check copyright (Vaughan ch.3).
- Establish the unit conversion with the runtime before sculpting. In a new meter-based scene, try a 0.4 × 1.8 × 0.4 m reference block (Villanueva ch. 3). Preserve project units. Round-trip a known distance before physics, cloth, lighting or animation depend on it.
- Use a fixed folder tree, zero-padded incremental versions (`Asset_001`) saved every 10–15 minutes, and underscores instead of spaces. Never name a file "Final" or "UseThisOne" (Vaughan ch.6).

### Step 2: Blockout and base mesh
- Start from low-segment primitives. Block silhouettes first, mirroring across the symmetry axis (Villanueva ch.2–3).
- Make it work at the gameplay camera distance as a graybox, then send it to the engine for **check 1**: scale against the player, sightlines, collision footprint.
- Check the black silhouette from all 360° and swap preview materials often. A single angle and a single shader both hide flat profiles (Vaughan ch.12).
- Spend about 90% of the time moving vertices and 10% adding polygons (Vaughan ch.9–10).

### Step 3: Topology rules
**General (every mesh)**
- No n-gons in the final mesh. No concave polygons: stretch an imaginary rubber band around the face, and if it doesn't touch every corner the face is concave. No stray vertices or loose polygons (Villanueva ch.2–3).
- No T-vertices or collinear slivers. Solid objects must be watertight with consistent winding (Akenine-Möller ch.16).
- On an export copy omit covered surfaces only after testing outfits, viewpoints, mirrors, shadows, bends and damage states. Preserve the editable body.

**Deforming meshes (characters, creatures, cloth)**
- Use **quads in deforming zones**. Edge loops should follow muscle groups: around the eyes and mouth, the laugh line, and the jaw line to the ear (Vaughan ch.6, ch.9).
- **Rule of Three.** A center row and two supporting rows can start a simple bend test (Vaughan chs. 2 and 6). Inspect compression and stretching in the actual pose and adjust spacing and count.
- **Hinge skew:** space loops wider on the compression side of a joint and tighter on the extension side (Vaughan ch.2).
- **Poles:** keep vertices with 5 or more edges, and triangles, **out of** high-range-of-motion joints. Put them in flat, low-deformation areas (Vaughan ch.2, ch.6).
- **Ending loops:** use diamond-shaped four-point quads instead of triangles or n-gons. Move stray poles out of the face toward the back of the skull (Vaughan ch.6, ch.10).
- **Underwear Rule:** make sure a briefs-shaped band of quads separates the torso from each leg (Vaughan ch.10).
- **Blink test:** close the eyelids temporarily. If they can't close cleanly, the loop density is too low (Vaughan ch.10).
- Too many loops in a bend cause pinching and creasing (Vaughan ch.6).

**Hard-surface edges: support loops vs. bevels**
| Approach | Use when | Watch |
|---|---|---|
| Support/holding loops on a subdivision cage (closer = tighter highlight) | Bake source high poly; organic-ish hard surface | Preview smoothing; don't model while it's on, it hides cage problems (Villanueva ch.6) |
| Destructive bevels | Final shapes only | Applied too early, they leave corner triangles that break loop edits (Villanueva ch.6) |
| Uniform micro-bevels (chamfers/fillets) on non-subdivided meshes | Real-time hard surface without a bake, or hero edges | Razor-sharp 90° edges look cheap. Fix overlapping acute tips by moving vertices, not by dropping the bevel (Vaughan ch.7) |
| Non-destructive bevel modifiers | Fast hard-surface iteration | Mainstream today (industry practice) |
| Subdivision crease weights | Avoid for exchange | They don't survive moving between tools; real holding geometry is safer for games (Vaughan ch.4) |

**Triangles in the final game mesh**
- The engine triangulates everything, so the final mesh may contain triangles anywhere except deformation hotspots, as long as the count stays inside budget (Vaughan ch.6).
- Triangulate consistently before the final bake and export, so the baker and the engine use the same diagonals. Use a shared tangent basis (MikkTSpace or the engine's own) (industry practice).

**Silhouette edges vs. deformation edges**
- *Silhouette edges* sit on curves you see in profile (rims, cylinders, shoulders). Spend triangles here, especially in low-poly work.
- *Deformation edges* are the loops at joints. Spend triangles here only on parts that move.
- Interior flat areas get neither (Villanueva ch.3, ch.6; Vaughan ch.6).

### Step 4: UV rules
1. **Decide surface visibility before topology lock.** Recheck variants before UVs, weight transfers and correspondence maps depend on stable indices.
2. **Projection by shape:** planar, cylindrical, automatic multi-plane (good for a first hard-surface pass), or seam-and-unfold (organic) (Villanueva ch.5).
3. **Seams:** hide them in low-visibility places, such as the inside of arms, the back of the head and under overhangs (Vaughan ch.13). Sew shells together to **keep the shell count low**: every seam splits vertices and can show offsets (Villanueva ch.5). Wherever a hard edge exists, cut a UV seam there too (industry practice).
4. **Distortion:** preview a checker texture and aim for even, square checks (Villanueva ch.5).
5. **Texel density:** choose one project value in px/m and apply it to every asset in the same tier. At a fixed density, a smaller map means each shell takes up more of the 0–1 space (Villanueva ch.5). If an asset needs more than the map budget allows, rescale it, split it across material IDs (each material is its own 0–1 tile), or lower its tier (Villanueva ch.5, ch.7).
6. **Packing:** pack unique shells into 0–1 with no overlap and clean 45° or 90° rotations. Place priority islands first (Villanueva ch.5; Vaughan ch.13).
7. **Mirroring and overlaps:** mirrored or stacked shells save space, but the mirrored side gets identical wear and decals.
   - For baking, offset the mirrored shells by +1.0 in U so bake rays don't clash; the shader's wrapping reuses 0–1 at runtime (Villanueva ch.7). Only do this if the texturing tool and shader support it.
   - Tangent-space normal maps need a handedness sign for mirrored UVs (Akenine-Möller ch.6, ch.16).
   - UV repeated hardware such as bolts **before** duplicating it (Vaughan ch.2).
8. **Padding/gutters:** leave space between shells so mips don't bleed. If you atlas, pad gutters and build mips per sub-image (Akenine-Möller ch.6). Lightmap UVs (UV2) must be unique and non-overlapping, have a half-texel margin and no mips, with ~20 cm/texel as the book's baseline (Akenine-Möller ch.11).

### Step 5: High poly / sculpt and retopology
- **Hard surface:** duplicate `*_low` to `*_high` in the same position. Add centerlines and support loops. Add small parts (vents, bolts, panels) as **floaters**: separate pieces hovering just above the surface and parented under `*_high`. Keep the silhouette **exactly the same** as the low (Villanueva ch.6).
- **Organic:** sculpt without worrying about topology, remeshing whenever the surface stretches. Work primary → secondary → tertiary, and keep gear as separate subtools. Break symmetry and pose slightly at the end (Vaughan ch.12).
- **Retopology:** automatic remeshing is fine for static, unrigged, un-UV'd pieces. Do manual edge-loop retopo for anything that animates or needs clean UVs (3dtotal Anatomy, "3D male Pt 02" p.102). Pose limbs and digits slightly apart first so they don't fuse (same). Align loops to joints, orifices and muscles, test the projection as you go, and strip redundant polygons from flat areas (Vaughan ch.13).

### Step 6: Baking
**Prep**
- Align high and low in the same bake space. On export copies handle mirrored winding, tangents, transforms and material groups as the baker expects. Leave live bind data intact (Villanueva ch.7).
- **Normals on the low poly:** the two sources disagree.
  - Villanueva softens all low-poly normals before baking (ch.7). This works only if the baker and the engine share the same tangent basis, and it puts heavy gradients into the normal map.
  - The usual hard-surface practice is to **split hard edges where UV seams are (with padding)**, or to use face-weighted normals (industry practice). For non-baked meshes, angle-weighted vertex normals with explicit crease splits at roughly 20–50° (Akenine-Möller ch.16).
  - Use soft normals with a synced tangent basis for organics. Use split edges or weighted normals for hard surfaces with large flat panels.
- **Cage:** use an inflated copy of the low (or the baker's ray distance) that fully encloses the high (industry practice). Tune the front and back ray distances when rays miss (Villanueva ch.7).
- **Overlapping parts:** bake exploded (move parts apart) or match meshes by name so neighbors don't project onto each other (industry practice).

**Maps:** normal, world-space normal, AO, curvature, position and thickness. Use about 4×4 anti-aliasing and inspect every map straight away (Villanueva ch.7). Match the normal-map green channel to the engine: **OpenGL +Y vs. DirectX −Y** (Villanueva ch.7). Some sculpting tools also export with the opposite green channel, so confirm it every time (Vaughan ch.13).

**Common bake artifacts → fix**
| Artifact | Likely cause | Fix |
|---|---|---|
| Dents read as bumps (lighting inverted) | Wrong green channel | Flip G or change the bake/export preset to the engine's convention (Villanueva ch.7; Vaughan ch.13) |
| Missing or black patches | Rays miss; cage/distance too small | Increase ray distance or the cage (Villanueva ch.7) |
| Detail from a neighboring part projected on | Overlapping meshes | Exploded bake / match by name (industry practice) |
| Skewed bolts and panels | Rays not perpendicular on curved or bevelled lows | Edit cage normals, add support geometry, or use floaters (industry practice) |
| Visible seam lines | Hard edge not on a UV seam; too little padding | Split UVs at hard edges and increase padding (industry practice) |
| Shading gradients or smudges in engine | Tangent basis or triangulation mismatch | Triangulate before baking; use the same tangent space in baker and engine (industry practice) |
| Wavy lines on cylinders | Too few low-poly segments for the high's silhouette | Add segments or change the silhouette split (industry practice) |
| Mirrored side broken | Overlapping UVs baked together | Offset mirrored shells out of 0–1 during the bake (Villanueva ch.7) |
| Faceted edges on silhouettes | Detail baked that should be geometry | Move it to the low poly (silhouette rule) (Villanueva ch.6) |

### Step 7: Texturing (summary; full rules in module 12)
Stack layers from the bottom up: bare substrate → paint or coating → wear and grime. Drive masks from the baked maps: curvature for edge wear, AO for crevice dirt, position for gradients. Decals should write only the channels they need (Villanueva ch.7). Keep textures **as separate files**, not embedded in the model file, so they can be version-controlled, compressed and channel-packed (industry practice).

### Step 8: Rigging and skinning
- Distinguish gameplay origin, motion root, pelvis and center of mass. A ground-plane root with pelvis offsets is one option. Locate mechanical pivots on the axle. Check joint orientation on both sides.
- Use editable controls, a declared default pose, IK for chosen contacts and FK for arcs. Match chains at switches. Bake unsupported constraints for export.
- Rigid parts can use sockets, rigid weighting or a supported hierarchy. Verify a single transform owner.
- Keep an editable source. Test reparenting and cleanup on a copy before touching skin or driver dependencies.
- **Rest pose.** Agree bind, retarget and modeling poses with the rigger. A- and T-poses are options. Match the existing reference (Vaughan ch.14).
- Cap skin influences per vertex at the engine or platform limit, normalize the weights, and test extreme poses (rigging practice).

### Step 9: Animation export
- Declare clip sample rate, playback rate and the game clock. Check continuity of pose and velocity across a loop, allowing intentional travel. Avoid a doubled end pose or event. Verify clips after compression.
- For runtime variation such as foot placement on slopes, use blending and IK instead of authoring a clip for every case (Villanueva ch.8–9). See [07-animation.md](07-animation.md).

### Step 10: Naming, scale, pivots, transforms, export hygiene
| Item | Rule |
|---|---|
| Names | `<type>_<desc>_<name>_<idx>`; prefixes such as `jnt_`, `ctrl_`, `mat_`; suffixes `_low`, `_high`, `_grp`, sides `_l_`/`_r_` (Villanueva ch.4, ch.8). No default node names or empty groups. |
| Stable paths | Keep stable IDs and slot assignments. Check metadata and the reimport process before changing paths. Preserve a previous revision. |
| Units/scale | Check authored units, conversion and the imported measurement of a known dimension in render and physics. |
| Transforms | Apply the project convention to an export copy. Check reflected winding, joint axes and bind pose after conversion. |
| Pivots | Record the support plane, up axis and origin for characters. Place hinges on their axle, modular pieces at the agreed snap point and static props at the project pivot. |
| Forward axis | Pick one facing convention per project (Vaughan uses +Z) and record it (Vaughan ch.14). |
| Combine | Merge sub-meshes by **moving unit**, e.g. thigh, shin and foot as separate rigid pieces (Villanueva ch.4). |
| Root | Put everything under one named root group (Villanueva ch.4). |

### Step 11: LODs and collision
**LODs**
1. Choose LOD count from projected error and scene cost. Simplify rig and shading as well as geometry. Test a distant impostor or cull where the object can disappear safely (Akenine-Möller ch.19).
2. Switch by **projected screen area** with a hysteresis band. The book's example drops at 10% coverage and comes back at 12%. Hide the switch with a short dither or fade (Akenine-Möller ch.19).
3. Name them `_LOD0`, `_LOD1`, and so on, and keep the same pivot and material slots in every LOD (industry practice).
4. Why it matters: tiny triangles waste pixel shading (GPUs shade in 2×2 quads, so a 1-pixel triangle costs 4 invocations) and can saturate triangle setup (Akenine-Möller ch.3, ch.18, ch.23).
5. Protect the silhouette first when reducing. Remove interior loops and deformation loops that can't be seen at that distance (industry practice).

**Collision** (runtime practice)
- Make a separate, far simpler mesh from primitives (box, sphere, capsule) or a few convex hulls. Never reuse the render mesh for dynamic objects.
- Keep it closed and convex per piece. Match the walkable surface closely, but leave out decorative detail. Smooth steps into ramps where the character controller needs it.
- Follow the engine's naming convention for collision meshes (check its docs). Test it in engine with the player capsule.

### Step 12: Engine integration and validation
Import into the project’s asset structure. Remap slots and verify color and data encodings against the shader. Save and reopen. Test a gray model before a full rig and an early bind before final detail. Verify motion, the closest shot and a constrained tier. Check [current official documentation](../../game-director/engine/engine-protocol.md) for editor-specific behavior.

## Specialized workflows

For production characters use [human anatomy and construction](14-character-modeling-and-anatomy.md), [skin, rig and physical movement](15-rigging-skinning-and-physics-animation.md) and [wardrobe simulation](16-garment-modeling-and-cloth-simulation.md). Check the exported interaction with [the acceptance sheet](../templates/character-acceptance.md).

[Character, kit and detail workflows](details/asset-specializations.md) — Check anatomy, modular environment kits and the points where a low-poly pipeline diverges from a high-fidelity one.

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Asset wrong size or rotated in engine | Units, axis or transform mismatch | Round-trip a marked dimension, compare bind transforms and inspect collision scale |
| Faces missing or inside-out | Mirrored transform, winding, culling or normals | Inspect triangle order on the exported copy, then tangent parity and normals |
| Pinching at elbows or knees | Too few, too many, or badly spaced loops; poles at the joint | Rule of Three, hinge skew, move poles away (Vaughan ch.2, ch.6) |
| Odd shading on flat faces | N-gons, concave quads, inconsistent triangulation | Quad/tri cleanup, rubber-band test, triangulate before baking (Villanueva ch.3) |
| Blurry asset next to sharp one | Inconsistent texel density | Re-scale UVs to project px/m (Villanueva ch.5) |
| White halos at metal edges | Low texel density across metallic borders | Raise density or widen the transition (McDermott Pt.2) |
| Bumps look like dents | Normal green channel mismatch | Match OpenGL/DirectX convention (Villanueva ch.7) |
| Normal-mapped silhouette looks polygonal | Silhouette detail was baked | Move it to the low poly (Villanueva ch.6) |
| Rig breaks after a mesh fix | Topology changed after skinning | Freeze topology at sign-off; transfer weights (Villanueva ch.1) |
| Animation missing in engine | IK/constraints not baked on export | Enable bake animation (Villanueva ch.9) |
| Rig or skin deformers gone | Global history delete | Clean history per object (Villanueva ch.4) |
| References broken after an update | File or material slot renamed | Restore the last working IDs and check references on a clean reimport |
| LOD popping or flicker | No hysteresis; silhouette collapses | Hysteresis band, dither, protect silhouette (Akenine-Möller ch.19) |
| Frame cost high on dense distant meshes | Subpixel triangles, no LODs | Add LODs and cull small objects (Akenine-Möller ch.19, ch.23) |
| CPU-bound with many small props | Too many draw calls | Instancing, local merging (Akenine-Möller ch.18) |
| Kit seams visible | Mismatched edge profiles, texel density or pivots | Shared grid, trims, density (industry practice) |
| Character looks "off" | Proportions: small hands, long forearms, round skull, perfect symmetry | Audit against the canon; break symmetry on a layer (3dtotal Anatomy p.99, p.114–115) |

---

## Checklist

**Pre-model**
- [ ] Spec sheet filled in: tier, camera distance, triangle cap, maps, texel density, LODs, animation list
- [ ] Multi-angle and orthographic references at meter scale; human scale block present
- [ ] Deformation specs and rest pose agreed with rig/animation
- [ ] Design is original; references used for principles only

**Mesh**
- [ ] Triangle count (not quads) within budget
- [ ] Stable export triangulation, intentional boundaries, no stray or degenerate geometry, covered regions checked per variant
- [ ] Supporting loops tested in working bends, blink and closure verified where applicable
- [ ] Silhouette holds from 360° at gameplay distance
- [ ] Hard-surface edges catch highlights (support loops, bevels or baked bevels)

**UVs and bake**
- [ ] Even checker; seams hidden; shell count low; hard edges match UV seams
- [ ] Texel density matches the project value for this tier; padding is enough
- [ ] No unintended overlaps; mirrored shells handled (offset for bake, handedness sign)
- [ ] Low and high aligned; floaters under `*_high`; cage or ray distance covers the high
- [ ] Normal green channel matches engine; same tangent basis and triangulation in baker and engine
- [ ] Every baked map inspected; no misses, skew or bleeding

**Rig and animation**
- [ ] Motion root, pelvis, joint axes, reference pose and default controls confirmed
- [ ] Moving attachments have one owner, correct space switches and stable sockets
- [ ] Skin weights normalized and within the influence cap; extreme poses tested
- [ ] Clips named, trimmed, looped where needed; animation baked on export

**Export and engine**
- [ ] Imported units, transforms, orientation, pivots and contact planes verified against the working reference
- [ ] Names follow convention; no default names or empty groups; one root group
- [ ] Textures kept separate; color maps sRGB, data maps Linear
- [ ] LOD0–n present, matching pivots and slots, screen-size thresholds set
- [ ] Simple collision present and tested with the player
- [ ] Viewed in engine under several lighting setups and at gameplay distance

---

## Numbers and rules of thumb

All of these are heuristics. Set project-specific numbers and confirm them in the vertical slice.

| Rule | Value | Source |
|---|---|---|
| Triangle math | quad = 2 tris; n-gon = n−2 tris; subdivision level L multiplies quads by 4^L | Vaughan ch.6 |
| Subdivision blow-up example | ~1.9k cage quads → ~62k tris at level 2 | Vaughan ch.6 |
| Segments per bend | 3 (Rule of Three) | Vaughan ch.6 |
| Work ratio | ~90% moving verts / 10% adding polys; keep the last ~10% of the schedule for pipeline prep | Vaughan ch.6, ch.9 |
| Human scale block | 0.4 × 1.8 × 0.4 m | Villanueva ch.3 |
| Baseline texel density | 512 px/m at 2048 maps, the midpoint between blurry 256 and heavy 1024 | Villanueva ch.5 |
| Texel density by tier | Mobile ≈ 128–256 px/m; mid-tier ≈ 512; AAA hero or first-person ≈ 1024–2048 | industry practice |
| Texture to pixel | ≤ 1 texel per screen pixel at the target view to avoid shimmer; mips and anisotropic filtering cover the rest | Akenine-Möller ch.5–6 |
| UV pack rotations | 45° or 90° | Villanueva ch.5 |
| Mirror bake offset | +1.0 U | Villanueva ch.7 |
| Bake anti-aliasing | 4×4 subsampling | Villanueva ch.7 |
| UV padding | ~2 px per 256 px of map (≈ 8 px at 1024, 16 px at 2048) | industry practice |
| Lightmap density | ~20 cm/texel baseline | Akenine-Möller ch.11 |
| Smoothing/crease split angle | ~20–50° | Akenine-Möller ch.16 |
| LOD count / switching | 3–4 LODs; projected-area thresholds with hysteresis (e.g. 10% down / 12% up) | Akenine-Möller ch.19 |
| LOD reduction per step | ~50% of the previous LOD's tris | industry practice |
| Tiling repetition | visible after ~3 tiles | Akenine-Möller ch.6 |
| Frame budget | 16.67 ms at 60 Hz, 33.33 ms at 30 Hz | Akenine-Möller ch.18 |
| Baseline animation rate | 30 fps in the source; action and VR games often run 60 | Villanueva ch.9; industry practice |

**Relative polygon budgets (order of magnitude, industry practice; replace with project numbers)**
| Asset tier | Low-poly / mobile / VR | Mid-tier PC/console stylized | Current AAA PC/console |
|---|---|---|---|
| Hero character (LOD0) | ~1k–10k tris | ~10k–40k | ~50k–150k+ |
| Secondary character or creature | ~0.5k–5k | ~5k–20k | ~20k–60k |
| Hero prop or first-person weapon | ~0.5k–5k | ~5k–20k | ~20k–60k+ |
| Small background prop | <0.5k | ~0.2k–2k | ~0.5k–5k |
| Modular kit piece | <0.5k | ~0.2k–2k | ~1k–10k |

Historical triangle counts illustrate where artists spent detail. Derive current limits from the device, actual shot and co-visible assets. Verify current support for virtualized geometry and the fallback.

---

## Genre notes

| Genre / context | Guidance |
|---|---|
| First-person shooter | First-person weapons and hands are the closest assets in the game: highest texel density and real geometry on the silhouette. World props are seen at mid range, so LODs matter a lot (Villanueva ch.6; industry practice) |
| Third-person action | The hero is on screen all the time, so spend the budget on character deformation (shoulders, hips, face) and readable silhouettes from behind |
| Isometric / top-down / fixed camera | Delete faces that are never seen. Spend triangles on the top silhouette. Texel density can drop on vertical faces you never see up close (Villanueva ch.6; industry practice) |
| Side-scroller in 3D | Model one face for the camera plane. Depth only where the silhouette or lighting needs it |
| Open world | Strict texel density and map caps. Oversized assets break streaming budgets, so rescale, split materials or LOD them (Villanueva ch.5). Impostors for distant vegetation (Akenine-Möller ch.19) |
| Mobile / web | Minimize UV shells, maximize packing, cap map sizes (Villanueva ch.5). Low-poly flat shading and vertex colors cut texture binds (Akenine-Möller ch.20) |
| VR | Keep the frame rate steady. Use real geometry instead of parallax tricks, since parallax occlusion breaks stereo depth (Akenine-Möller ch.6, ch.18) |
| Stylized / toon | Outline-by-hull techniques need welded, averaged corner normals, so plan hard edges with that in mind (Akenine-Möller ch.15) |

---

## Pitfalls

- Modeling from memory or from other people's renders, which compounds their errors (Villanueva ch.1; Vaughan ch.3).
- Waterfall thinking: first engine import after polish (Villanueva ch.9).
- Counting quads or cage polygons instead of triangles (Vaughan ch.6).
- Detailing before the silhouette and proportions are locked (Vaughan ch.10, ch.12).
- Modeling with smooth preview turned on, which hides bad cage topology (Villanueva ch.6).
- Changing topology after UVs or skin without a plan (Villanueva ch.1).
- Applying transforms blindly to a live rig or ignoring reflected winding.
- Deleting history globally on rigged scenes (Villanueva ch.4).
- Too many UV shells; inconsistent texel density (Villanueva ch.5).
- Losing attachment ownership or editability when baking animation or exporting a hierarchy.
- Relying on unsupported constraints or unverified preview-only changes.
- Subdivision crease weights in an exchange pipeline (Vaughan ch.4).
- Perfect symmetry on faces and bodies, which looks uncanny (Vaughan ch.9; 3dtotal Anatomy p.114).
- A lifeless, stiff T-pose in showcase renders, or a dynamic pose sent to the rigger (3dtotal Anatomy p.101; Vaughan ch.14).
- Leaving hands and feet until last (3dtotal Anatomy p.98).
- Copying another game's mesh, silhouette or kit layout. Take the principle and design your own.

---

## Related modules

- [12-materials-pbr-and-tech-art.md](12-materials-pbr-and-tech-art.md): PBR maps, color space, shaders, performance
- [05-character-design.md](05-character-design.md): shape language, proportion intent, model sheets
- [06-environment-design.md](06-environment-design.md): worldbuilding, landmarks, kit usage in layouts
- [07-animation.md](07-animation.md): clip lists, timing, game animation constraints
- [../styles/low-poly-3d.md](../styles/low-poly-3d.md): low-poly track budgets and look
- [../styles/aaa-3d.md](../styles/aaa-3d.md): AAA track budgets and look
- [../templates/asset-spec-sheet.md](../templates/asset-spec-sheet.md): fill-in spec for every asset

---

## Sources

- Villanueva, N. (with N. Asport). *Beginning 3D Game Assets Development Pipeline*. Apress, 2022.
- Vaughan, W. *[digital] Modeling*. New Riders, 2012.
- Legaspi, C. et al. *Anatomy for 3D Artists: The Essential Guide for CG Professionals*. 3dtotal Publishing, 2015 (cited as "3dtotal Anatomy").
- Akenine-Möller, T., Haines, E., Hoffman, N. et al. *Real-Time Rendering*, 4th ed. CRC Press, 2018.
- McDermott, W. *The PBR Guide (Parts 1 & 2)*, 3rd ed. Allegorithmic, 2018 (texel density and color-space points only).

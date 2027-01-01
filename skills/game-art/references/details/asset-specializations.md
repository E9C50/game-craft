# Character, kit and detail workflows

Start here after basic scale and camera checks. Choose one representative asset and verify that the next artist can reproduce the process. Return to [the main guide](../11-3d-modeling-and-asset-pipeline.md) for the working steps, checklist and chapter references.

## Character modeling with anatomy
Use the [full human workflow](../14-character-modeling-and-anatomy.md) for individual measurements and movement. The table records one set of historical drawing aids. Adapt them to the actual person and rig.

**Construction examples**

| Measure | Value | Source |
|---|---|---|
| Example figure height | 8 head heights | 3dtotal Anatomy, "2D male Pt 01" p.18; "3D female" p.141 |
| Arm / leg | about 3 / about 4 heads | 3dtotal Anatomy p.141 |
| Hand | 1 head height | p.19 |
| Foot | about forearm length | "3D male" p.98 |
| Shoulders | about 2 head heights | p.19, p.141 (see note below) |
| Torso | rib cage 2/3 : pelvis 1/3 | p.95 |
| Skull | highest and widest point about 2/3 of the way back; not a sphere | p.99 |
| Face grid | crown-to-chin in 4 parts; eye gap = 1 eye width; inner eye corners line up with the nostrils; pupils line up with the mouth corners | p.21 |
| Ear | from the outer eye corner to the bottom of the nose | p.108; Vaughan ch.10 |
| Thumb splay at rest | about 40° | p.107 |

- **Construction guides.** A two-head shoulder span is one drawing example. Check the individual reference, gesture, body type, costume and intended silhouette. Distinguish the four-part crown-to-chin guide from the three-part hairline-to-chin guide (3dtotal, pp. 19, 21, 108 and 141).
- **Stylization ranges:** realistic ≈ 7–8 heads, heroic ≈ 8–9, stylized ≈ 4–6, chibi ≈ 2–3. Bigger heads and hands read better at small screen sizes (illustrative ranges). Push proportions on purpose and keep the landmarks consistent.
- **Landmarks to place early:** C7 vertebra, clavicles, acromion, scapulae, iliac crest/ASIS, greater trochanter, patella, fibula head, tibial crest, malleoli (the inner ankle bone sits higher than the outer) (3dtotal Anatomy p.51, p.95, p.106).
- **Build order:** box torso → girdles → limbs **plus hand and foot proxies early** → audit proportions while parts are separate → merge (3dtotal Anatomy p.94–101). For heads: eyeball first, then lids around it. Likeness depends heavily on the eyes (Vaughan ch.9; 3dtotal Anatomy p.230).
- **Variation.** Fit body masses, landmarks and asymmetry to the individual under reference lighting. Compare compression and extension in the poses the role requires.
- **Finishing:** break symmetry on a separate layer so it can be undone. Rotate lights and use a glossy matcap to reveal flat areas (3dtotal Anatomy p.114–115). Hands that are too small and forearms that are too long are the classic misses (p.98, p.115).
- **Faces:** if the game needs expressions, build loops that support the expression muscles (zygomaticus, frontalis, corrugator, orbicularis) and test against a neutral face (3dtotal Anatomy p.163–167; Vaughan ch.9). For shape language and costume, see [05-character-design.md](../05-character-design.md).

## Modular environment kits
Akenine-Möller chs. 6, 18 and 19 cover rendering. The following modular-kit conventions are production examples.
1. Choose a **grid unit** in meters, sized to the player's collision and the camera. Every piece snaps to it, with pivots on grid corners.
2. Build a minimal set first: wall, corner (inner and outer), floor, doorway, trim, cap, stairs. Test greyboxed layouts in engine before detailing.
3. Pieces share **one texel density**, matching edge profiles and shared trim sheets or tiling materials, so seams vanish.
4. Break up repetition. Inspect the expected route for repeated landmarks or conspicuous patches. Vary decals, vertex blends and props where they clarify the location.
5. Performance: **instance** repeated pieces. Combine static pieces that share a material locally, never across the whole map. Use texture arrays where they fit, which keep mips and wrapping clean, or atlases with padding (Akenine-Möller ch.6, ch.18, ch.19).
6. Give static kit pieces lightmap UVs if the lighting is baked (Akenine-Möller ch.11). For layout, landmarks and storytelling, see [06-environment-design.md](../06-environment-design.md).

## Low-poly 3D vs. AAA 3D: where the workflow forks
| Stage | Low-poly / stylized | AAA / realistic |
|---|---|---|
| Detail source | Geometry plus flat colors or a palette texture. Often no high poly or bake | Sculpt or support-loop high poly → bake to low |
| Topology focus | Silhouette edges. Every triangle visible. Deliberate faceting | Deformation loops, silhouette, then bake fidelity |
| Shading | Flat shading through split normals or non-interpolated attributes. Vertex colors or palette swatches cut texture binds (Akenine-Möller ch.5, ch.16, ch.20) | Smooth or weighted normals plus tangent-space normal maps, full PBR set |
| UVs | Shells scaled down onto palette swatches; overlaps fine (industry practice) | Unique, consistent density, padded; UV2 for lightmaps |
| Texel density | Often irrelevant (palette) or deliberately low and chunky | Strict project px/m per tier |
| LODs | Few, sometimes none for small props. Silhouette pops show, so fade or dither | Measured screen-size tiers and an impostor only where it preserves the intended view |
| Rigging | Fewer bones; rigid parts are common | Full body plus face (blendshapes or joints), correctives |
| Risk | Looks unfinished if silhouettes are timid or triangle density is uneven | Bake, texel and budget creep; slow iteration |

Style specifics: [../styles/low-poly-3d.md](../../styles/low-poly-3d.md), [../styles/aaa-3d.md](../../styles/aaa-3d.md).

## Sources

Vaughan, *[digital] Modeling*, chs. 3, 9 and 10, and 3dtotal, *Anatomy for 3D Artists*, selected pages as indicated above. Akenine-Möller et al., *Real-Time Rendering*, chs. 6, 18 and 19 for filtering and level of detail. The kit layout and tier examples are production guidance. See [coverage](../../SOURCES.md).

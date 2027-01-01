# Art and audio sources

These 20 works support [the art modules and four style tracks](SKILL.md). The last column uses module numbers. Chapter and section references in the guides point to the relevant ideas. The example cameras, palettes, timings and production budgets are project examples. Validate them with real captures.

| ID | Work | Focus in the available material | Modules |
|---|---|---|---|
| A01 | Andrew Loomis, *Creative Illustration* (1947) | Layout, value plans, edge selection and storytelling, especially pp. 28–51, 81–105 and 179–184 | 01, 02, 05 |
| A02 | James Gurney, *Color and Light* (2010) | Chs. 2–4, 7 and 10–11, light sources, planes, gamut control and atmosphere | 01, 10, 12 |
| A03 | Marcos Mateu-Mestre, *Framed Ink* | Chs. 1–4, value masses, framing, continuity and eye flow | 02, 04, 10 |
| A04 | Marcos Mateu-Mestre, *Framed Ink 2* | Chs. 1–2 and 7, composition energy, boundaries and divisions | 02, 04 |
| A05 | Scott Robertson and Thomas Bertling, *How to Draw* (2013) | Chs. 2–9, perspective, projection, construction and functional form | 01, 05, 06 |
| A06 | Scott Robertson and Thomas Bertling, *How to Render* (2014) | Light, shadow, reflectivity and surface response | 01, 10, 12 |
| A07 | Molly Bang, *Picture This: How Pictures Work*, anniversary edition (2016) | Sections 7 and 11, shape relationships and controlled visual experiments | 01, 02, 05 |
| A08 | Bruce Block, *The Visual Story*, 3rd ed. (2021) | Chs. 1–10, contrast, affinity, seven visual components and sequence structure | 01–04, 08–10 |
| A09 | Hans P. Bacher, *Dream Worlds* (2006) | Chs. 3, 6, 8–10, 14–15, art direction, staging, cast and color scripts | 02, 03, 05, 06, 10 |
| A10 | James Gurney, *Imaginative Realism* (2009) | Chs. 3–9 and 12, research, maquettes, believable figures, architecture and technology | 03, 05, 06 |
| A11 | Frank Thomas and Ollie Johnston, *The Illusion of Life* (1981) | Chs. 3, 10 and 15–17, animation principles, effects, character and acting | 05, 07, 08, 15–16 |
| A12 | Richard Williams, *The Animator's Survival Kit*, expanded edition (2009) | Timing and spacing, locomotion, weight, acting and flexibility | 05, 07, 08, 14–16 |
| A13 | Joseph Gilland, *Elemental Magic*, vol. II (2012 text) | Chs. 1–6, flow, water, fire, smoke, impact and stylized effects | 08 |
| A14 | Michael Azzi, *Pixel Logic*, early-access material (2017) | Available chs. 1–6, including lines, anti-aliasing, clusters and palette | Pixel 2D, HD-2D |
| A15 | William Vaughan, *[digital] Modeling* (2011/12) | Chs. 3, 7–10, reference, hard surfaces, heads and character topology | 05, 11, 14, Low-poly, AAA |
| A16 | 3dtotal, *Anatomy for 3D Artists* (2015) | Foundational forms and selected sculpting demonstrations | 05, 11, 14, AAA |
| A17 | Wes McDermott, *The PBR Guide*, 3rd ed. (2018) | Parts 1 and 2 in a single volume, physical theory and artist workflows | 11, 12, AAA |
| A18 | Tomas Akenine-Möller, Eric Haines, Naty Hoffman and colleagues, *Real-Time Rendering*, 4th ed. (2018) | Pipeline, shading, texturing, shadows, visibility and optimization | 08, 10–12, 3D tracks |
| A19 | Nova Villanueva with Natalie Asport, *Beginning 3D Game Assets Development Pipeline* (2022) | Reference, modeling, retopology, UVs, baking, materials and integration | 11, 12, 14–16, 3D tracks |
| A20 | Richard Stevens and Dave Raybould, *Game Audio Implementation* (2016) | Sound design, spatial response, music states, dialogue and mixing, separated from historical editor instructions | 13 |

## Coverage and current practice

The working notes for Loomis, both Gurney books, both *Framed Ink* books, *The Illusion of Life* and *Anatomy for 3D Artists* rely on selected pages from scans. They support the specific topics above. They do not establish cover-to-cover coverage. The available *Pixel Logic* material ends at chapter 6. The effects material is Gilland's volume II. The PBR guide combines two parts and counts once. Section names are safer than scan positions across editions.

[Design sources](../game-design/SOURCES.md) also supply player psychology, movement, level design, usability and testing. [HD-2D](styles/hd-2d.md) and [UI](references/09-ui-art.md) link to additional non-book sources. Device-specific presets, engine APIs, import behavior and platform accessibility requirements require a fresh check. No scans or extracted book text are needed to run the skill.

## Specialist references beyond the book shelf

The following references support methods in the realistic 3D track and modules 14–19. They are separate from the 51-work book and paper count. These are starting points for specific claims. The project still needs a fresh [engine and version check](../game-director/engine/engine-protocol.md).

| Topic | Source and scope |
|---|---|
| Light and air | [Diffuse surfaces](https://www.pbr-book.org/4ed/Reflection_Models/Diffuse_Reflection), [transmittance](https://www.pbr-book.org/4ed/Volume_Scattering/Transmittance), [atmosphere](https://dev.epicgames.com/documentation/en-us/unreal-engine/sky-atmosphere-component-in-unreal-engine) and [fog](https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine) distinguish physical quantities from renderer controls |
| Render path and reconstruction | [Unreal temporal upscaling](https://dev.epicgames.com/documentation/unreal-engine/anti-aliasing-and-upscaling-in-unreal-engine), [Unity render pipelines](https://docs.unity3d.com/6000.0/Documentation/Manual/choose-a-render-pipeline.html), [Godot renderers](https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html) and [Cycles](https://docs.blender.org/manual/en/5.1/render/cycles/introduction.html). Use the installed version for actual choices |
| Faces and eyes | [USC ICT](https://vgl.ict.usc.edu/Research/CFPC/) for face capture and [Disney Research](https://studios.disneyresearch.com/2014/11/19/high-quality-capture-of-eyes/) for eye appearance and geometry |
| Facial actions and hair | [FACS overview](https://www.paulekman.com/facial-action-coding-system/) for describing visible movement, [MetaHuman video capture](https://dev.epicgames.com/documentation/metahuman/metahuman-animator-video-capture-guidelines-in-unreal-engine) and [groom tiers](https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-level-of-detail-for-grooms-in-unreal-engine) for example workflows |
| Scene-referred color and look development | [Academy Color Encoding System overview](https://docs.acescentral.com/background/overview/) and [output transforms](https://docs.acescentral.com/system-components/output-transforms/) explain the distinction between scene values and display rendering. [Filament materials](https://google.github.io/filament/main/materials.html) provides a specific shading model |
| Realistic environment production | [Unity's photogrammetry case](https://unity.com/blog/engine-platform/photogrammetry-real-world-objects-into-digital-assets) and [Epic's virtualized geometry overview](https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine) illustrate processing and renderer-dependent limits |
| Material bindings | [glTF material specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) and [texture transform extension](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_texture_transform/README.md). Compare a [calibration export](templates/material-import.md) with the destination |
| Vertex skinning | [Khronos glTF 2.0](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html), sections on binary layout and skins, and [the skin tutorial](https://github.khronos.org/glTF-Tutorials/gltfTutorial/gltfTutorial_020_Skins.html) for joint order, bind matrices and weights |
| Correctives and twist | [Lewis, Cordner and Fong](https://scribblethink.org/Work/PSD/PSD.pdf) on pose-dependent displacement and [Kavan et al.](https://users.cs.utah.edu/~ladislav/dq/index.html) on dual-quaternion skinning |
| Contacts and body response | [Kovar, Schreiner and Gleicher](https://graphics.cs.wisc.edu/Papers/2002/KSG02/) on foot contact, [Tan, Liu and Turk](https://www.jie-tan.net/project/spd.html) on stable proportional-derivative control and [Epic's physical animation guide](https://dev.epicgames.com/documentation/unreal-engine/physics-driven-animation-in-unreal-engine?lang=en-US) for an implementation example |
| Soft tissue | [Pons-Moll et al., Dyna](https://virtualhumans.mpi-inf.mpg.de/papers/ponsmollSIGGRAPH15Dyna/ponsmollSIGGRAPH15Dyna.pdf) on learned dynamic shape and [SideFX](https://www.sidefx.com/docs/houdini/muscles/overview) on a layered muscle and tissue workflow |
| Cloth deformation and contact | [Baraff and Witkin](https://publications.ri.cmu.edu/large-steps-in-cloth-simulation) on implicit simulation, [Bridson, Fedkiw and Anderson](https://graphics.stanford.edu/papers/cloth-sig02/) on friction and collision, [Baraff, Witkin and Kass](https://graphics.pixar.com/library/UntanglingCloth/paper.pdf) on tangling |
| Solver steps | [Macklin et al., XPBD](https://mmacklin.com/xpbd.pdf) and [Small Steps](https://mmacklin.com/smallsteps.pdf) motivate testing compliance, iterations and substeps separately |
| Production cloth | [SideFX cloth](https://www.sidefx.com/docs/houdini/vellum/clothsimulation.html), [Marvelous Designer fabric axes](https://support.marvelousdesigner.com/hc/en-us/articles/47358420149017-FABRIC-PHYSICAL-PROPERTIES-Adjust-Stretch-Weft-Warp-Shear) and [Epic's panel cloth](https://dev.epicgames.com/documentation/unreal-engine/panel-cloth-editor-overview) show different representations and controls |

The Rain Exchange scene, acceptance tolerances, probe calculations, animated strip, material tile, scripts and examples are original training material. The strip is a two-joint calibration mesh. None of these examples imply a measured production character, target device or licensed third-party model.

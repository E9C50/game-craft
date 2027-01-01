# Choosing and verifying a rendering pipeline

Use this when “AAA,” “realistic,” “cinematic,” “like a photograph” or “ray traced” is the only technical direction, or when a project has the assets but the delivered image fails. Tie each recommendation to a shot, a specific artifact and a test. For asset creation, locations, outsourcing and the content pipeline start with [Rain Exchange](../styles/aaa-3d.md). For an actor framed closely, pair this with [digital human performance](18-digital-human-performance.md).

For deciding if specific effects are necessary, use [light transport and atmosphere](19-light-transport-and-atmosphere.md).

Go directly to [choosing a path](#make-a-renderer-decision), [one frame](#follow-one-frame), [material and light](#calibrate-radiance-and-materials), [temporal defects](#make-motion-part-of-approval) or [frame times](#measure-the-event-that-breaks-the-shot). The example targets are proposals for an original game, never claims about a shipped title.

## Convert an adjective into a deliverable

Ask what the viewer has to believe. “A wet platform at night” needs reflected structure, plausible drainage and a readable path through fog. “A face that can carry a silent reaction” needs the head at the correct size, credible gaze, light transport in skin and stable fine detail. “Millions of objects” may actually mean a few distinct silhouettes and a convincing horizon. Write down what will still be visible while the player turns.

1. **Recover constraints.** Inspect the existing project, selected renderer and packages, build platform, graphics API, content and measurement tools. Preserve the current engine and workflow unless a change is requested or shown necessary. If no project exists, state an example configuration as a hypothesis. Do not silently create a new engine project for a consultation.
2. **Specify the output.** Distinguish a visual brief, original still, offline sequence, interactive character viewer, playable route and production pipeline. For a still record output size, lens, view transform and comparison reference. For a sequence add motion, temporal continuity, render hours and compositing. For interaction add camera freedom, input and animation latency, target class, quality tiers, worst case, memory, streaming and fallback.
3. **Name an inspection route.** On the rainy platform, begin under dry roof panels, walk past a lamp reflected in wet tiles, turn toward the crowd, talk to the worker, see the hand on the brake and sprint back into daylight. Use a cut, a slow pan, a rapid turn and a new view after occlusion. A distant silhouette that reads at 80 pixels and a 900-pixel face solve different problems.
4. **State what would reject the result.** The brake signal may never be lost in bloom. A conversation cannot show doubled teeth on head turns. A wet floor may blur an overhead light but should not suddenly lose the light just because its source moved outside the screen, unless an accepted approximation is documented. Assign the visible defect, budget or gameplay failure to its first cause.
5. **Pick a minimum proof.** Use one matte reference, one glossy reference, a representative skin or wall patch and the actual motion. A broad materials library has low diagnostic value until scale, exposure and normals agree. A route is adequate for production approval only when another artist can repeat it for a second asset.

When a user asks to implement a scene, inspect the executable environment. Use the available editor, content tools, assets and capture interfaces. Return actual changes and evidence. If a required capability is absent, produce the independent assets, settings plan, scripts or handoff that remain feasible. Name the exact unperformed operation. Never imply that a written skill ships an engine, a renderer, a capture stage, models, licensed scan data or a GPU.

## Make a renderer decision

Several different choices are often conflated. Select the engine's pipeline, then a compatible lighting and geometry path, then individual effects and reconstruction. A single product label does not determine the whole frame.

| Choice | Candidate and reason | Cost or failure to check | Alternative to keep |
|---|---|---|---|
| Opaque shading | Deferred when many overlapping dynamic lights dominate opaque surfaces | G-buffer bandwidth, storage, available material models, anti-aliasing and mixed forward passes | Forward or clustered lighting on a comparable camera |
| Forward lighting | Forward for a lean opaque path, some multisampling needs and material diversity. Tiled or clustered forward can reduce light work per pixel | Per-object or per-cluster limits, overlap, tile pressure, special features and transparent sorting | Lower light overlap, baked contributions or another supported path |
| Global illumination | Baked light transport in stable spaces, probe lighting for movable objects, dynamic GI for large lighting changes | Bake iteration, light leaks, update lag, disocclusion, dynamic character integration | Baked room plus probes and a changing direct light, where compatible |
| Reflections | Local captures for broad response, screen-space hits for visible detail, planar rendering for selected planes, traced rays for important off-screen paths | Missing off-screen objects, leakage across walls, doubled render work, acceleration updates and noise | Stable approximate reflection that preserves orientation and actionable cues |
| Shadows | Static, cascades, atlas or virtual pages, contact approximation, traced shadows | Cache invalidation, bias, swimming, contact loss, alpha coverage, animated casters | Reserve quality near contacts. Reduce secondary caster distance or light count |
| Geometry | Conventional detail levels and instances, clustered or virtualized visibility for supported dense objects | Hidden surfaces, overdraw, deformation support, page residency, repeated material work | Author simple fallback meshes, collision and stable silhouette separately |
| Sampling and reconstruction | Native spatial AA, temporal accumulation, temporal upscaling or a tested vendor implementation | Vectors, thin features, latency, translucent history, stability after cuts | Lower-cost spatial option or a higher internal sampling rate in a smaller scene |
| Final frames | Offline path tracing or a carefully sampled reference for a fixed camera | Noise in low probability paths, missing material support, denoising, memory and schedule | High quality real-time render with selected passes or a constrained shot |

A deferred base pass often writes material parameters before direct lighting. A forward pass often shades as geometry is rasterized. These are descriptions of data flow. Both can use clustered lights, use baked probes or issue rays. A shadow technique does not select a GI method. Hardware ray tracing accelerates certain visibility queries. It does not guarantee physically calibrated materials, enough samples, motion vectors or good performance.

### Pick a branch by the project

- **Unreal Engine.** In an existing high-end desktop or console project, start by checking the active rendering path. An example test branch uses deferred shading, [Nanite](https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine) on compatible environment assets, [Lumen](https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine) for dynamic indirect light and reflections, [Virtual Shadow Maps](https://dev.epicgames.com/documentation/en-us/unreal-engine/virtual-shadow-maps-in-unreal-engine) and a supported [temporal reconstruction option](https://dev.epicgames.com/documentation/unreal-engine/anti-aliasing-and-upscaling-in-unreal-engine). Verify each combination on the requested renderer, hardware, geometry and material classes. Inspect reflection representation, animation, foliage, deforming geometry, masked materials and shadow updates independently. Compare software and hardware paths only where both are available. A baked lighting variant needs its own compatibility check. Do not assume a dynamic GI switch preserves baked indirect lighting.
- **Unity.** Read the project and package versions, assets assigned in graphics and quality settings, render features, camera overrides and target. For a new supported high-end project, evaluate the High Definition Render Pipeline (HDRP) against [Unity's pipeline comparison](https://docs.unity3d.com/6000.0/Documentation/Manual/choose-a-render-pipeline.html). For an existing Universal Render Pipeline (URP) project, first profile its available renderer paths, light limits, probes, shadows, decals and post-processing. A move to HDRP can require new shaders, material conversion, renderer features, lighting and device coverage. Demonstrate the unachievable requirement with a matched shot before proposing migration. Check [the active asset](https://docs.unity3d.com/6000.1/Documentation/Manual/srp-setting-render-pipeline-asset.html) per quality tier and in the build.
- **Godot.** Check the actual rendering method and rendering driver at startup. Consider [Forward+, Mobile and Compatibility](https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html) against device support. For a supported desktop target evaluate Forward+ with the relevant GI, reflection, volumetric and shadow options. Compare lightmaps or simpler probes and a constrained number of dynamic lights for cheaper targets. If the renderer changes on device, verify shader features, environment and materials again. Do not transplant names or quality expectations from another engine.
- **Browser or custom renderer.** Respect the existing API, asset loader and actual hardware limits. Start from a color-managed physically based shader, environment light, tested shadows, selective reflections and optimized scene submission. Check texture format support, upload stalls, pipeline compilation, recovery from a lost graphics context, internal render size and memory. A few convincing interactions under stable light can be a better proof for this target than an unsupported desktop effect list.
- **Offline composition.** For a still or pre-rendered shot, a path tracer such as [Cycles](https://docs.blender.org/manual/en/5.1/render/cycles/introduction.html) can be appropriate. Define denoising, motion blur, depth of field, transparent edges, sample schedule, output color transform and compositing passes. Inspect noisy and denoised versions at motion boundaries. For 240 frames measured at 3 minutes each, one worker needs 720 minutes before setup, retries, storage or compositing. Test a difficult frame before estimating the rest.

Use the [engine evidence procedure](../../game-director/engine/engine-protocol.md) at the time of implementation. The links illustrate decisions. Check current official pages and the project's installed versions, including platform restrictions, experimental status, render path and package support. Cite the applicable pages and date. If online access is missing, provide an engine-neutral recommendation and label unverified feature combinations.

## Follow one frame

This is a debugging map. Inspect the actual render graph and capture where available. Engines can reorder, fuse, compute asynchronously or skip individual steps.

| Stage | What to inspect | Example of a first visible error |
|---|---|---|
| Game and animation update | Final transform owner, camera jitter, previous matrices and previous deformed pose | The brake grip detaches before rendering begins |
| Visibility and streaming | Bounds, frustum, occlusion, instance and page selection, mip residency | A worker vanishes when a loose coat moves outside the original bounds |
| Depth and shadow preparation | Alpha masks, caster detail, bias, slope and receiver | A boot floats only in direct light |
| Surface input | Linearized colors, roughness, normals, tangents, material identifiers, decals | Wet regions are inverted before any lighting calculation |
| Light evaluation | Direct intensity, falloff, sky, shadowing and indirect transport | Sunlight enters an enclosed signal room through a thin wall |
| Special materials | Skin scattering, eyes, hair, particles, rain, transmission and fog | A duplicated catchlight follows the camera instead of the lamp |
| Motion and reconstruction | Velocity, depth rejection, disocclusion, history, jitter, alpha and exposure | Eyelashes leave a patterned trail after the head turns |
| Lens and display | Exposure, depth of field, color transform, bloom, display range and UI placement | A red stop lamp goes white or captions blur with the scene |
| Presentation | Frame interval, queue depth, synchronization, latency, pacing and capture clock | A smooth GPU profile accompanies irregular displayed intervals |

Start with a repeatable frame and an adjacent moving sequence. Preserve the original. Compare unlit material input, normals, depth, motion, lighting-only, reflections, shadow contribution, pre-grade result and final output. Use supported debug views, not assumed ones. Determine where the defect first appears. Disabling one effect can change exposure, noise or another pass. Lock or log those changes before assigning causality.

### A reflection failure at the ticket booth

The player can see an overhead board reflected on the floor. When they look down the board leaves the view and the reflection disappears. Keep camera height, exposure and weather fixed. Capture the moment before and after the board exits. Check whether the board is still present in the scene and in the reflection representation. Look at the floor's normal, roughness and reflection mask. If the material remains consistent and only off-screen content is lost, the visibility method is the likely cause. Increasing the floor's specular level cannot restore missing geometry.

A local probe can continue the broad color. A constrained planar view can retain geometric accuracy on a chosen plane at an extra rendering cost. A trace can pick up off-screen detail when the scene representation includes the board. Compare movement of the board, a second viewpoint and a second reflective object. If the board conveys vital information, preserve a direct readable cue as well.

## Calibrate radiance and materials

### One light, one scale, two outputs

1. Place a neutral diffuse material, a matte dielectric, a clean metal, a rough metal, a translucent thin sample and a human head at known scale. Use the actual scene units. Set a recorded, fixed exposure and one reference light. Disable diagnostic confounders such as auto exposure and an intense look transform for the comparison. Keep a normal display transform that lets the image be interpreted correctly.
2. Rotate the light and object separately. Distinguish a light direction baked into color from a moving specular lobe. Check the same object facing a bright sky and a dim room. A metal in an empty environment can look black for a valid reason. Identify what it should reflect.
3. Audit texture semantics at the material input. Color images may need decoding from an encoded color space. Masks, normals, thickness, roughness, heights and packed data use their declared data convention. Do not apply a display transform to those values. Verify channel assignments and normal map orientation on the importer's actual tangent basis.
4. Split material identity and surface condition. In the station, chipped paint exposes a metal substrate. A layer of rain creates a dielectric interface over both. Rubbing the rail changes roughness and microgeometry. A single slider that makes every material uniformly metallic removes the evidence of construction. Compare a sheltered underside and a puddle at their actual grazing angles.
5. Check units on area lights, emission and falloff. For an ideal unobstructed point source at normal incidence, doubling the distance divides illuminance by four. A broad panel at close range, indirect light or auto exposure changes the observed relationship. In a debug view, measure a linear value before tone mapping. A screenshot code value is not the incoming light.
6. Compare diffuse detail and highlight behavior in neutral, warm and mixed light. For scattering skin, compare ear rim, cheek and neck. Preserve the angular highlight, dark edge and contact structure as the profile changes. Use [the surface guide](12-materials-pbr-and-tech-art.md) when building the shader or diagnosing packed textures.
7. Return the scene to the intended exposure behavior. Walk from the roof to daylight, rotate to the nearest dark subject, pause, then come back. Determine whether adaptation clips a necessary highlight or renders the face unreadable during the actual decision. A still at equilibrium cannot answer this.

A linear light value and its appearance on a display serve different purposes. Identify the input color space, working space, display transform, grading domain, output transfer and target display. Track the transformation of a neutral patch and a saturated signal. Avoid applying the same output transform in both the renderer and compositor. A scene-linear file sent directly to an unmanaged viewer is a poor sign-off artifact. ACES is one possible managed workflow. See the [ACES overview](https://docs.acescentral.com/background/overview/) and the [output transforms](https://docs.acescentral.com/system-components/output-transforms/). Follow the project's actual configuration.

For an HDR target, define which UI is scene-referred, which is display-referred and which controls brightness independently. Review highlight roll-off, paper-white assumptions, black levels and transitions on a suitable display. Deliver a separately checked SDR path. An SDR preview of the HDR source is useful for communication only when the conversion is identified. It cannot show the original panel response.

### Resource accounting

Frame cost is a collection of resource constraints. Estimate the terms that change with the proposed decision.

- A 2560 × 1440 target has 3,686,400 pixels. A tightly packed 8-byte color surface needs 29,491,200 bytes, about 28.13 MiB. Two full-resolution history buffers alone would need about 56.25 MiB. This excludes depth, velocity, mip levels, alignment, multisampling, resolves and additional views. Aliasing non-overlapping transient resources can reduce peak residency. Count actual simultaneous allocations.
- At 75% linear render size the internal target is 1920 × 1080, or 56.25% of the original pixel count. The output, UI, some histories and some post passes may remain full resolution. If 6 ms of a 19 ms GPU frame scaled perfectly with internal pixels and everything else stayed fixed, the projection would be 13 + 6 × 0.5625 = 16.375 ms. A 60 Hz frame has about 16.67 ms. The optimistic estimate leaves little slack. Measure the reconstruction overhead, transient cost and motion clarity.
- A long transparent coat, overlapping hair cards and fog can fill the screen while using few triangles. Measure affected screen area and pass cost with identical motion. A highly subdivided wall can be cheap if hidden effectively. Compare real material sections, depth rejection, shadow work and streaming independently of the triangle count.
- Check residency through a fast turn toward the crowd, then the same route after warming. Mark the first use of a new material variant, animation state and shadow caster. A hitch that persists after reducing render size calls for a different hypothesis. Examine compilation, uploads, CPU waits and synchronization.

## Make motion part of approval

For a temporal path, inspect adjacent frames at native display size, in a slowed comparison and at normal speed. Select the visually decisive contact and a newly revealed background patch. Where possible compare before and after reconstruction. A higher resolution screenshot cannot expose history instability.

| Symptom | First comparison | What to do if confirmed |
|---|---|---|
| Hair trails behind head | Velocity of the deformed root, tip and background, with and without history | Supply compatible previous positions or simplify unsupported movement, test coverage at transitions |
| Signal flickers in the distance | Fixed camera with jitter, then slow pan and lower resolution | Reserve a stable apparent size, filter the emissive footprint or give a larger shape cue |
| Skin crawls during dialogue | Remove micro normal only, then compression, then temporal sharpening | Correct filtering and frequencies at projected scale before changing skin color |
| Ghost of a previous camera appears | Cut with history preserved versus invalidated | Mark discontinuities and verify history warm-up and exposure separately |
| Shading changes when a hand enters view | Fixed exposure, screen-space passes isolated, reference trace | Determine whether the missing off-screen source or adaptation is responsible |
| Hair vanishes in the cheapest tier | Groom, card and mesh transitions on head turns | Match mass, root placement, anisotropy and cast shadow across the transition |

For frame generation, measure base simulation and rendered input response independently from displayed interpolated cadence. Interpolated frames may have no fresh game state. Test rapidly changing overlays, thin blades and cuts. Keep both generated and ungenerated results identifiable. Do not use a presentation counter alone to approve a precise parry.

## Measure the event that breaks the shot

Use a capture protocol with the same build, device, power state, route, camera and event markers. Preserve run identity, cold or warm status, quality settings, CPU and GPU samples and timestamps. Report exact intervals when clocks differ. A GPU timestamp measures a duration on a GPU queue. It is inappropriate to combine it with a whole CPU-frame duration as if the jobs always ran serially.

1. Record first entry, repeated traversal and a stress pass separately. Check frame intervals, animation and game thread, render submission, GPU passes and waits, resident resources and outliers. Choose an accepted budget and define the pass rule before comparing. A threshold for 60 Hz says little about latency, queue depth or how a long frame feels.
2. Use [the frame and performance worksheet](../templates/shot-and-performance.md) to compare exported durations. Report sample count, percentile convention, worst interval, first violating event, longest run over budget and total time over the nominal allowance. A sequence of many small overruns can cost more than an isolated large one.
3. Locate the first visible hitch. In the station it might be the first wet-coat material under a point light. Reproduce with that material preloaded, keeping animation identical. Then repeat without the crowd. Avoid changing resolution, lighting and actor count together. If only the first pass improves, preserve a reproducible cold-start procedure.
4. Remove or simplify one contribution at a time and compare the change in both cost and image. Record which defect returns as a result. A faster, nearly invisible brake signal is a rejected optimization. A cheaper distant hair representation with stable eyes and identical hand timing is a viable candidate.
5. Repeat on the lowest supported hardware, in the second room and after a quality change while the worker turns. Confirm persistent correctness and repeatable savings. If missed, revise cast, view distance, available route or cadence with an explicit product trade-off.

### A short counterexample

In a synthetic 60 Hz test there are 20 displayed intervals. Nineteen are 16 ms, one is 45 ms. Nearest-rank p95 is the 19th sorted sample, 16 ms. The mean is 17.45 ms. Total observed time is 349 ms, so delivered throughput over these intervals is about 57.31 frames per second. One 45 ms interval at lever engagement may be unacceptable despite the good p95. With 20 samples this is a debugging example, not a stable tail estimate. Identify the event and repeat it.

When the user asks “which renderer should we choose,” return one recommended configuration, a fallback with explicit quality loss, the hardest shot, what would reverse the choice and how to test that condition. For a missing project use the same structure with named assumptions. For a real build include actual configuration and captures, unresolved licensing or device constraints and the changed files. Keep measured values separate from proposals.

## Decide what to keep from matched measurements

Use the [rendering comparison](../templates/render-choice.md) to connect reviewer observations to repeated frame evidence. Mark each required cue before reading timings. A feature may help a panorama while hiding an actor at the first control transfer. Retain separate cold and warm runs. Fail an option when a critical cue fails, even if it is fast. Keep unreviewed cues visible and compare the remaining alternatives on observed GPU headroom, presentation spikes and memory. Confirm with another camera and the actual production tier.

## Sources and scope

Akenine-Möller and colleagues, *Real-Time Rendering*, on visibility, lighting, sampling, textures and performance. McDermott, *The PBR Guide*, on material behavior. The linked engine and color documentation establish distinct example technologies. See [the source map](../SOURCES.md). The station, path decisions, budget arithmetic, diagrams and acceptance examples are original practice. No product manual or third-party asset is bundled.

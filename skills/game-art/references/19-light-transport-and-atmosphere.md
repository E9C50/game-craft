# Which lighting techniques earn their cost?

Use this when someone asks whether a realistic image needs PBR, diffuse reflection, ambient light, global illumination, ray tracing, environment reflections, volumetric fog, atmospheric scattering or all of them together. Start with **what the camera has to see**. Explain the light path in ordinary words, choose its cheapest convincing representation and define a test that could justify a more expensive one.

Go to [the decision table](#choose-the-visible-contribution), [diffuse and specular](#separate-the-material-from-the-light), [indirect light](#light-a-room-and-a-moving-person), [reflections](#reflect-the-right-world), [atmosphere and fog](#put-air-between-the-camera-and-the-subject), or [approval](#keep-a-feature-only-when-it-earns-its-place). For authoring see [materials](12-materials-pbr-and-tech-art.md). For platform and renderer choice see [the pipeline](17-rendering-pipeline-and-performance.md).

## Choose the visible contribution

Three decisions often get collapsed into a list of effects. **Appearance** describes what a material does with incoming light. **Transport** describes where that light came from and what it passed through. **Implementation** decides which paths to compute, store, reuse, approximate or omit. An ordinary direct-lit matte surface already reflects light diffusely. There is no second compulsory diffuse post-process. A baked room can show convincing bounced light with no dynamic global illumination pass.

Ask for one sentence of evidence per technique. “The glass wall must reflect the departing train while the camera looks down” is specific enough to design a comparison. “The graphics need every modern feature” supplies no such evidence. If the user leaves the choice to the team, propose a starting stack and a lower tier without making them pick technical acronyms.

| Visible need | Begin with | Escalate when | Remove or reduce first |
|---|---|---|---|
| Believable matte, painted and metallic surfaces under relighting | Correct scale, matched exposure, linear-light shading, physically based material inputs, direct lighting, contact and a plausible sky or room | Highlights swim, shading loses volume or reference materials fail under a second light | Subpixel detail and redundant layers that do not survive the shot |
| Fixed interior with a mobile actor | Baked static surfaces plus compatible irradiance samples for the actor, local reflection environment and selected moving shadows | Doors, time of day or destructible surfaces change the light paths visibly | Dynamic updates for geometry and lights that never change |
| Outdoor passage into a dark room | Coherent sun, sky, occlusion, interior lighting, indirect transition and deliberate exposure response | Light leaks around an entrance or large-scale weather affects play | Distant shadow updates and low-impact local lights |
| Wet pavement, polished panels or steel | Surface coverage and roughness, sky and local captures, moving highlights | Reflected motion or off-screen structure carries the story | Secondary reflections, distant detail and update frequency |
| Visible mirror used for play | Test a bounded planar view or another method that can actually see the required object | The object is dynamic, close, partly occluded or outside the primary view | Restrict field, distance, resolution or count while preserving the information |
| Deep mountain range, changing sky or aerial view | Sky and distance-dependent aerial perspective in a coherent color pipeline | Sun angle, view height or flight changes the horizon enough to reveal the approximation | Detailed clouds and distant secondary layers |
| Shafts of light in a dusty station | Localized participating medium with a light and blocker, or a restrained authored cue for a fixed view | Light, camera or occluder moves enough to break the illusion | Volume depth range, shadowed light count and update complexity |
| Lifelike speaking face | Key and environment contribution, plausible skin transport, stable cornea and lid response, convincing facial motion | Thin backlighting, extreme close-ups or moving detail expose flat skin and eyes | Background mist, distant reflections and invisible secondary motion |
| Sprite game or low-cost mobile puzzle | Legible value design, authored separation, simple shadow or lighting cues | A specific interaction actually depends on a changing surface or light | Full-screen effects that obscure the board |

A fixed-angle game can paint a contribution directly into the image. A moving camera or relightable asset may need independent inputs. Do not infer the user's quality target solely from a budget label. Identify which cues players can detect in the delivered format, with motion, compression and interface present.

## Separate the material from the light

### Establish a minimal reference rig

Use a neutral diffuse card, a smooth neutral dielectric, a rough painted surface, clean exposed metal and a representative object. Add one directional source, known sky or room illumination and an occluder. Lock exposure, white balance, lens, time, view transform and any auto-adjusting image controls for the diagnostic capture. Record where the output is measured. A tone-mapped screenshot value is not a scene-linear reflectance.

1. Inspect geometry and units. Confirm actual orientation, shading normals, tangent frame, UV scale, surface thickness where needed and the roughness convention. Turn the light with the camera fixed, then turn the camera with the light fixed. A baked highlight in a base-color texture cannot pass both tests.
2. Check direct diffuse behavior in a lighting-only view, then specular. Compare the matte card facing the source and turned away. Verify the caster, contact and occlusion on the receiver. Excessive shadow bias can detach feet. Excessive contact darkening can grow a black outline around every prop.
3. Turn on sky or room illumination and check the shadow-facing side. Change a wall from saturated to neutral while keeping exposure fixed. Does its bounced hue change? If the solution is baked, rebuild or compare the relevant cached variants. A stale bake cannot respond to a changed wall.
4. Inspect a gloss sweep against an environment containing a bright window and a dark wall. Hold metalness fixed and vary roughness alone. Then compare exposed metal, paint over metal, rust, dust and standing water. Each boundary can have a different surface layer, scale and normal response.
5. Restore the intended grade and adaptation. Check the second lighting condition, a distant mip level and camera motion. Record any deliberate departures from the reference rig for style.

### Two small calculations with different meanings

A Lambertian reference spreads outgoing light evenly in direction when expressed as radiance. For a directional beam that would deliver 1,000 lux on a facing plane, an inclination of 60° gives 500 lux on the receiving card. An ideal neutral matte card of diffuse reflectance 0.18 would then have luminance `0.18 × 500 / pi`, about 28.65 cd/m² before display mapping. This assumes no other source, no occlusion and a photometric neutral approximation. If a meter already reports illuminance **on the tilted surface**, do not multiply by the cosine a second time.

Specular reflection depends on the viewer. For an ideal smooth air-to-dielectric interface of relative index 1.5, normal-incidence reflectance is `((1.5 - 1) / (1.5 + 1))² = 0.04`. The Schlick approximation `F0 + (1 - F0) × (1 - cos(view angle))^5` gives about 0.255 at 75° from the normal. This is an illustrative single-interface calculation. A microfacet model usually evaluates Fresnel with a facet half-vector. A conductor, layered coating or rough transmission needs a different treatment. The two reference calculations describe different specimens. Adding the two numbers would mix units and double count energy.

From the `game-art` directory run the independent references with [art_budget.py](../scripts/art_budget.py).

```sh
python scripts/art_budget.py light 1000 0.18 --incidence 60 --view 75
```

For a typical metal/roughness workflow, the diffuse color of an opaque dielectric and the specular tint of an exposed metal use the base color in different ways. Check the shader before adjusting textures. A metal with no environment to reflect can go almost black. Painting a white diffuse patch onto it bakes the current lighting problem into every future shot. Test it under a known environment first. When normal detail gets smaller than a pixel, filter it or incorporate the lost variance into roughness according to the renderer. Check highlights in motion as carefully as texture sharpness.

### Choose what needs a special model

A cotton coat may need a directional sheen along grazing folds. A rain film over it changes the top boundary and darkens some underlying fibers. Clear polymer over painted metal adds a second reflecting interface. Glass needs a choice among reflection, transmission, refraction, absorption, thickness, sorting and the available background. A transparent blend by itself cannot bend a background image or recover hidden geometry. A glow around a bright panel does not establish that the panel illuminates the floor.

For [a speaking human](18-digital-human-performance.md) prioritize moving skin response, subtle changes around the eyes and mouth, proper lip contact and plausible wet surfaces. Compare a face in neutral light, against a bright window and under a moving key. Subsurface scattering can soften the terminator. Too much destroys the skull planes. An environment reflection can carry the eye catchlight. A second painted catchlight may slide in a contradictory direction. A convincing face in a booth may need no volumetric atmosphere at all.

## Light a room and a moving person

In broad physical usage global illumination encompasses transport through the scene. A game engine's “GI” control often targets some subset of indirect light, especially diffuse bounces. Check whether sky, emissive surfaces, reflections, transparent receivers and moving objects participate in the chosen solution. Trace three separate paths at the station.

| Path from source to viewer | Minimum proof | Frequent false fix |
|---|---|---|
| Sun → floor → viewer | Correct incidence, exposure, shadow edge and material | Raise ambient intensity until all shadows disappear |
| Sun → yellow wall → worker's sleeve → viewer | Warm spill near the wall, less spill after crossing the room | Tint the sleeve texture so it stays yellow outdoors |
| Bright sign → wet floor → viewer | Correct directional pattern as the camera rotates | Add bloom to the dry floor or brighten the entire base color |

- **Static architecture.** Check lightmap charts, padding, scale, seams, overlapping UVs, shadow resolution, material changes, bake time, texel density and streamed memory. Rotate a seam-bearing kit piece into a corner. Repair the mesh or chart before increasing the global bake size. Keep a small re-bake case for iteration.
- **Moving people and props.** Probe-based irradiance approximates incoming diffuse light in space. Place enough samples on both sides of a doorway and across the heights occupied by the actor. Inspect head, hips and ground contact through a stairwell. A volume spanning a thin partition can interpolate light from outside. Add spatial separation, visibility-aware placement or a supported correction. A reflection cubemap addresses a different path.
- **Changing spaces.** Compare an authored lighting state change, compatible probe or lightmap variants, a dynamic method and a hybrid accepted by the active engine. Change a door, switch a broad light and turn back quickly. Measure time until indirect shading settles. Capture a camera cut, an object hidden from the main view and a low-spec run. Identify which history, scene representation or update limit caused a mismatch.
- **Fine contact.** Ambient occlusion approximates the effect of reduced environmental visibility, especially in creases. It cannot bring colored wall light onto a sleeve, calculate direct cast shadows or reproduce a reflected sign. Check for cavity maps, baked occlusion, screen-space occlusion and indirect shadowing applied together. Each should have a distinct justification.
- **Artificial fill.** A controlled area light or low-cost room tint may preserve readability on a lower tier. Document the supported directions, transitions and consequences. Recheck that a hidden enemy remains hidden and the player's silhouette survives when the tint changes.

A small static booth with one animated switch rarely needs fully dynamic indirect lighting. A destructible roof above a white room might. In the second case record the closed-room baseline, the first frame outdoors becomes visible, the peak of the change and the settled state. Compare both the reference camera and the player's reverse view before approving a solution.

## Reflect the right world

The phrase “environment reflection” can mean the broad light that gives a material its surroundings, a readable image of a specific object, or a mirror used for play. Write down the required object, parallax, roughness, viewing cone, distance, motion, occlusion and refresh time. Broad image-based light may be convincing on a rough handle. A security mirror that must reveal an approaching fictional patrol needs correct position and timing. A high-resolution cubemap from the wrong center cannot fix that problem.

| Representation | Best first use | Failure to provoke |
|---|---|---|
| Distant sky or panoramic environment | Broad environment light, outdoor material reference, static distant subject | Walk indoors. Does the roof fail to block a bright sky? |
| Local cubemap with roughness filtering | Glints in a room, polished trims, broad color changes | Move between rooms and past a nearby wall. Watch interpolation, orientation and parallax |
| Screen-space reflection | Local visible detail, contact with moving objects already in view | Pan past the edge, reveal an object behind another and look down. Check fallback holes |
| Selected planar reflection | Flat water or mirror planes with a constrained view | Look along a grazing edge or through intersecting geometry. Measure extra visibility work |
| Ray queries against a scene representation | Important off-screen content, curved surfaces, many view directions | Compare skinned geometry, fine hair, transparency, moving lights, simplified geometry, history and noise |
| Offline path tracing as a diagnostic | Small reference crop with matched geometry, material and lighting | Increase samples and inspect variance. Check implementation differences before treating it as a reference |

### Fix the station floor in an order that preserves evidence

First replace the floor with a uniform rough tile. Confirm the world scale, normal direction, light position and ungraded shadow. Restore separate patches of dry tile, damp tile, thin film and pooled water. The same rainfall should leave different states under a canopy, in a depression and on frequently crossed paving. Use drainage, foot traffic and surface breakup to motivate the masks. Compare the floor while standing, crouching and walking toward the signal.

Next check which light path is actually absent. If dry and wet states look identical under a known environment, inspect mask import, roughness inversion, normal filtering and layering. If a reflected signal vanishes exactly at the border, inspect screen-space availability. If every pillar glides around the same center, inspect capture position and projection. If the image contains a stationary duplicate of a moving train, inspect stored versus live contributions. If a thin streak follows the train after it leaves, inspect velocity, denoising and temporal reuse. Retest one variable at a time.

When different methods cover the same direction, use a supported confidence or visibility blend. Adding multiple estimates of the same light can brighten a glossy patch unnaturally. Distinguish a radiance fallback from an additional emitter. For a cheap tier, a blurred local capture can preserve a wet impression and orient the viewer. It cannot certify a reflected train is approaching. Keep a primary signal in view or provide another reliable cue.

## Put air between the camera and the subject

Clarify “atmospheric reflection” through the desired image. A lake showing the sky involves reflection at the **water surface**. A far mountain losing contrast and taking on the sky hue involves extinction and light scattered **along the view path**. A halo near the sun may involve atmospheric scattering, cloud or lens response. A bright strip around a cropped window can simply be bloom. They respond differently when the camera moves or a blocker passes through.

### Large-scale atmosphere

For an outdoor world, establish a consistent sun direction, sky gradient, horizon, direct light color and ambient contribution. Air molecules preferentially scatter shorter visible wavelengths in a familiar Earth-like atmosphere. Aerosol scattering can add forward haze around the sun. Artist controls for density, altitude, absorption, scattering phase and planet radius need a common length scale. Verify the project's implementation. A time-of-day sky texture and carefully painted depth layers can suffice for a short side view. Long flights, high terrain and continuous sunsets expose discontinuities.

Inspect near, middle and distant silhouettes against the same slope. Turn toward and away from the sun, then rise above the haze. If the sky changes but a glossy roof retains its morning reflection, check captured environment updates. If the sky and sun disagree on the horizon, align the coordinate conventions and time driver. If fog doubles at distance, isolate each medium, sky contribution and post effect. Check that transparencies, reflections and background layers receive the intended portion of the path exactly once.

### Local air, fog and shafts

A distance or height fog model is often adequate for separation. A localized light shaft with moving blockers needs information about the light reaching the participating medium and the medium reaching the viewer. Control optical thickness, scattering versus absorption, directional phase, lights that affect the volume, their shadows and the sampling region. The density setting alone cannot make a light illuminate a volume it never enters. A narrow beam through a solid wall points first to shadowing or coverage.

Use an analytic estimate to reason about distance. For homogeneous extinction coefficient `sigma_t` per meter and path length `d` in meters, the unscattered fraction is `T = exp(-sigma_t × d)`. For a **constant effective source function** S along the ray, a simplified linear result is `L = T × L_surface + (1 - T) × S`. This is an educational one-dimensional model with constant conditions. It does not resolve anisotropic transport, changing lights, multiple scattering, moving shadows or the renderer's density-slider convention.

Consider two adjacent equally distant patches with original linear values of 10 and 2, and a common source function of 3. At 30 m with extinction 0.04 per meter, optical depth is 1.2. About 30.12% of the original path survives. The observed values become approximately 5.108 and 2.699. Their absolute difference falls from 8 to 2.410. The distance that halves the original difference is about 17.33 m. This is a linear difference at equal depth, not a display contrast ratio or a player test.

```sh
python scripts/art_budget.py air 30 0.04 --signal 10 --background 2 --veiling 3
```

If that gameplay cue needs at least half of its original linear difference at 30 m in this simplified experiment, solve `sigma_t <= ln(2)/30`, about 0.0231 per meter. Try a shorter path, a local gap in the haze, a different staging angle or a nearer redundant signal. Do not transplant the coefficient into a differently defined engine unit. Confirm presentation with the actual camera, tone mapping, display, visual accessibility options and people. A bright symbol over dense fog can retain a numerical difference yet lose its shape after glare.

### Debug motion and distribution

1. Place one light behind a slatted roof. With the medium off, check direct illumination and shadows. With uniform density, verify shaft angle, near and far clipping and occlusion. Add local variation afterward. Check the origin of shadow rays near the blocker.
2. Hold a shot, then rotate rapidly and switch off the light. Trails suggest history reuse, low update rate or a post effect. Reduce or disable history in a diagnostic view and compare noise and trails. Flashing local lights may need a different treatment from a slowly moving sun.
3. Move a translucent pane, hair and rain particles through the beam. Compare opacity, depth, fog integration and sorting against an opaque reference. A billboard drawn after fog can appear pasted on top of the room. A double-attenuated particle may disappear.
4. Compare volume range, sample or grid resolution, number of shadowed lights, transparency overlap and temporal filtering separately. Compress the sampled region to the view that needs it. Measure on the lowest device as well as the hero capture. Check whether an authored beam breaks at the edge of the permitted camera. Document any accepted limitation.

## Keep a feature only when it earns its place

Run a baseline with a deliberate minimum stack. Freeze the camera path, resolution, exposure and build. Repeat after one change. If the renderer makes two features inseparable, log the actual bundle and do not assign the entire cost to one label. Compare a still crop, a pan, an interruption and a reset. Keep frame times, GPU pass cost, memory, authoring cost and the visible result in separate columns. Use the [shot worksheet](../templates/shot-and-performance.md).

**Illustrative decision, no device measurement.** A candidate 60 Hz build starts at a representative 13.2 ms GPU time. A better reflected sign brings that matched capture to 14.4 ms. A shadowed volume on top reaches 17.1 ms. The first change costs 1.2 ms in that comparison, the second 2.7 ms under the new conditions. The last total exceeds 16.67 ms before a reserve. Remove the volume and try a local authored shaft if that direction is still valuable. Measure a separate volume-only case to detect interactions. Check the CPU and displayed cadence too. Those three GPU numbers cannot establish sustained frame rate or input latency.

Return a short recommendation. For the station, preserve the brake sign and its reflection through the turn, stable actor lighting through the doorway and readable eyes. Use baked architecture and local captures if the environment stays fixed, test one dynamic method if the roof changes, and keep expensive shafts only where a moving shadow helps players understand the space. For a face-only viewer, spend first on the gaze target, skin under a second light and the shape of a spoken syllable. For a distant daytime valley, reserve effort for atmospheric depth and cloud-shadow continuity. A useful quality tier names the cue it protects and the evidence that would justify restoring a cut.

The [four-way station comparison](../templates/render-choice.md#make-a-four-way-comparison) supplies the missing fog-only case as a separate synthetic fixture. Its warm mean is 15.1 ms. The apparent fog cost rises from 1.9 ms alone to 2.7 ms after adding reflection. Use this to test whether the combination changes the workload, then verify the visual contribution and timing in a repeated capture.

## Sources and scope

- [Filament shading documentation](https://google.github.io/filament/main/filament.html) for one physically based implementation. [Physically Based Rendering, 4th edition, on diffuse reflection](https://www.pbr-book.org/4ed/Reflection_Models/Diffuse_Reflection), [beam transmittance](https://www.pbr-book.org/4ed/Volume_Scattering/Transmittance) and [phase functions](https://www.pbr-book.org/4ed/Volume_Scattering/Phase_Functions) for the underlying models.
- [Unity reflection probes](https://docs.unity3d.com/6000.0/Documentation/Manual/ReflectionProbes.html), [Godot global illumination](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html), [Epic sky atmosphere](https://dev.epicgames.com/documentation/en-us/unreal-engine/sky-atmosphere-component-in-unreal-engine) and [volumetric fog](https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine) illustrate implementation choices. Check [active versions](../../game-director/engine/engine-protocol.md) before recommending settings.
- *Real-Time Rendering*, *The PBR Guide* and *Color and Light* inform the surface and light vocabulary. See [the source map](../SOURCES.md). The worked values and comparisons are original educational examples.

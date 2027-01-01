# Lighting and mood through changes of state

Give the viewer a reason for the light, the player a readable place to act and the renderer a bounded amount of work. Deliver a lighting plan, a short color script and a repeatable comparison across gameplay states. Treat numeric values as starting hypotheses until the camera, exposure and output are known.

## Establish what needs to be visible

Name the mood, the first useful read and the information allowed to remain hidden. In a quiet storm shelter, the door should read before the blankets. After a power failure the emergency handle must take priority. Darkness can conceal narrative detail while preserving the escape route, attack tell and usable control. A visibility mechanic needs a consistent rule the player can understand.

1. **Block in neutral values.** Set camera, output mode, time of day, weather and a repeatable exposure. Start with simple diffuse material and a glossy reference. Disable added haze, bloom and decorative effects while judging light direction and form. Keep a known reference frame.
2. **Motivate the key.** Mark a primary direction and source size on a plan. A small apparent source makes sharper shadows, a broad sky produces softer changes. Separate planes by their orientation to the key. Check the top surfaces and cast directions throughout the scene.
3. **Place fill and bounce.** Decide what the unlit side sees. Sky, nearby ground, a wall and an open door can return different color and intensity. Fill should reveal needed shape without flattening every plane. Contact near a foot or hinge may be darker where fewer light paths reach it.
4. **Separate the focal action.** Change the wall behind a dark hand before adding an unexplained rim to every object. A motivated edge, reflected strip or small, stable accent can pick out an important tool. Materials should share the environment even when they respond differently.
5. **Restore atmosphere progressively.** Add fog, volumetric light, emission and post effects one at a time. Recheck the original goal at each step. A bright source can clip to white while its surrounding material takes on its hue. Bloom alone cannot establish a convincing light source or carry a warning.

## Guide the emotional arc

A color script is a sequence of comparable thumbnails. Mark how much contrast is spent in each beat. Vary direction, temperature, apparent source size, value grouping, saturation and edge contrast with the intended state. A sequence of equally dramatic frames leaves little room for a peak.

| Beat | Large value groups and color | Motivation | What must survive |
|---|---|---|---|
| Foggy dock | Pale sky, middle-distance water, dark posts, small amber rope | Broad overcast sky and one work lamp | Walkable edge and the coil's open silhouette |
| Machinery room | Dark envelope, warm mid-value metal, narrow cool opening | Window plus low reflected fill | Turning crank separates from sleeve |
| Alarm | Keep the previous structure, add a changing chevron near the belt | Local signal housing | Printed arrow and blade silhouette remain in reduced-flash mode |
| Power loss | Remove the local work light. A wider dim exit shape remains | Exterior sky and marked handle | Unlit route and safe floor are still identifiable |
| Dawn exit | Open bright horizon with a quiet landing surface | Low sun and sky bounce | No adaptation interval hides the next jump |

Record whether the lighting state follows a clock, location or narrative flag and what survives a save or rewind. Compare direct travel, skipping a transition and loading into the darkest state. If the player can reverse instantly, inspect both directions and intermediate blends.

## Control depth and materials

- **Outdoor depth.** Farther groups often trend toward the color and value of the intervening air. Reduce local contrast and edge density with distance while protecting a landmark's large silhouette. Dense fog that hides both hazard and floor may require a nearer cue, an adjusted gameplay distance or a local cutout.
- **Interior credibility.** Draw a section showing openings, occluders and reflected paths. A glowing window should relate to a pool of light on plausible receiving planes. A narrow gap may admit a sharp shaft while nearby walls supply broad bounce. Check light leaks at modular corners.
- **Surface response.** Compare a neutral matte object, rough metal, polished metal and glass in the same view. A polished object needs something coherent to reflect. Adjust roughness, source size or reflection coverage before painting a highlight into the base color. Validate with [PBR and technical art](12-materials-pbr-and-tech-art.md).
- **Color relationships.** Warm direct light and cool fill can help separation, but the scene's environment decides the relationship. A red floor can warm the underside of a cool-lit figure. Use a few related hue families, compare simultaneous contrast and leave a protected accent for urgent states.
- **Exposure and display.** Compare fixed and adaptive exposure if used. On a route from daylight into a tunnel measure how long it takes to identify the next interactable. Tune transition speed or provide a visual resting area. Review final output on intended SDR and HDR paths separately, including black crush, highlight clipping, user brightness and UI composition.

### Diagnosing a washed-out attack

Freeze the attack at the first readable pose. Compare full output, grayscale, no bloom, no fog and plain material. If the pose returns only when bloom is off, reduce the spread or move emissive detail away from the contour. If it is lost even with plain material, adjust the value of the receiving surface, staging or key direction. If the still reads but the moving shot fails, check temporal trails, exposure changes, animation holds and simultaneous effects. Rerun the original crowded shot before approving.

## Translate the same intent to four styles

| Style | Where the control lives | Common compromise |
|---|---|---|
| [Pixel 2D](../styles/pixel-2d.md) | Authored ramps, cluster shapes and limited overlays | Preserve contact and palette separation when changing time of day |
| [HD-2D](../styles/hd-2d.md) | Sprite treatment, ground shadow, focus band and world lighting | Keep the sprite readable without flattening the set or shading it twice |
| [Low-poly 3D](../styles/low-poly-3d.md) | Plane orientation, normals and broad value bands | Use highlights to explain facets without sparkling on small triangles |
| [High-fidelity 3D](../styles/aaa-3d.md) | Calibrated surfaces, indirect light, exposure and graded output | Protect actionable contrast when expensive effects are reduced |

## Budget and verify

A 60 fps target allows roughly 16.67 ms for a frame. It does not give lighting 16.67 ms in addition to everything else. On the target device profile the same camera route with each expensive feature varied. Record CPU and GPU timing separately, warm-up, resolution, shadowed light overlap, visible shadow casters, transparency and frame-time tails. In an overlapped pipeline do not simply add CPU and GPU times. Prefer reducing unnecessary shadow coverage, update frequency and decorative volumes before removing the cue that teaches a move.

- [ ] Supply a top-down light plan, receiver and shadow notes, color script, exposure policy and fallback tier.
- [ ] Check motion, grayscale, muted play, reduced flashes, UI over bright and dark backgrounds and the weakest supported rendering tier.
- [ ] Test time-of-day extremes, transition reversals, spawn, save/load and crowded effects. Verify no shadow or fog creates a false traversable path.
- [ ] Mark which results are captures and which are hypotheses. For engine settings use the [live documentation procedure](../../game-director/engine/engine-protocol.md).

## Build a lighting script from states the player can enter

Treat the five-beat sequence as a small state system. A linear film can often rely on the previous shot to prepare the viewer. A player may load into power loss, return through a doorway several times, approach an alarm from behind, wait for an hour or open a bright inventory in a dark shelter. Each important state deserves a readable composition on its own and a defined transition from the others.

Start with a contact sheet at common size, display transform and intended camera. Put the normal route across the top. Add rows for reverse travel, direct entry after reload, adverse weather and reduced effects. In every thumbnail mark the dominant light mass, primary dark shape, first usable object, intended emotional change, alert exception and any area where detail can be surrendered. If two adjacent beats are indistinguishable, change one controllable relationship before repainting everything.

| Beat | Direction and apparent size | Value or color contract | Persistent cue | Alternate entry test |
|---|---|---|---|---|
| Approach the foggy dock | Broad sky, restrained directional component | Quiet blue-green field, warm localized work light | Paired posts and open rope coil | Turn away from the work light, then reorient |
| Enter machinery | High side opening and reflected fill | Large dark room with a warm middle plane | Wheel rim against a quiet panel | Load inside facing the opposite wall |
| Alarm | Local change on the housing and belt | Preserve ambient groups, add a short directional priority change | Printed chevron and moving mechanical guard | Enter after the alarm began, with audio off |
| Power loss | Work sources extinguish, exterior opening remains | Lower interior levels, hold a floor-to-exit separation | Mechanical handle and doorway contour | Start here without seeing the prior light layout |
| Dawn | Low broadening sunlight with a readable shaded landing | Open the upper range without losing near silhouettes | Horizon gap and safe step | Reverse immediately into the shelter |

Keep an **environment layer** for time, weather and regional light, a **play layer** for objective and hazard visibility and a **presentation layer** for limited accents, lens effects and grade. These describe responsibility. They need not be separate rendering passes. Decide who controls exposure, sky contribution, direct lights, reflection refresh, particles, emissive appearance and safety cues. An alarm that changes a visual material by itself may leave the matching physical light unchanged. A scripted dusk that overrides every emissive may silently extinguish the emergency handle.

### Compare a color script with a value script

Use three to five coarse tone families across the route. In the foggy exterior the actor can be a dark cutout on pale water. Inside the room the actor's lit shoulder can become the bright edge on a darker wall. Plan the crossover inside the doorway. If the actor and backdrop have identical values during the blend, the silhouette momentarily disappears. Move the dark jamb, introduce a maintained side contribution, change the timing or retain a small identifying shape. Inspect intermediate frames, especially while the player turns.

For the control itself, choose a constant identity and a changing state. The wheel keeps its circular break in the wall. A small wedge grows or rotates to show readiness. Color reinforces the change. Under an orange sunset the wedge can lose hue separation. Its change of geometry should remain visible. Check grayscale, common color-vision simulations, low exposure, reduced motion, a bright display environment and the final interface. Simulation is a useful diagnostic and still needs actual users for an access claim.

## Change time and weather coherently

Pick a few representative lighting keys rather than polishing every minute. Record sun direction and apparent size, direct intensity and color, sky contribution, cloud cover, horizon, ground bounce, artificial lights, atmosphere, wetness, reflection source, exposure range and any required state transitions. Give time control a deterministic path for test and a stable way to load the current state. A stopped clock, a fast skip and normal passage should all arrive at the intended conditions.

| Weather or time change | What moves together | What can lag deliberately | What often gives away the trick |
|---|---|---|---|
| Clear to overcast | Less directional contrast, broader sky, changed sky reflection | Ground and roof wetness if rain has not started | Deep sharp sun shadows beneath dense cloud |
| First rain | Darkening patches, new thin-film reflections, sheltered dry areas | Puddles fill where drainage allows | Uniformly polished stone indoors and outdoors |
| Rain clears | Cloud opening, changing highlights, decreasing airborne droplets | Standing water and wet cloth remain | Road dries in the same instant as the sky clears |
| Afternoon to sunset | Longer directional shadows, changed sky and horizon, warmer sun under chosen conditions | Interior lights follow their own schedule | Bright direct light from below an opaque horizon |
| Night | Relevant artificial sources, adapted contrast and a coherent ambient floor | Some signs go dark with narrative state | Every surface equally blue regardless of local light |
| Fog moves through | Depth separation, reduced distant difference, changing local shafts if lit | Damp surfaces and accumulated water | Dense air on the world but unaffected particles or hair |

A scene can be stylized and still internally coherent. In a painted game, use two or three material ramps with matched roles instead of recomputing the sun. In a diorama, shift the environment and sprite treatment together without recoloring every pixel on each light update. In a realistic renderer test [bounced light, reflection and participating media](19-light-transport-and-atmosphere.md). The visible requirement drives the choice.

### A storm transition with asymmetric timing

A hypothetical sequence takes twelve seconds from the first cloud shadow to steady rain. At time zero mark the open sky and dry patches. Over the next four seconds move a broad shadow across the jetty while retaining a readable rope. At four seconds let the first wet marks appear in exposed places. Over the remaining eight seconds grow the pooled reflections in depressions and add a light veil where the air is lit. The timing is authored for readability. It makes no claim about meteorology. When rain stops, let the sky clear before the ground dries. Track a monotonic wetness state for sheltered and exposed areas separately if gameplay requires persistent tracks.

Freeze the transition at three seconds, seven seconds and eleven seconds. Compare a fresh load, a continuous run and a time skip to those states. If an important lamp appears twice after reentry, identify whether its physical source, emissive material or presentation overlay was restored twice. If reflections show a dry sky while the ground is wet, determine whether that is an intended clearing state or a stale capture. Record enough state to reproduce the distinction.

## Control exposure as a gameplay variable

Establish a readable reference under fixed exposure first. Test adaptation separately. Record a luminance or exposure trace when the renderer supports one. Distinguish scene-referred light, camera exposure, display mapping, lens effects and final interface. In an ideal linear stage one stop doubles or halves exposure. A two-stop increase multiplies values by four before clipping or a nonlinear display transform. The displayed image does not necessarily get four times as bright.

Suppose a player leaves a tunnel moving at 6 m/s. The first mandatory ledge is 9 m from the exposure boundary. Straight-line travel gives 1.5 s. If the ledge becomes legible only after 1.1 s, a maximum of 0.4 s remains before reaching it, even before input or animation commitment. Move the ledge back to 15 m and the same assumption leaves 1.4 s. Another option is to reveal the landing through a shaded opening, adjust adaptation or provide a safe space before movement resumes. Test what players can actually perceive. A bright sky pixel passing the meter's target tells little about a shaded ledge.

- Compare looking at the floor, bright horizon and a point light. A small intense sign can affect some metering strategies. Record the actual metering region and any exposure compensation.
- Cross both directions repeatedly. A transition tuned for dark to bright can fail in reverse. Test a camera cut and a player standing halfway across the threshold.
- Open a bright overlay, change a setting and close it. Check whether background exposure continued to adapt and whether the return reveals the same threat state. The overlay itself may have a different display path.
- Check standard and high dynamic range outputs where supported. Inspect black detail, bright color identity, highlights, visibility of shadowed controls, subtitles and comfort under the intended viewing conditions. Keep bright effects adjustable and maintain information when they are reduced.

## Produce a lighting comparison that can change a decision

For each candidate, capture the same frame and a motion interval. A still proves neither a slow response nor a temporal artifact. Hold resolution, content, camera, output and exposure fixed for diagnosis. For the intended presentation also capture the normal adaptive setup. Label the two sets. Capture the first fault and one later settled frame. If the problem appears before grading, solve it upstream. If the upstream image is sound, inspect the grade, glare, adaptation and display route.

| Symptom | Controlled comparison | First useful edit |
|---|---|---|
| Faces appear waxy under a warm lamp | Neutral light, then same camera with scattering changed and exposure locked | Restore planes through scattering scale or key direction before adding pores |
| An apparently bright wheel is missed | Remove surrounding motion and inspect silhouette at the decision distance | Quiet the wall or open the silhouette around the hand |
| A room feels flat | Compare direct only, sky only, indirect and the composite | Recover large directional grouping, reduce conflicting fill |
| Night read depends on a pulsing red cue | Freeze animation, remove hue, examine path and warning separately | Add a persistent shape with a stable timing cue |
| Fog wipes out the route | Compare at equal distances, then separate sky, medium and bloom | Localize haze, lower path density, shorten cue distance or restore a nearer guide |
| A light flickers at the edge of play | Traverse the same path in each direction, inspect shadows, detail changes and history | Correct the first changing representation before changing the whole palette |

Close with the approved state thumbnails, lighting ownership, exposure transition, atmosphere rationale, protected cues, affected tiers, cost of the most expensive overlap and a second route. Use [frame intervals](../templates/shot-and-performance.md) for measured performance and [the review checklist](../checklists/art-review.md) for appearance and playability. Include the before and after capture if the project is available. Otherwise deliver a repeatable plan and identify what still needs a real image or device.

## Sources

Gurney, *Color and Light*, chs. 2–4, 7 and 10–11 on sources, form, gamut, atmosphere and color scripts. Block, *The Visual Story*, chs. 2, 5–6 and 9–10 on contrast and progression. Bacher, *Dream Worlds*, chs. 8 and 14 on value and mood. Mateu-Mestre, *Framed Ink*, chs. 2–4 on grouping and reflected light. Akenine-Möller and colleagues, *Real-Time Rendering*, 4th ed., sections on shading, shadows, indirect light and optimization. The route and performance checks are original applications.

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

## Sources

Gurney, *Color and Light*, chs. 2–4, 7 and 10–11 on sources, form, gamut, atmosphere and color scripts. Block, *The Visual Story*, chs. 2, 5–6 and 9–10 on contrast and progression. Bacher, *Dream Worlds*, chs. 8 and 14 on value and mood. Mateu-Mestre, *Framed Ink*, chs. 2–4 on grouping and reflected light. Akenine-Möller and colleagues, *Real-Time Rendering*, 4th ed., sections on shading, shadows, indirect light and optimization. The route and performance checks are original applications.

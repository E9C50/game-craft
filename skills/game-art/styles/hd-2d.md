# HD-2D production track

Use for crisp authored sprites moving through a lit, dimensional set. The central problem is keeping one believable ground contact and one readable scale while camera depth, focus, shadows and lighting change. Deliver a calibrated test scene, sprite-to-world contract, lighting and focus plan, fallback tier and a camera route for review. All values below are project examples, independent of any shipped game's settings.

## Choose a projection and scale contract

| Choice | Use when | Cost to check |
|---|---|---|
| Orthographic world with upright or camera-facing sprites | Tactical scale and stable pixel size matter most | Limited perspective depth, parallax and overlap must carry distance |
| Narrow perspective over a bounded play band | You want a miniature set and some scale change | Foreground magnification, distant shimmer, depth-of-field coverage |
| Freely moving perspective | The camera is part of the promise | Directional sprite variants, edge-on collapse, changing magnification and occlusion work multiply |

**Calibration example.** A character uses a 40 × 56 source cell with **48 visible pixels** from foot to crown. The visible height is 1.6 world units, giving 30 source px/unit. A screen-parallel billboard in a 1080-pixel-high orthographic output with a 12-unit vertical span renders at 90 output px/unit, or 3 output pixels per source pixel. The visible actor is 144 output pixels high. A 720-pixel output with the same span gives 2× and 96 pixels. Measure the opaque figure, not transparent padding. If an upright card is viewed from above, account for projected foreshortening or measure both endpoints directly. A flat ground tile and a vertical actor project differently.

In perspective use projected pixels ≈ viewport height × object height / (2 × view-space depth × tan(vertical field of view/2)) for a screen-parallel card. With a 1080 px view, 1.6-unit figure and 30° vertical field of view, depth 18, 22.4 and 27 units give roughly 179, 144 and 119 px. A single crisp integer scale at all depths is impossible under continuous perspective. Choose a narrower play band, a stable orthographic view, or a tested filtering policy. Avoid quantizing world scale per frame without a transition test. Use `python scripts/art_budget.py project 1920x1080 1.6 --fov 30 --depth 22.4` from game-art.

## Assemble a test diorama

1. Build a short quay with a front railing, stairs, a lantern, a canopy, a dark doorway and a distant skyline. Use plain surfaces. Put the sprite at near, middle and far walkable positions. Add another actor at the same screen position on a different floor.
2. Anchor the sprite at the midpoint between planted feet. Treat the navigation root, collision shape and graphic pivot as separate named objects. For a camera-facing card, rotate around that pivot and check feet on sloped ground, turning, steps and jumping. A moving camera must not change effective reach.
3. Choose how the sprite faces. Full billboarding preserves the drawing but may tilt feet away from the ground. Yaw-only rotation maintains a vertical body but foreshortens under steep angles. An authored fixed direction can be strongest with a locked camera. Test front, rear, diagonal and extreme allowed view. Use a stable facing threshold near direction boundaries.
4. Resolve intersections deliberately. Let opaque geometry occlude where depth is truthful. Use a tested cutout, depth or sorting strategy for sprite silhouettes and separately sort translucent effects. Foot-based ordering alone cannot distinguish a bridge from the ground below. Preserve depth layers and avoid globally forcing characters to the front.
5. Test occluders from the player's route. Fade or cut away selected foreground pieces when necessary. Keep nearby threats and interactables legible in a crowd. Set collision from the world representation, independently of alpha and visual lean.

## Reconcile painted and dynamic light

Choose one base treatment and document it for every sprite family.

- **Painted values with controlled world tint.** Preserve the authored ramp, respond gently to environment color and use a contact shadow or proxy caster. Keep local color and facial features stable through transitions.
- **Lit sprite with authored normals or coarse regions.** Define directions consistently as the billboard rotates. Test front light, back light and a moving point source on both sides. A flat normal can light an entire body like a signboard. A painted highlight plus an unrestricted second specular pass can double the shine.
- **Grounding.** Place a small contact cue under the support foot and a broader projected shadow where appropriate. A simple proxy may cast a more convincing shadow than a rotating card. Separate the shadow from the actor during a jump, then restore contact at landing. Match the key direction on nearby props.
- **Material hierarchy.** Let the set share the sprite palette in broad groups. Keep mid-frequency texture behind actors quiet. Spend sparkle on a deliberate element such as the one visible winch. Wet floors, lantern bloom and water reflections must not manufacture a second actor or a false danger signal.

## Focus and post-processing

First approve all play with blur and bloom disabled. Define the near and far **important** depth bounds including raised enemies, the far end of a jump and the actual target of an interaction. Choose a focus distance and aperture or equivalent blur model so both limits stay readable. For the example, try focus near 22.4 units and keep all required cues from 18 to 27 units within a measured blur diameter of about one output pixel. A distant skyline can tolerate a larger illustrative 4–8 px blur. These are image-space review targets. Determine renderer settings from the actual lens, sensor model and current documentation.

Run rails, hair, sprite edges and translucent effects across the focus boundary. Look for foreground color bleeding into cutouts, flicker, ghost trails and sharpness pumping on stairs. Compare a lower-cost tier with no depth of field or bloom. Preserve hierarchy through value, overlap and controlled detail even there. Apply text and HUD at a stage where the world blur cannot soften them. Offer reduced-motion, flash and blur controls where applicable.

## Sign-off route and fixes

| Observation | Isolate | Correct first |
|---|---|---|
| Feet float after turning | Disable shadow and mark the world root | Align pivot, projection and slope handling |
| Outline crawls at distance | Hold the camera, then isolate filtering, temporal processing and atlas neighbors | Adjust magnification band, filtering, padding or distant art |
| Sprite looks pasted on | Compare contact, local value, key direction and ground tint | Unify shadow and light response before adding fog |
| Player vanishes behind a rail | Compare world depth and transparent draw order | Use a targeted occluder treatment, never global foreground priority |
| Translucent edges are expensive | Capture fill cost with the same camera and layers disabled individually | Tighten card bounds, reduce overlap, simplify far layers |

Run near → far → stair → bridge → canopy → return at slow and fast speed. Capture full and reduced effects at minimum and intended output, with the camera idle and moving. Verify gameplay, readable faces and stable depth before scaling the asset list. Link the [pixel track](pixel-2d.md), [lighting](../references/10-lighting-and-mood.md), [technical art](../references/12-materials-pbr-and-tech-art.md) and [asset sheet](../templates/asset-spec-sheet.md).

## Write a testable diorama recipe

Begin with one working camera and a second view designed to reveal the first compromise. Avoid inheriting a lens, tilt, bloom radius or texture scale from an unrelated reference. What matters is the projected actor, visible ground, readable action and tone relationship. Use the [projection tool](../scripts/art_budget.py) for a screen-parallel starting point, then measure the actual sprite in a rendered frame.

| Parameter | Stable-scale trial | Bounded-perspective trial | Reject if |
|---|---|---|---|
| Target | 1920 × 1080, then 1280 × 720 | Same outputs and same actor source | Smaller supported output loses the required mark |
| Source and root | 40 × 56 cell, 48 visible pixels, feet on a shared ground anchor | Identical source, trim offsets and anchor | Turning or changing drawing shifts the root |
| Projection | Orthographic vertical span of 12 units | Vertical 30° view, actor depth near 22.4 units | Player can reach depths outside the tested band |
| Coverage | Screen-parallel body about 144 px at 1080 | Roughly 119 to 179 px at depths 27 to 18 | An edge or marker alternates between unreadable widths |
| Lighting | Authored ramp with controlled environmental tint | Compare the same ramp with coarse regional response | Entering shade reverses facing or hides the active hand |
| Contact | Ground-facing oval plus a simplified moving caster when needed | Same contact anchor, separate card-facing comparison | Shadow rotates with the camera while the lamp stays fixed |
| Focus and lens | No blur, no bloom for the first proof | Focus near the middle of the action band, conservative blur | Nearest hand or far warning is blurred at commitment |
| Background | Deliberate value separation and one large depth cue | Add controlled parallax, atmospheric depth and an optional distant blur | The largest attention event occurs behind the playable lane |

The two trials answer different questions. The stable camera is a scale and contact control. The perspective version asks whether stronger depth earns its extra filtering, focus and facing work. Keep art, route, lighting and timing identical for the comparison. If the whole route depends on strict source-pixel widths, an orthographic control may already be the right production choice.

### A projection check for upright cards

The orthographic example assumes the figure's vertical axis is parallel to the image plane. Tilt a camera down 30° from the horizontal while leaving a vertical actor card upright and facing the camera in yaw. Its projected vertical component in this simplified view is reduced by `cos(30°)`. A nominal 144 px body becomes about 124.7 px. A ground segment extending away from the viewer through the center of that same orthographic view projects with a factor of `sin(30°)` along the vertical screen axis. One world unit of forward ground depth occupies 45 vertical pixels even though a horizontal screen-aligned unit spans 90 pixels.

This difference explains why square tiles need not look square on screen. It also explains why a standing sprite placed beside a 1.6 m doorway can look too short despite correct source dimensions. Decide whether to preserve true height, authored facing, pixel scale or a controlled visual adjustment. A full billboard can restore the drawn height but may put the head and feet on a slanted plane that intersects the set. A compensated upright graphic can keep the feet fixed but changes visual proportions relative to the geometry. Inspect the contact from the maximum tilt before choosing.

For a perspective camera, project top and bottom endpoints through the actual matrix when depth varies across the card. An approximate number taken at the foot cannot establish the head position. If the camera zooms, record projected height at the start, end and critical interactions. A one-pixel mismatch in source art at 3× can become a three-pixel gap at the foot. Separately inspect any dynamic-resolution or reconstruction stage that resamples the already projected figure.

## Build contacts for stairs, slopes and bridges

Place the navigation root on the intended support surface and orient the graphic around the active pivot. Name the collision volume, visual pivot, forward direction, contact shadow, shadow caster and landing point separately. In a diagnostic scene draw a dot at each foot, the root and the surface contact. Record camera position, support identity and state as well as the drawing index.

1. **Flat quay.** Stand still on a grid intersection. Rotate the allowed camera while the actor faces the same world direction. The active sole should remain at the intersection. If the whole body swings in an arc, check whether the card rotates about its center instead of the intended foot point.
2. **Sloped ramp.** Move slowly across the slope and stop at the steepest section. A wide drawn stance may put the uphill boot through the ground while the downhill one floats. Choose a smaller stance, a dedicated slope drawing, an adjustment to the visual feet or a route with a flatter interaction pad. Check against the side silhouette.
3. **Steps.** For a stair with a 0.2-unit rise in the stable camera above, the upright vertical change projects to roughly 15.6 px per step at a 30° downward angle. A smooth ramp collider can place the foot between drawn risers. Match authored timing, visible surface and collision or deliberately simplify the landing art. Smoothing the camera cannot correct the foot.
4. **Bridge and underpass.** Put two actors at overlapping screen positions on different levels. Confirm the upper deck masks the lower actor only where geometry blocks the view. A single sort row tied to screen height cannot resolve this crossing. Separate support layer, depth test, opaque cutout and transparent effects. Test a long scarf and a jump through the overlap.
5. **Interaction.** Attach a visible hand marker to a crank point authored in world space. Compare front, back and diagonal poses at the nearest and farthest positions. A camera-facing arm is a graphic approximation. A gameplay trigger must use the agreed reach rule even when the rendered fingers appear closer. Reposition the interaction pad if the pose cannot sell both views.

### Choose a facing change that will not flicker

With eight directional drawings, neighboring directions are 45° apart and ideal sector boundaries sit 22.5° from a center. A noisy input near a boundary can swap frames every tick. As a trial hold the current direction until it passes 25.5° from its center. After switching, allow the reverse switch only when the original angle falls below 19.5°. That produces a 6° hysteresis band around this boundary. Test a slowly rotating camera, a stationary actor and a rapid reversal. A large band can hold an implausible facing through an aimed attack.

Keep the world direction independent of the chosen drawing. A turn may be motivated by aim, movement, gaze or an explicit action. Document which wins on the first frame of a cast and which can change during recovery. Use direction-specific art when mirroring a tool would put a warning on the wrong side. A second camera or mirror may see a different view. Check whether per-view orientation, a proxy or an authored restriction is required.

## Reconcile a pixel edge with a continuous frame

The set may be shaded at full output resolution while the texture of a small actor contains a hard source grid. A moving perspective scale cannot preserve exactly equal integer pixel widths everywhere. Compare sampling policies under **motion**. Nearest filtering can preserve sharp texels at exact magnification yet produce uneven widths at fractional scales. A controlled filtered or derivative-aware reconstruction may reduce shimmer at the cost of a softer transition. Pick a policy by the moving silhouette, eye cluster and tool edge. Keep the source file crisp.

| Failure | Freeze first | Then change one variable |
|---|---|---|
| Pale ring on dark tiles | Unlit sprite at full alpha and an edge crop | Verify straight or premultiplied convention and hidden border colors |
| Fine bangs disappear on a pan | Native sprite and final motion, same scale | Test cutout threshold, coverage, filtering and temporal history separately |
| Screen-space rain goes behind the near sprite incorrectly | Depth and material order | Compare alpha cutout, true transparency and separate foreground particles |
| Card shadow becomes a thin line | Camera orbit with a fixed light | Test a stable capsule or low-detail proxy with matched foot contact |
| Sprite relighting flips on turn | Tangent and world directions, facing index | Rotate the normal basis appropriately or select a controlled authored light region |
| Portrait appears double lit | Unlit ramp, diffuse response and specular response | Restore a single owner for strong highlights and keep the authored face landmarks |

A sprite's RGB can remain meaningful even in transparent texels because filtering reads neighboring samples. Keep a controlled border and test each mip or atlas reduction used in the shipped build. An opaque cutout can write useful depth but may make thin elements disappear near its threshold. A blended edge may look smooth yet fail sorting or blur with the wrong plane. Compare the target camera, supported anti-aliasing path and the actual material implementation. See the current [SpriteBase3D reference](https://docs.godotengine.org/en/stable/classes/class_spritebase3d.html) for one engine's card and shadow behavior. Check the installed version before mapping controls.

### Stage focus and cost like a playable sequence

Use a neutral rail texture alternating dark and light source marks at near, action and far depths. Inspect the width of the edge response in final output pixels. Compare the subject's eyes, high-contrast fence, fine particles and the far target at rest and in a pan. The meaningful subject can be an enemy in the distance while the hero is foregrounded. Preserve the full required band. Avoid automatic focus snapping to a transient particle or the nearest rail.

First disable depth of field, motion blur, strong glare, lens distortion, dynamic resolution and temporal reconstruction where supported. Establish whether the card and the world align. Restore the chosen features one at a time. If a temporal method is part of the required rendering path, preserve a compatible comparison and identify which change also altered sample coverage. Test history after a cut, an occluder, a quick turn, a loading transition and a change of character direction. Incorrect motion vectors or retained history can smear a detail even when the stationary image is perfectly sharp.

For the reduced tier, start with stable authored tint, a contact cue, value separation, simpler distant geometry and restrained local light. Compare the cost of a dense particle scene, large overlapping cutouts, transparent water, one moving local light and a shadow-casting crowd. Check image quality after dropping blur and distant shadows. A crowded market can be limited by fragment overdraw even when every sprite is just a pair of triangles.

Return the two camera recipes, chosen path, accepted scale variation, root and sorting diagram, lighting ownership, near/far comparison and an actual motion record if available. For a proposal specify which capture would invalidate the choice. A miniature appearance comes from coherent scale, staged depth and light. A strong blur alone cannot repair an incorrect ground relationship.

## Sources and limits

Azzi, *Pixel Logic*, chs. 1–3 for sprite edge and palette decisions. Akenine-Möller et al., *Real-Time Rendering*, 4th ed., sections on texturing, billboards, transparency, shadows and image effects. Gurney, *Color and Light*, chs. 2–4 and 10. Non-book reference for the production approach: [Unreal Engine developer interview about combining pixel art, camera work, lighting and 3D environments](https://www.unrealengine.com/en-US/developer-interviews/octopath-traveler-ii-builds-a-bigger-bolder-world-in-its-stunning-hd-2d-style). The numeric recipe is original and must be calibrated in the target scene.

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

## Sources and limits

Azzi, *Pixel Logic*, chs. 1–3 for sprite edge and palette decisions. Akenine-Möller et al., *Real-Time Rendering*, 4th ed., sections on texturing, billboards, transparency, shadows and image effects. Gurney, *Color and Light*, chs. 2–4 and 10. Non-book reference for the production approach: [Unreal Engine developer interview about combining pixel art, camera work, lighting and 3D environments](https://www.unrealengine.com/en-US/developer-interviews/octopath-traveler-ii-builds-a-bigger-bolder-world-in-its-stunning-hd-2d-style). The numeric recipe is original and must be calibrated in the target scene.

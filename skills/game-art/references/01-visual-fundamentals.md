# Visual fundamentals at the gameplay camera

When a scene feels flat, muddy or inconsistent, reduce it to **space, shape and value** before changing its surface finish. Supply a diagnosis tied to the intended action, a small group of visual rules, and a comparison that could show the fix failed. Separate what you actually saw from what you would inspect if a capture were available.

## Read a frame in seven passes

Block's seven visual components give independent controls. Change a single component in a thumbnail to learn which one carries the message. Use contrast to separate important differences and similarity to group things that belong together.

| Component | Practical decision | Isolation test |
|---|---|---|
| Space | Flat icons, layered stage, measurable deep space or deliberately uncertain depth | Remove surface texture. Can a player still judge where to stand? |
| Line | Dominant direction, gesture, path and boundary | Trace the longest edges. Do they point to a destination or spill out of frame? |
| Shape | Mass, proportion, gaps and repeated family traits | Fill actors as solid silhouettes and identify role, facing and action |
| Tone or value | Relative lightness, shadow families, light against dark | Reduce to three or five gray groups. Locate the first point of attention |
| Color | Hue family, relative warmth, saturation and reserved accents | Remove hue, then swap the background. Does the signal keep its meaning? |
| Movement | Motion of subject, environment, camera and viewer's attention | Hold the camera, then hold the subject. Which movement hides the useful cue? |
| Rhythm | Repetition, pause, change in spacing or speed | Follow repeated posts, steps, cuts or flashes. Locate the deliberate break |

A shape does not have a universal personality. Try one round, one tall and one tilted version of the same mass against identical neighbors. A tilt may feel unstable on a ledge and energetic on a track. Check the intended reading with people who have not seen the brief.

## Construct a credible volume

1. **Fix the eye and scale.** Mark horizon, ground, one familiar object and the camera's permitted motion. With a level pinhole camera the horizon is eye height. Parallel horizontal edges sharing a direction meet at a common vanishing point when they recede. Tilting the view moves the horizon. In orthographic projection parallel edges stay parallel, so use overlap, contact, tonal separation and explicit scale cues.
2. **Place a box first.** Draw the object's footprint, height, centerline and working clearances. Split a projected rectangular face with its diagonals to find its center. Subdivide before adding doors, wheels and repeated parts. Equal screen spacing rarely represents equal depth in perspective.
3. **Build cross-sections.** Wrap a contour around the mass. Fit a wheel or arch inside its supporting plane and check near/far width, axle, thickness and symmetry. A mirrored detail needs the same attachment logic on both sides. Verify a difficult turn with a simple 3D proxy or an extra view.
4. **Show support and force.** Put contacts on the same floor, check the projected weight against the support area for a resting pose, and show where load travels through struts or joints. Hanging loads need anchors. A deliberate imbalance should imply a recovery step or an external force.
5. **Choose which edges survive.** A sharp edge can mark a contact, change of plane or focal accent. Let nonessential edges merge where values are close. Keep the path and hazard boundary distinct before restoring wear or surface noise.

### Screen-size test

For an orthographic view spanning 12 world units vertically at 720 output pixels, an upright, screen-parallel 1.5-unit prop covers 90 pixels. A trim 0.02 units across projects to 1.2 pixels. It may shimmer after motion or resampling. Group it into a larger shape, make it a controlled highlight or remove it from the distant variant. For a perspective view, a screen-parallel height h centered at depth z covers approximately H × h / (2 z tan(vertical field of view / 2)) pixels for viewport height H. Check the result in the actual camera. Tilted objects, lens changes, cropping and dynamic resolution alter the footprint.

## Organize value before hue

- Pick the principal light direction and represent the object with a few planes. Separate direct light, form shadow, cast shadow, contact and reflected fill. Keep the shadow family coherent while preserving important silhouette gaps.
- Make a two-value version to check the main grouping, then split groups to model form. A foreground arch, working space and distant city might use dark, middle and light families. If the darkest area is also a playable pit, provide a distinct edge and depth cue.
- For a desired focal point, compare the **local** difference across its boundary. A dark courier against a dark doorway disappears even if the whole image has an excellent histogram. Change the area behind the courier, move the pose, or reserve a lighter trim on the functional edge.
- Compare the same material on different planes under the same light. If the lights contradict one another, surface detail cannot fix the volume. For a metal, what it reflects may dominate its apparent tone. See [lighting](10-lighting-and-mood.md) and [materials](12-materials-pbr-and-tech-art.md).

## Build a palette the team can reuse

Define a neutral family, an environmental family and a scarce accent by function. Design ramps by value and temperature together. Check the middle of each ramp against both common backgrounds. Two hues with equal perceived lightness can merge when desaturated. A colored light also changes apparent surface color, so sample the final displayed frame as well as the source swatch.

**Example, an overcast ferry dock.** Use blue-gray broad masses for water, warmer muted stone for the walkable quay and a pale rope coil on each usable mooring. Save a pointed double pennant and high local contrast for a dangerous crossing. At sunset the rope loses hue separation, but the coil shape and light edge remain. A decorative white sail beside the pennant could steal priority. Group the sail with the sky before making the warning brighter.

## Failure triage

| Symptom | Check first | Cheap correction |
|---|---|---|
| Toy-like scale | Repeated details are the same apparent size at every depth | Add a physically consistent step, railing or handhold and compare views |
| Cardboard cutouts | Missing contact, mixed light, no overlap | Anchor feet, repair cast direction and stagger forms |
| Muddy palette | Similar local values and uniform saturation | Separate two large groups and reserve one accent |
| Busy but lifeless | Same edge density and spacing everywhere | Reduce middle-frequency noise near action, break repetition intentionally |
| Beautiful still, lost in motion | Small patterns, camera vibration and post effects | Compare held and moving views at minimum resolution. Remove the smallest unstable detail first |

## Acceptance

- [ ] Location, role, facing and intended first action still read in a small grayscale frame.
- [ ] The scene has consistent projection, support, light and material logic across neighboring views.
- [ ] An accent is identifiable by a second cue. Important boundaries survive actual motion and display conditions.
- [ ] The proposed correction states what changed, what it protects and what to capture next.

Continue with [composition](02-composition-and-eye-flow.md), [readability](04-gameplay-readability.md) or the [style bible](../templates/style-bible.md).

## Construct the dock from a perspective contract

Before painting a polished dock, record the viewer's height relative to the planks, camera direction, field of view or orthographic span, ground scale, actor height and the closest accessible waterline. Draw a deck rectangle, a hanging lamp, a mooring post and one rope. Use the same scene for every diagnostic pass. A beautiful view that requires the post to move between angles is unsuitable for an unrestricted camera unless the production deliberately manages that illusion.

1. **Set the eye line.** In a level perspective view, the horizon gives the observer's eye height on level ground. Identical vertical figures standing on that ground meet the horizon at the same physical height. A character up a stair or leaning toward the viewer requires a different construction. In a pitched shot the horizon can leave the image. Recover it from the vanishing directions of parallel ground lines rather than assuming it crosses screen center.
2. **Choose directions.** Extend two independent sets of parallel horizontal edges to recover their vanishing points. Keep the platform boards, railing and crate faces consistent with their own orientations. Rotate a crate and its horizontal directions change. A parallel family can also vanish at infinity. Parallel projection preserves parallelism. Do not introduce arbitrary convergence into an orthographic tile set.
3. **Fit a measuring box.** Place a person and a standard crate beside the mooring. Subdivide a plane by crossing its diagonals to locate its physical center in projection. Repeated spans along a receding rail compress toward the vanishing point. Use the grid, a perspective construction or a small 3D proxy to transfer intervals. Uniform screen spacing on a perspective dock makes the end bays appear enormous.
4. **Construct round objects inside a plane.** Locate the rope wheel's axle, draw its enclosing square and the four contact points of its circle with that square. Project the surrounding structure before drawing the curve. A strongly foreshortened perspective ellipse need not have its apparent center at the projection of the axle. Check a second section along the shaft for thickness. Confirm the rope actually feeds into the groove.
5. **Check visibility and support.** Continue hidden forms through overlap on a separate layer. A railing can disappear behind the actor but must reappear at the right height. Follow every heavy form down to its supports. Drop a temporary vertical from a hanging lamp and compare the anchor, cable direction and moving range. In a free camera inspect below the deck and behind the station.
6. **Break the construction only with intent.** A larger interaction ring, slightly wider path or shifted hand can be necessary at play scale. Document whether the change belongs to geometry, projection, texture or interface. The collision boundary and visible consequence still need to agree.

### Projection experiment

Take a vertical 1.5 m post centered on an image plane perpendicular to a perspective camera. With a 60° vertical field of view and a 720 px image, the visible vertical span at an optical depth of 6 m is approximately `2 × 6 × tan(30°) = 6.928 m`. The post projects to about 156 px. At 12 m it falls to about 78 px. The post's endpoints must share that depth for this simple ratio. A slanted boom may cross several depths and needs endpoint projection. Use the [asset sheet](../templates/asset-spec-sheet.md) to repeat the comparison.

At a 156 px post height, a painted warning stripe occupying 1/20 of the height is around 7.8 px high. At twice the distance it falls to 3.9 px before filtering and occlusion. A thin diagonal hatch inside the stripe may be lost first. Protect the large band and its location. Add a second shape for danger before spending pixels on smaller lettering. A distant interaction can use a simpler authored representation if the cue remains recognizable. Run the test during a camera turn because a stable still can conceal flickering subpixel lines.

## Read three light contributions on one form

Clear outdoor daylight can be studied as direct sunlight, broad light arriving from the sky and light reflected upward or sideways from surrounding surfaces. The balance changes in overcast weather, under a canopy, near bright masonry and after sunset. Observe the direction and color of each contribution. Treat them as light paths rather than a requirement to place three artificial lamps everywhere.

| Contribution | First observation | Isolation experiment | Failure to catch |
|---|---|---|---|
| Direct source | Orientation of the largest lit planes and the cast shadow | Rotate only the key around an untextured post and sphere | Highlight painted into albedo, contradictory shadow direction |
| Sky and open environment | Upward-facing planes in shade receive broad illumination | Move the same gray proxy from open dock to shelter | Uniform blue everywhere, including enclosed undersides |
| Nearby bounce | A wall or deck changes the color or value on the facing plane | Compare a neutral board and warm painted wall at the same distance | A permanent orange tint traveling with the post |

A diffuse gray sphere under a strong source is a compact lesson in form. Mark the area facing the source, the turning halftones, the boundary where direct illumination ends, the shadow-facing body and any reflected lift. On a smooth sphere lit by a small distant source the direct diffuse term falls with the cosine of incidence. On a box it changes abruptly at the plane break. The highlight moves with view and the surface model. Do not align it mechanically with the brightest diffuse patch.

Distinguish **form shadow**, which appears as a surface turns away from a source, from **cast shadow**, which appears when another surface blocks the path. A contact zone can darken because little of the surrounding environment is visible. A band of deeper form shadow can arise between direct light and a strong reflected contribution. A painted black band around every form ignores the actual environment. Compare a pale deck and dark water below the same sphere. The reflected lift should change.

### Diagnose shadows from the object outward

- Trace rays from the source past the silhouette onto the receiver. For a distant directional source over level ground, an upright post of height h gives an ideal shadow length `h / tan(elevation)`. A 2 m post with a 30° solar elevation casts about 3.46 m horizontally on that plane. A slope, bent post, blocked sun or near lamp requires a different construction.
- Start at the contact. A gap between the cast shadow and a shoe can make a planted character float. Compare foot geometry, contact pose, shadow offset and surface height independently. An airborne foot should have an appropriate separation.
- For an extended light source, increasing separation between blocker and receiver can broaden the penumbra. A very small source creates harder transitions. Check a railing close to a wall and another across an open landing. A single uniform blur often fails the comparison.
- Keep a selective edge budget. A crisp contour can indicate a hard object or attract attention. A soft transition can suggest a turning plane, atmospheric depth or defocus. If every edge is sharpened, a decorative plank can compete with a thin warning symbol. Check at native size and at a reduced preview.

A useful diagnostic painting contains the same post in clear noon, overcast and late light. Preserve the material and dimensions. Change the light paths, shadow character and atmosphere. For a technical explanation of the differences use [light transport](19-light-transport-and-atmosphere.md).

## Design a working gamut and transfer it to assets

Here a **gamut mask** is an art-direction constraint on the palette. It differs from color management between display gamuts. An artist can place a small region over a hue and chroma map to define the family of colors available for a scene. The project still needs a display transform, output checks and correct handling of source color data.

1. Choose the visual hierarchy in grayscale. Allocate a large quiet value family to water and architecture, a distinct family to walkable stone and a precise light or dark break to the mooring. Test the pennant against each of those surroundings. Two different colors with similar displayed value may collapse into one shape.
2. Establish three working anchors and a quieter center. For the overcast dock use a subdued blue-green, warm limestone and a limited rust accent. Mix intermediate families for old metal, rope and wet wood. Reserve any high-chroma exception for a named function. Record why it is an exception and who can introduce another.
3. Make a short value string for each material. Compare shadow, turning plane, lit plane and accent under the same light. A cool sky and warm wall can shift the shadow in different directions. Darkening all samples by the same black overlay often kills the material distinction. In a painted scene control the ramp directly. In a relightable scene keep base color neutral to illumination and build the shift through light and material response.
4. Move the anchors for the second state. At sunset the stone and warning pennant may converge. Keep the pennant's pointed silhouette, attachment motion and clear surrounding value. Do not rely on the orange accent alone. Compare an overcast and sunset pair after compression and the intended display transform.
5. Record palette role, reference swatch, encoding, approved variation, disallowed use, adjacent backgrounds and fallback. A hexadecimal color without color space, material or exposure context is insufficient for a 3D production. Keep unlit UI colors separate from scene-referred lighting values.

### A small foundations review

Give another artist a frame with the overlays removed. Ask them to reconstruct the horizon, identify the main source and receiver, estimate where the actor can stand, name the first usable object and point out the likely hazard. Compare their reconstruction with movement and collision in the scene. Ask which visible evidence led them there. A disagreement about the sun can affect the credibility of an outdoor frame. A disagreement about the pier edge can cause an immediate gameplay failure. Prioritize accordingly.

For a practical exercise, reduce the dock to five large shapes, light it with the three contributions and reintroduce only one family of edges at a time. Save the first version in which the rope is identified at the far camera. Then remove the color and replace the floor with a bright wet surface. If the action disappears, repair the silhouette or overlap first. Keep the comparison in the [style bible](../templates/style-bible.md) as an example the next asset must meet.

## Sources

Block, *The Visual Story*, 3rd ed., chs. 1–8 on visual components, contrast and affinity. Robertson and Bertling, *How to Draw*, chs. 2–7, and *How to Render*, sections on light, form and reflection. Gurney, *Color and Light*, chs. 2–4 and 7. Bang, *Picture This*, sections 7 and 11 on controlled shape changes. Loomis, *Creative Illustration*, pp. 81–90 and 102–105 on tone and edge selection. Projection examples are original calculations.

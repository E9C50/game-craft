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

## Sources

Block, *The Visual Story*, 3rd ed., chs. 1–8 on visual components, contrast and affinity. Robertson and Bertling, *How to Draw*, chs. 2–7, and *How to Render*, sections on light, form and reflection. Gurney, *Color and Light*, chs. 2–4 and 7. Bang, *Picture This*, sections 7 and 11 on controlled shape changes. Loomis, *Creative Illustration*, pp. 81–90 and 102–105 on tone and edge selection. Projection examples are original calculations.

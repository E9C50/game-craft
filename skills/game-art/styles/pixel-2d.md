# Pixel 2D production track

Choose a native grid and a readable action before choosing palette size or drawing the full tileset. Deliver the native resolution, framing policy, sprite and tile metrics, palette roles, animation timings, export contract and a moving scale test. All dimensions below are **one sample project**. Recalculate for the user's camera and devices.

## Anchor the grid

| Property | Sample | Reason and adjustment |
|---|---|---|
| Logical viewport | 320 × 180 px, landscape | Simple integer fit at 720p and 1080p. Revisit for vertical play, text or a longer sightline |
| World scale | 16 source px per world unit, 16 × 16 px floor tile | 20 tiles across and 11.25 vertically. Allow partial tiles or reserve a controlled border |
| Actor | 24 × 32 px cell, 24 px visible body, ground pivot (12, 30) measured from cell top-left in pixel-edge coordinates | The visible body covers about 13.3% of the view height. Include room above for anticipation, enlarge the cell for a tall weapon |
| Outline | One source pixel where separation is required | Lose selected internal edges on quiet surfaces. Test dark and light neighbors |
| Starting palette | Three shared neutrals, two four-step material ramps, two protected accents | Thirteen swatches before reuse. Assign a purpose to every addition. Transparent pixels are separate |
| Animation | Four idle drawings, six run drawings and four action keys with per-drawing durations | Count the poses needed for contact and intent before ordering in-betweens |
| UI | A separate scalable text layer on high-resolution output | Let long text grow independently of the sprite grid. Check visual family at final size |

For a logical W × H and physical w × h, integer fit is k = min(floor(w/W), floor(h/H)). At 1366 × 768 this gives 4× and a 1280 × 720 image with 43 px padding on each side and 24 px above and below. At 1920 × 1080 it is 6×. At k = 0 the canvas does not fit. Choose a smaller logical view, redesign the view or explicitly accept a tested resampling policy. Do not draw a zero-sized canvas. Run `python scripts/art_budget.py fit 320x180 1366x768` from the game-art directory.

For wider displays choose letterboxing, extra scenery or additional gameplay visibility. More visible terrain can give a competitive advantage or expose spawns. Check HUD anchors, safe margins, encounter activation and touch coverage before extending the view.

## Author one clean sprite

1. Draw the smallest silhouette at 1× and place it against three typical tiles. Separate facing and tool hand using negative space. Test the active pose early. A portrait-sized concept can have details that are impossible at gameplay scale.
2. Build deliberate connected pixel clusters for the torso, head, hand, tool and shadow. Edit the staircase on a diagonal by checking the pattern of horizontal and vertical runs. Shorten runs progressively into a curve. A stray one-pixel jog changes perceived curvature.
3. Place a light family and shadow family, then the essential intermediate planes. Keep ramps related through shared values and color shifts motivated by light. Preserve a quiet region behind the actor. Reserve the urgent accent for hazards and pair it with a distinct mark or motion.
4. Check banding, where parallel rows of similar contour steps form a heavy artificial edge. Break the alignment or merge the masses. Use deliberate internal anti-aliasing where it clarifies a curve. A blended outer edge made for a white background creates a halo on dark tiles. Check actual compositing.
5. Use dithering as surface language or an intentional transition. Compare at native scale and in motion. A dense repeating checker can shimmer, simulate noise or draw more attention than the player. Keep the play plane quiet near fast action.

## Tiles, movement and export

- **Tiles.** Prototype center, straight sides, inner and outer corners, one-tile bridges, isolated islands and transitions. Define whether diagonals affect adjacency. Distinguish collision boundaries, footpaths and decorative overhangs. Test all joins on an irregular layout. Distribute variation in clusters and verify no alternate tile resembles a pickup.
- **Timing.** A six-drawing run held for 5 ticks each at 60 Hz takes 0.5 s. At 48 source px/s the body travels 24 px over the complete same-foot stride. Place contacts accordingly. Keep the foot pivot aligned through trims, hold anticipation and contact where the rule requires, and avoid duplicating the first frame at the loop end.
- **Subpixel motion.** Keep simulation positions precise. For a crisp integer-grid route, transform the actor relative to the camera and then snap the final presentation consistently. Independently rounding both can cause a one-pixel wobble. Check slow diagonals, scrolling layers and stop/start at subpixel speeds. Compare smooth camera alternatives in motion before selecting one.
- **Export.** Keep editable source, lossless runtime images, frame rectangles, original cell size, pivot, timing and event IDs together. Choose point sampling for a fixed-grid nearest-neighbor presentation. Disable unintended rescaling, lossy color changes and stray filtering. Add edge padding or extrusion appropriate to the sampling footprint. A minified or rotated sprite may need a deliberately different filtering policy. Verify actual import behavior against [current engine docs](../../game-director/engine/engine-protocol.md).

For [code-drawn sprites](../references/details/code-pixel-motion.md) use native-grid construction and a planted-foot pose trace. Compare contact ticks with the attack volume before tuning effects.

## Build a reference strip and a stress case

Use one original actor, one interactive crank, two background materials, one dangerous object and a moving platform. Produce an idle, a step, a commitment and a recovery over light and dark tiles. Place a second actor behind an overhang. Scroll diagonally, reverse, scale the UI and repeat with effects active. Review at intended output without an editor grid.

| Defect | First inspection | Corrective action |
|---|---|---|
| Uneven pixel columns | Final viewport scale and intermediate scaling | Use the agreed integer destination or test a deliberate fractional mode |
| Thin colored seams | Atlas neighbor, UVs, transparent RGB, camera transform | Extrude edges, correct sampling and align the destination |
| Sprite hops while idle | Per-frame trim and pivot offsets | Restore the shared ground pivot and intentional body motion |
| Everything sparkles | Isolated highlights, dither density, layer speed | Group detail, quiet the background and stabilize the camera |
| Facing unclear | Mirrored hand or asymmetric equipment lost | Author direction-specific silhouettes and check collision alignment |

Sign off [character](../templates/character-brief.md), [asset](../templates/asset-spec-sheet.md) and [animation](../references/07-animation.md) contracts. Record exact devices and captures or label checks as planned. A palette count alone never guarantees cohesion.

## Clean a curve by editing its runs

Build a small working strip at true size. Include a straight railing, the curved hood of the worker, a circular handle at an angle, a flat shadow and a rope crossing the coat. Inspect it over bright water, a middle-value wall and a dark entrance. Magnification helps place pixels. Return to the intended display after every controlled edit. A perfect-looking enlarged staircase can obscure what the player sees at the final scale.

A **run** is a sequence of adjacent pixels along one row or column before a step to the next. For a shallow descending edge, list the horizontal distances traveled before each vertical change. A repeated two-across, one-down rhythm describes a consistent shallow straight line. A curve leaving a horizontal tangent might begin with runs of 6, 4, 3, 2, 2 and 1, then change to vertical runs as it approaches the other tangent. A local 1, 4, 1 interruption creates a short unintended flat or hook. These examples are construction aids. A deliberate corner, bend, taper or irregular natural contour needs its own rhythm.

1. Draw the occupied silhouette first. Identify the point of maximum width and the intended directions at the start and finish. A wheel should keep its axle inside the intended volume. A cloth fold can turn sharply at an attachment and loosen near its free end.
2. Mark the critical extrema and break the outline into segments. Work on one quadrant or bend. Count runs in the dominant axis. Shift an endpoint and regroup its neighbors rather than smoothing every rough pixel separately.
3. Remove accidental doubled thickness around a corner. On a single-pixel diagonal, a filled square on every step can form a heavy bead. Keep a larger cluster if it expresses mass or connects two important areas. Check continuity against the actual background.
4. Mirror temporarily to find an accidental flat, then restore intentional asymmetry. Symmetry can help a mechanical dial. It can make a face or hanging cloth look rigid. Test the tool's inside opening and exterior arc together.
5. Overlay the next drawing. If the curve jumps two pixels only at its crown while the rest moves one, decide whether the volume changed intentionally. Track the head width, wrist and heel across poses. A single point can create a distracting wobble in a repeated idle.

### Pick an outline policy by the background it must survive

| Treatment | Good use | Failure at native scale | Repair |
|---|---|---|---|
| Continuous dark outline | Small actor against varied bright terrain | Character disappears in a dark passage or looks sticker-like | Change the local backing or use a controlled lit edge |
| Colored outline | Object families and material separation | Adjacent ramps merge at equal value | Share a darker boundary tone and reopen the silhouette gap |
| Selective outline | A lit plane turns into shadow | Missing key edge on an unexpected tile | Preserve the functional contour and lose only secondary edges |
| Interior separation only | Large volumes with a quiet exterior | Hand or belt cuts the body into unrelated pieces | Merge connected clusters and let the shape turn through value |
| No explicit line | Mass-based scenery or a calm distant layer | Actor melts into a similar plane | Reserve a backing value or silhouette break in the environment |

Treat inside borders independently. The line between a shirt and trousers can disappear where their shadow masses join. The boundary between the hook and the player's face may be more important than either material seam. One thick outline around every detail consumes usable width on a 24 px body.

## Distinguish deliberate smoothing from accidental banding

**Manual anti-aliasing** uses selected intermediate color and coverage to imply where an edge passes through the grid. Try it when an eye looks too heavy, a large tight curve has a harsh step or a high-contrast diagonal attracts more attention than the action. Begin without it. Add a short taper near an abrupt transition on the inside of the shape. Use a color shared by the neighboring ramp when possible. Longer ledges may justify more transition pixels than short ledges. Stop before the whole contour becomes a fuzzy stripe.

For a convex hood, inspect the abrupt change from a long horizontal run into the falling edge. A small cluster just inside the bend may reduce the perceived notch. For a concave opening under an elbow, smoothing the wrong side can seal the gap. Keep the opening clear through every key pose. A tiny hole of one pixel may need to become two or three pixels rather than receiving a half-tone. Test the opaque silhouette as well as the final palette.

Three frequent problems have different fixes.

- **Banding.** A second ramp step copies the contour at a near-constant offset, with the same stair corners. The repeated edges become a visible block or ladder. Stagger an internal step, reshape the highlighted plane or merge a low-value strip. Adding more equivalent steps compounds it.
- **Pillow shading.** Concentric rings move toward a central light with little relation to the form. Choose a definite light, describe the top and side planes separately, cast a shadow from the brim and place the highlight according to the material. Inspect a neighboring object under the same light.
- **Matte fringe.** A partially transparent edge pre-blended against one background leaves a pale or dark rim elsewhere. Inspect the stored RGB, alpha convention, filtering and atlas gutters. Place an edge on black, white and colored tile patterns. A deliberate outer color for a fixed background does not automatically transfer to a moving sprite.

### Use texture on purpose

A two-color checker at one-pixel frequency can suggest an intermediate tone or a grainy material. Start with two neighboring swatches, then make sample blocks with sparse marks, a regular quarter-coverage pattern, an alternating half-coverage pattern and a solid tone. Use a 4 × 4 test block for which four occupied cells make 25% area and eight make 50%. This counts coverage. It does not predict perceived brightness or an exact average after output filtering.

Place the samples on wet rock, distant fog, quiet UI backing and a moving sleeve. Slide the camera one source pixel at a time and test the real scaled output. The same pattern may suggest roughness on fixed rock and sparkle on a moving sleeve. Keep patterns attached to their intended surface. A screen-locked texture crawling across world objects creates another impression. Use larger irregular clusters to break a repeating wall, then compare against a flat pass with no texture. If the character becomes clearer after removing the pattern, simplify the active plane.

## Maintain a palette through a new state

Make a small palette ledger with swatch index, value role, allowed families, lighting variant and prohibited use. For the sample thirteen swatches, give the shared dark to deepest occlusion, the middle neutral to common hardware and the light neutral to selected highlights. Give the coat and old timber four values each. Reserve two accents for distinct interactions and pair each with a shape. Reuse is valuable when it creates a coherent family. If the coat's light and timber's middle become the same value where the arm must read, rearrange the masses before increasing the palette.

Test a night version. Shift the light and shadow families toward the new environment according to the intended art direction. Preserve the order of functional values across each background. Compare the actual assembled sprite and tiles, because a palette sorted neatly in a chart can fail locally. Do not animate a shared palette entry globally if it makes every unused metal part blink with a warning. Give moving accents a separate role. If the target uses per-sprite palettes or a strict hardware format, check the true constraints and export with a stable index map.

A palette change can also break animation. Make a contact sheet of all frames and mark swatches used by only one drawing. An isolated bright pixel might be a deliberate glint. It might be a slip from a different ramp. Compare the exposure duration. A glint that lasts a whole recovery pose can imply a second successful impact. Remove it and compare behavior.

## Supplemental production practice for motion and delivery

The following exercises extend the available book coverage through independent practice and public tool documentation. They do not attribute cleanup or motion procedures to unavailable chapters.

**Small apparent motion.** A 1 px shift at native resolution moves 4 output pixels at 4×. If a breathing pose only needs a subtle change, preserve the outline and shift a small internal light or shadow cluster toward the new position across two holds. Another option is a deliberate change of edge coverage inside the silhouette. Check the motion over a whole cycle. An alternating single bright pixel can appear to flash rather than move. Keep the feet anchored and allow a larger actual positional change for effort or speech.

**Trim arithmetic.** A 24 × 32 source cell uses pivot (12,30). If the exported rectangle begins at (3,5), the pivot becomes (9,25) in that trimmed frame, measured from its top-left edges. Another frame beginning at (1,2) uses (11,28). Placing both trimmed rectangles at the same top-left position shifts the actor. Reconstruct the original cell using the trim offset, or supply per-frame pivots in the importer's coordinate convention. A bottom-origin importer requires the correct conversion against the trimmed height. Test an asymmetric held prop after mirroring.

**Camera arithmetic.** A controller can move 48 source pixels per second while a 60 Hz simulation advances 0.8 px per tick. Store continuous position. Round the final object-relative-to-camera displacement once under the chosen snapping policy. Rounding 0.8 to one every tick would produce 60 px/s, a 25% speed error. Rounding the character and camera independently can introduce a one-pixel disagreement around opposing rounding thresholds. Compare slow traversal, camera reversal, shake, a parallax layer and an object attached to the hand.

**Export contract.** Preserve named sequences, source frame indices, intended durations, anchors, trim offsets, collider and interaction data, alpha mode, padding, edge extrusion, sampling, color space, import scale and animation events. A sheet of images alone may omit timing and origin. Confirm the behavior of the actual tool using [Aseprite animation](https://www.aseprite.org/docs/animation/), [sprite sheets](https://www.aseprite.org/docs/sprite-sheet/) or [Godot's sprite animation guide](https://docs.godotengine.org/en/stable/tutorials/2d/2d_sprite_animation.html) when relevant. Verify by reimporting the exported asset into a clean test scene.

Finish with two frames showing native and intended display size, one turn, one action with a miss, a tile seam under scrolling and a dark-to-light background transition. Keep the unfiltered native source. A final display capture alone can conceal whether a defect belongs to the drawing, the atlas or the scaling pipeline.

**Tile seam exercise.** Lay a repeated tile beside a rotated corner, a one-way ledge, a transparent trim and a second atlas page. Include a deliberately contrasting neighbor in the atlas. Walk diagonally through the join and change output size. A line that moves with the atlas edge suggests sampling. A line fixed in the collision boundary suggests geometry or grid alignment. A seam visible in the native source belongs in the artwork. Check every explanation against a second join before altering global filtering.

## Sources and limits

Michael Azzi, *Pixel Logic*, available chapters 1–6, especially chs. 1–3 on line work, anti-aliasing, banding and color. Later chapters were unavailable in the working edition. Bacher, *Dream Worlds*, ch. 8, for tonal grouping. Williams, *The Animator's Survival Kit*, sections on timing, spacing and walks. Camera snapping, export policy, grid arithmetic and sample values are independent production guidance.

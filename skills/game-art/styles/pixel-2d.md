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

## Sources and limits

Michael Azzi, *Pixel Logic*, available chapters 1–6, especially chs. 1–3 on line work, anti-aliasing, banding and color. Later chapters were unavailable in the working edition. Bacher, *Dream Worlds*, ch. 8, for tonal grouping. Williams, *The Animator's Survival Kit*, sections on timing, spacing and walks. Camera snapping, export policy, grid arithmetic and sample values are independent production guidance.

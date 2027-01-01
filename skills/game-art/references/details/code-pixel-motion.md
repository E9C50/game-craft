# Pixel art and contact animation drawn in code

Use this route for a code-only scene, character, attack, effect or prompt-to-build handoff. Start with the [pixel grid](../../styles/pixel-2d.md). Get a clear answer from the request about what may be used for visual reference, what may ship, and who will generate any concepts. A text prompt can be the entire current deliverable. When the user is supplying references later, give usable prompts now and leave the dependent implementation for those references.

## Extract rules from a reference

Record the visible anchors. For example, a cap projects one quarter of a head beyond the face, the feet sit on the same contact line, a warm stripe interrupts a dark torso and a low tool leaves a gap under the chin. Identify the stable shapes in two views, an allowable variation and any contradiction. Resolve a perspective or lighting conflict in favor of the agreed gameplay camera. Map those relationships to integer measurements at the native height. Keep a record of what was estimated. A painted three-quarter portrait cannot establish the exact width of a side-view running sprite.

For a code-only brief, design independent shapes and palette ramps. Keep reference pixels, traced masks, automatic image conversions, embedded data URLs and imported textures out of the game. In-memory surfaces built from original drawing instructions are useful caches. Document whether system text is used. Verify the output with no network and with the reference directory absent. Review the source assets and actual draw calls as well as file extensions.

## From clusters to a readable character

1. Define the actor at the gameplay camera. A sample 30 px body can use an 8 px head, 10 px coat and a 12 px standing leg column. Overlap joints inside those bands. Reserve the tool arc outside the body's collision shape. Pick a ground pivot in pixel-edge coordinates and test silhouette in both directions.
2. Draw the far arm and leg, torso planes, pelvis, near leg, head, front arm, fingers and prop in deliberate depth order. Reorder the prop when it crosses the chest. Use hand-authored runs, stepped polygons and integer line spans. Break one outline in the light and keep a narrow dark separator at the hand. A doubled outline at a joint looks like a cut.
3. Key the pelvis, spine inclination, visor, elbows, wrists, free foot and prop tip together. During a planted phase constrain the foot in world space and move the hips over it. During flight give the trailing shoulder and tool a slight delay. A contact bend in the knee, return of weight and overlap of clothing communicate force. Avoid rotating the full silhouette or scaling a flat pose around the torso.
4. Interpolate control points only where needed. Snap once after camera subtraction. Construct the integer clusters again for each held pose, especially near a foreshortened hand. Preserve face orientation and intentional asymmetry on reversal. Cache stable poses by action, key, direction and appearance. Keep transient light and particles in separate passes.
5. Draw a test strip in the actual build. Check the actor without color, at native scale, facing both directions, near a pale opening and a dark column. Inspect the walk at slow and fast speeds for foot drift. Change one row of pixels or one timing hold and repeat at real speed.

## Stage a scene and its effects

Use distant silhouettes, grouped windows, a local landmark, a low-detail combat band and a foreground edge. Seed variations by room and tile so a window never flickers randomly as the camera pans. Place contrast around a navigable edge and keep a quieter value near moving hands. Keep parallax subordinate to the playable surface. Test both travel directions and extreme camera bounds.

Give each cue a shape, a timing rule and a replacement when effects are reduced. For example, a converging pair of corners can mark a threat, the pose and a short solid stroke can mark active contact, and three short outward wedges can mark a successful response. A miss gets a travel arc with no impact spark. Clip bright debris below the next warning, cap active particles and keep an unshaken camera option. A held pose must never grant another damage event just because it is redrawn.

## Time the exchange

Use the [motion checker](../../scripts/motion_audit.py) on the [sample sheet](../../examples/exchange.json) from the game-art directory. This verifies a narrow timing contract for single-window moves. Retain the original project rules when its timing model differs.

```sh
python scripts/motion_audit.py examples/exchange.json
```

The root contains tick_hz, moves and counters. Each move supplies an id, startup, active, recovery, hitstop and poses. Each pose contains a name, duration in simulation ticks and a boolean indicating whether it visually communicates live attack contact. Durations must cover the entire action once. The active window includes startup and ends just before startup plus active. For the sample tap, ticks 5, 6 and 7 are active and tick 8 is safe. A two-tick shared hitstop pauses both move clocks on a successful hit. The miss is 17 ticks and a single hit takes 19 elapsed ticks. Record graphics frames and simulation ticks separately.

Each counter identifies a threat, a reply and the following tick counts. The tool tests an advertised strict punish at first possible contact. Omit counters by giving an empty array when only checking animation data.

| Fields | Clock and interpretation |
|---|---|
| cue, travel | Cue is the earliest readable threat tick from action start. Travel is a fixed delay from the first active tick to first intersection. For a projectile, audit the launch contact pose and the later collision separately. |
| latency, guard_delay, guard_ticks | Latency is the combined modeled display and input delay. An accepted press activates protection after guard_delay for guard_ticks ticks. A successful guard consumes this threat. |
| reply_lock, stun | Both begin on successful guard. The reply starts after the player's lock. Stun marks when the attacker can next act. Assume shared freezes and no additional delay for a buffered reply. |

In the example the sweep contacts on tick 24. Subtract two ticks of latency and one tick of guard delay. The last physical press is tick 21. Six ticks of protection permit presses 16 through 21. Relative to the cue at 3 the last press is 300 ms later. A reply lock of four and a startup of five give a three-tick margin against 12 ticks of stun. Equal arrival is a tie. The checker rejects a tie as a guaranteed punish. Status 0 means a match, 1 reports discrepancies and 2 indicates invalid input.

## Verify what the sheet cannot see

Step the build through the tick before contact, first contact, last live tick and the first recovery tick. Record input, the actual volume intersection, accepted target, hit ID, sound and effect onset. Repeat with a whiff, reversal, interruption, early and late guard, falling target, multiple targets and a held input across pause. Verify that a projectile ceases after a successful guard, or model its later hits explicitly. A positive margin cannot prove reach, a human reaction, visual readability or a successful implementation. Use the [animation guide](../07-animation.md), [effects guide](../08-vfx.md) and [art review](../../checklists/art-review.md) for those checks.

## Sources

Azzi, *Pixel Logic*, available chs. 1–6 on clusters and clean shapes. Williams, *The Animator's Survival Kit*, timing and contact. Swink, *Game Feel*, response and feedback. The tick model, counter example and code workflow are original applications. See [scope and edition notes](../../SOURCES.md).

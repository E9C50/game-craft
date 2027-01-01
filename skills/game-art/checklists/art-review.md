# Art, motion and sound review

Record the build or asset, intended player action, camera, target device, actual output and evidence provided. Mark each applicable check pass, fail or unverified. Without a capture, write a diagnostic plan and distinguish it from a visual finding.

## What the player can read

- [ ] In a small grayscale view, identify the actor, immediate threat or interactable, safe surface and destination in the intended order.
- [ ] Compare silhouette and negative space at rest, anticipation, contact and recovery. Check overlap with another actor, the busiest effect, foreground and HUD.
- [ ] Verify value, palette and functional shapes against the [style bible](../templates/style-bible.md). Color has a second cue. Materials, light direction, support, perspective and scale agree.
- [ ] Walk in, look away, return and reverse. No decorative feature appears to promise a usable action it cannot deliver.

## What the player can do

- [ ] Input acknowledgement, commitment, impact, damage or reward, sound and return to control agree. Test interruption, a miss and a repeated action.
- [ ] Read prompts and captions with largest supported text and long translations. Navigate and back out with every supported input. Focus and selection remain distinct.
- [ ] Check mute, reduced motion and flash, contrast settings and competing sound. Important information remains available. Test the loudest combination, quiet speech, pause and transitions.
- [ ] Recheck changes after import. The actual collision, pivot, visible edges and event timing agree at target size and speed.

## When a body, prop or garment moves

Use the [character acceptance sheet](../templates/character-acceptance.md) for captures and limits.

- [ ] For a [digital human](../references/18-digital-human-performance.md) compare the neutral and acting pose, eyes and lids during a target change, lip closure against a line, hairline, skin under relighting and a second take.
- [ ] Compare scale, floor, landmarks, full reach and grip clearance in the working outfit. Inspect high-risk bends and expression combinations after export.
- [ ] Check bind data, weight sets, retained joints, correctives, pivot and active controller before and after retarget, physical response and restore.
- [ ] Measure support-local contacts through load and release. Split the trace at changes of support. Verify one gameplay outcome on interruption.
- [ ] Compare the skinned fallback, simulated surface, visible garment and collider through the worst turn, bend, teleport and tier transition.
- [ ] Record device time and missing evidence separately from offline measurements. Keep a rollback for the last working outfit, mapping and event track.

- [ ] For reduced influence budgets compare a [posed export](../templates/character-acceptance.md#measure-the-effect-of-pruning) at a hard bend and a held-out action. Record the importer policy and visible result.

## What the build can afford

- [ ] Trace one [material binding](../templates/material-import.md) to the actual shader. Compare [matched rendering variants](../templates/render-choice.md) with the same camera and visual requirements.

- [ ] Keep cold and warm traces separate. Check first overrun, peak and consecutive misses, actual latency and motion artifacts. Use the [shot worksheet](../templates/shot-and-performance.md) if measurements exist.
- [ ] Test the relevant [pixel](../styles/pixel-2d.md), [HD-2D](../styles/hd-2d.md), [low-poly](../styles/low-poly-3d.md) or [high-fidelity](../styles/aaa-3d.md) stress case.
- [ ] Capture representative and worst-case frame time, memory, texture or effect overlap and audio voice pressure where relevant. Mark estimates separately. Confirm the lowest tier retains the key signal.
- [ ] Confirm source and runtime asset, provenance, rights, editable layers, variant policy, dependency and rollback path.

| Priority and timestamp | Observed problem and player consequence | Smallest fix | What to preserve | Retest and evidence |
|---|---|---|---|---|
| | | | | |

Lead with loss of control, unsafe feedback, unreadable warnings and inaccessible flows. Preserve useful style choices when fixing a specific failure.

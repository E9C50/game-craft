---
name: game-art
description: >-
  Direct or critique game visuals and audio, or produce character, environment,
  animation, VFX, UI, lighting and asset specifications. Use for pixel art, HD-2D,
  low-poly and AAA photorealistic 3D, rendering pipelines, PBR, reflections, global illumination,
  atmosphere and volumetric fog, matched frame comparisons, glTF or GLB materials, digital humans, facial acting,
  skin, hair, eyes, gaze, lip sync, human anatomy and topology, rigging, skinning,
  retargeting, physical animation, cloth simulation, garment fit, gameplay readability,
  performance budgets, code-drawn sprites, timing, sound and original game image briefs.
---

# Game Art

Identify the player action, camera, platform and evidence available. Start with what must be understood in play. For a requested deliverable, produce the asset, change or specification at the level the user asked for. A concept, a runtime asset and a measured build require different evidence.

## Pick a mode

| Mode | Trigger | Workflow |
|---|---|---|
| **Direct** | "Define the art style", new project | Research → pillars → mood references → shape/value/color rules → style bible ([template](templates/style-bible.md)) → asset specs for the chosen style track |
| **Brief** | "Design a character/level/prop" | Gameplay role → silhouette and shape language → palette → detail budget → brief ([character](templates/character-brief.md), [environment](templates/environment-brief.md)) |
| **Critique** | "Why does this look cheap/off?" | Run [checklists/art-review.md](checklists/art-review.md): readability → value → color → composition → consistency → technical. Give ranked, concrete fixes. |
| **Light** | “Do we need GI, reflections, volumetric fog and a physical sky?” | [Choose light transport](references/19-light-transport-and-atmosphere.md) by the visible cue. Give the baseline, the first thing to cut and a comparison that could change the decision. |
| **Export** | “Wet paint looks wrong”, swapped maps or a seam after import | [Inspect material bindings](templates/material-import.md) with [material_audit.py](scripts/material_audit.py). Check UV sets, data sampling, channel layout and the actual imported result. |
| **Compare** | Keep a costly effect or protect frame rate | [Run matched feature trials](templates/render-choice.md) with [render_compare.py](scripts/render_compare.py). Preserve the required visual cue and report missing evidence. |
| **Realism** | AAA production, renderer choice, expensive scene, flicker in motion | Choose a [rendering path](references/17-rendering-pipeline-and-performance.md), test one difficult shot and require a lower-cost path with the same gameplay information. |
| **Digital human** | “Make this person feel alive”, waxy skin, vacant eyes, dialogue drift | Use [digital human performance](references/18-digital-human-performance.md) for the shot, identity, materials, facial system, motion transfer and selective dynamics. Verify an acting beat at two distances. |
| **Character** | A realistic person, bad deformation, slipping contact, ragdoll or cloth issue | Identify the first failing representation using the [character sheet](templates/character-acceptance.md). Inspect the supplied export or measured probes if available and retest one other pose. |
| **Sound** | Audio direction, sound systems or an unreadable cue | [Audio](references/13-audio.md) and [animation](references/07-animation.md) → cue and mix sheet → check mute, overlap, accessibility and interruption |
| **Spec** | "What sizes/polycounts/textures?" | Use the style track file and [templates/asset-spec-sheet.md](templates/asset-spec-sheet.md) |
| **Code** | Code-only artwork, pose timing or supplied reference | [Procedural pixel art and motion](references/details/code-pixel-motion.md) → silhouette and pose data → [motion checker](scripts/motion_audit.py) → in-build contact test |
| **Generate** | "Make concept images / prompts" | Translate the style bible into prompts with [templates/image-gen-prompt-guide.md](templates/image-gen-prompt-guide.md); inspect the output at intended size |

## Style tracks

| Track | File |
|---|---|
| Pixel 2D | [styles/pixel-2d.md](styles/pixel-2d.md) |
| HD-2D (pixel sprites in lit 3D dioramas) | [styles/hd-2d.md](styles/hd-2d.md) |
| Low-poly 3D | [styles/low-poly-3d.md](styles/low-poly-3d.md) |
| AAA-quality realistic 3D | [Production and review](styles/aaa-3d.md) from calibrated reference and modular kits through a measured device pass |

## Knowledge modules

| # | Module | Read when |
|---|---|---|
| 01 | [Visual fundamentals](references/01-visual-fundamentals.md) | Shape, form, value, color, light, perspective, visual structure |
| 02 | [Composition and eye flow](references/02-composition-and-eye-flow.md) | Framing, value grouping, leading the eye, emotional shape language |
| 03 | [Art direction and style bible](references/03-art-direction-and-style-bible.md) | Establishing and keeping a coherent style |
| 04 | [Gameplay readability](references/04-gameplay-readability.md) | Silhouettes, value hierarchy, color coding, foreground/background separation |
| 05 | [Character design](references/05-character-design.md) | Shape language, proportion, costume, palette, expression, model sheets |
| 06 | [Environment design](references/06-environment-design.md) | Worldbuilding, believable invention, landmarks, modular kits, environmental storytelling |
| 07 | [Animation](references/07-animation.md) | 12 principles, timing and spacing, game-specific animation constraints |
| 08 | [VFX](references/08-vfx.md) | Elemental effects, impact feedback, sprite and particle effects |
| 09 | [UI art](references/09-ui-art.md) | HUD, icons, typography, diegetic UI, hierarchy |
| 10 | [Lighting and mood](references/10-lighting-and-mood.md) | Color temperature, time of day, guiding light, color scripts |
| 11 | [3D modeling and asset pipeline](references/11-3d-modeling-and-asset-pipeline.md) | Topology, UVs, high-to-low poly, baking, rigging, export |
| 12 | [Materials, PBR and tech art](references/12-materials-pbr-and-tech-art.md) | PBR rules, shaders, LODs, performance budgets |
| 13 | [Audio](references/13-audio.md) | Sound design direction, music systems, implementation specs |
| 14 | [Human modeling and anatomy](references/14-character-modeling-and-anatomy.md) | Body proportions, landmarks, hands, face, sculpt, topology and outfit variants |
| 15 | [Rigging, skinning and physical animation](references/15-rigging-skinning-and-physics-animation.md) | Bind errors, IK, contact, retargeting, ragdolls, recovery and soft tissue |
| 16 | [Garment modeling and cloth](references/16-garment-modeling-and-cloth-simulation.md) | Pattern fit, simulation mesh, collisions, cloth materials, penetration and fallback |
| 17 | [Rendering pipeline and performance](references/17-rendering-pipeline-and-performance.md) | Real-time versus offline, pipeline decisions, frame passes, reconstruction and device traces |
| 18 | [Digital human performance](references/18-digital-human-performance.md) | Lifelike skin, eyes, facial rig, expression combinations, hair, capture, speech and soft tissue |
| 19 | [Light transport and atmosphere](references/19-light-transport-and-atmosphere.md) | Diffuse and specular response, environment reflections, indirect light, scattering, fog, contact and trade-offs |

## Pick the first character check

- For a frame spike, wandering eyes, open lids or lip drift, use [shot_audit.py](scripts/shot_audit.py) with the [shot worksheet](templates/shot-and-performance.md). Distinguish exported samples from visual review and hardware tests.
- For a bad silhouette in a still, compare the lens, landmarks and garment envelope before editing the rig. For a broken bend, compare the source and imported pose. Use [skin_audit.py](scripts/skin_audit.py) on compatible glTF or GLB skin data. For influence reduction, use [skin_motion.py](scripts/skin_motion.py) to locate the first sampled displacement and peak in a compatible clip.
- For sliding, clipping or delayed motion, check [contact, grip, reach, clearance, strain and settling](scripts/deformation_audit.py). The [input and interpretation guide](templates/character-acceptance.md) covers the three character checks. They cannot establish a visual or performance pass from missing evidence.
- For a disputed interaction, give control and event ownership to the game's rule. Trace the visible marker and gameplay event on the same clock through interruption and the cheapest supported tier.

## Work at the scale of the request

- Preserve the current art direction and supplied assets where appropriate. When choosing a new style, offer a reason grounded in the fantasy, camera and team capacity. State which targets are assumptions.
- For motion, inspect the action in real time, then verify its event timing, contacts and cancellation. For audio, deliver a cue map with trigger, priority, interruption, mix behavior and a visual or haptic alternative. Check rights and actual playback before making claims about delivery.
- Specify the relevant units and performance budget. Use [projection, integer scale, texture memory and contrast calculations](scripts/art_budget.py) as documented in the [asset sheet](templates/asset-spec-sheet.md). Estimates require confirmation on target hardware.
- Run the [art review](checklists/art-review.md) against actual output where available. If a capture or test is missing, mark the recommendation provisional. Check [current official docs](../game-director/engine/engine-protocol.md) for import or rendering details.
- Keep timing, visibility and collision aligned with [game design](../game-design/SKILL.md). Use original designs and observe the user’s source constraints.

Read only the relevant files. Answer in the user’s language. Lead with what the user can inspect, explain technical terms on first use and state any consequential assumption or unverified result. [Sources and coverage](SOURCES.md).

---
name: game-art
description: >-
  Art director and senior artist knowledge for games. Use this skill for art direction
  and style bibles, visual fundamentals (value, color, light, perspective, composition),
  gameplay readability, character design, environment and world design, animation,
  VFX, UI art, lighting and mood, 3D modeling and asset pipelines, PBR materials and
  technical art, audio direction, art critique, asset specifications, and image-generation
  prompts. Covers four production styles: pixel 2D, HD-2D (pixel sprites in 3D
  dioramas), low-poly 3D, and AAA-quality 3D.
---

# Game Art

Distilled from canonical art, animation, film-design and real-time rendering books (see
[SOURCES.md](SOURCES.md)). Principle: **game art serves play first.** It must read
instantly, support the fantasy, and stay inside the production budget.

## Pick a mode

| Mode | Trigger | Workflow |
|---|---|---|
| **Direct** | "Define the art style", new project | Research → pillars → mood references → shape/value/color rules → style bible ([template](templates/style-bible.md)) → asset specs for the chosen style track |
| **Brief** | "Design a character/level/prop" | Gameplay role → silhouette and shape language → palette → detail budget → brief ([character](templates/character-brief.md), [environment](templates/environment-brief.md)) |
| **Critique** | "Why does this look cheap/off?" | Run [checklists/art-review.md](checklists/art-review.md): readability → value → color → composition → consistency → technical. Give ranked, concrete fixes. |
| **Spec** | "What sizes/polycounts/textures?" | Use the style track file and [templates/asset-spec-sheet.md](templates/asset-spec-sheet.md) |
| **Generate** | "Make concept images / prompts" | Translate the style bible into prompts with [templates/image-gen-prompt-guide.md](templates/image-gen-prompt-guide.md); generate originals only |

## Style tracks

| Track | File |
|---|---|
| Pixel 2D | [styles/pixel-2d.md](styles/pixel-2d.md) |
| HD-2D (pixel sprites in lit 3D dioramas) | [styles/hd-2d.md](styles/hd-2d.md) |
| Low-poly 3D | [styles/low-poly-3d.md](styles/low-poly-3d.md) |
| AAA-quality 3D | [styles/aaa-3d.md](styles/aaa-3d.md) |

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

## Working rules

- Readability beats detail. Check every asset at real gameplay camera distance and size.
- Decide value structure before color, and color before detail.
- One style bible per project; every asset is reviewed against it.
- Always state the technical budget (resolution, palette, polycount, texture size, draw calls) of the chosen track.
- Engine-specific setup (import settings, render pipelines, post-processing) must be checked against the latest official engine docs via `game-director`'s engine protocol.
- Create original characters, worlds and designs. Reference existing games only for principles.

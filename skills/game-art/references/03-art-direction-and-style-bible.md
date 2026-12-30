# Art Direction and Style Bible

[Frameworks](#frameworks) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Estimates](#numbers-and-rules-of-thumb-heuristics) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

This module helps the agent act as art director: turn the game's pillars into a small set of visual pillars, research and explore cheaply, converge on one style, write it down as rules that other artists (human, outsourced, or AI-assisted) can follow, plan how the look changes across the game (contrast-and-affinity, color script), pick a production style the budget can carry, and prove all of it in a vertical slice. Deliverables: visual pillars + "NOT" list, reference board, exploration sheets, style bible ([template](../templates/style-bible.md)), color script, production-style decision, and image-generation prompt blocks ([template](../templates/image-gen-prompt-guide.md)). All designs must be original. Other games, films and artworks are studied for principles only, never copied.

## Key ideas

1. **Style serves play and story, not the artists' portfolios.** Every visual rule should trace back to a game pillar, the target audience, the budget or team skill (Bacher Ch.0, Ch.5). If a pretty choice hurts readability or emotional reads, it's the wrong choice.
2. **Diverge cheaply, then converge hard.** Make lots of small, fast, low-finish options, then cut down to one visual handwriting used by everyone (Bacher Ch.5, Ch.12; Gurney IR Ch.3).
3. **Value first, then color, then detail.** Pick the value structure before hue. Color laid over unplanned values turns to mid-tone mud (Bacher Ch.8, Ch.14; Block Ch.5; Gurney IR Ch.11).
4. **Hold most things constant and vary only a few.** Lock 2–4 visual constants for the whole game (the style) and pick 2–5 levers that change with the intensity curve (Block Ch.9–10).
5. **Contrast raises intensity. Affinity calms.** Plan this at three scales: within a frame, between neighboring moments, and between levels or chapters. Save the strongest contrast for climaxes (Block Ch.2; Bacher Ch.10).
6. **No level's color stands alone.** A color script gives each chapter its own color family, and the shift between chapters is where the emotion lands (Bacher Ch.14; Gurney C&L Ch.7).
7. **Restraint is a style decision and a budget decision.** Put detail only where the story or gameplay needs it. After asking what goes in, ask what can come out (Bacher Ch.11; Block Ch.10).
8. **Only approve targets the pipeline can build.** A concept made with tricks the shipping shaders or sprite pipeline can't reproduce is a false promise (Bacher Ch.11, Ch.16).
9. **The bible is alive and backed by real assets.** Pair written rules with in-engine "golden assets," and review in the running build, not only on stills (Bacher Ch.0, Ch.16).
10. **Teach meaning instead of leaning on clichés.** Any color, shape or line can mean whatever the game teaches early. Stock symbols like "red = danger" work but look derivative (Block Ch.1, Ch.9).
11. **A private, varied reference library beats top image-search results,** because everyone else draws from those same images (Gurney IR Ch.9; Bacher Ch.1).
12. **Originality is required.** Mix several unrelated real-world traditions into something new. Never name a living artist's style or an existing IP as the target (Bacher Ch.4, Ch.11; industry practice).

## Frameworks

### 1. Art-direction governance funnel (Bacher Ch.0, Ch.3)
Open exploration happens first. Rule-bound execution comes after a look-lock, and you don't reopen it lightly.

| Gate | Exit criteria | Owner sign-off |
|---|---|---|
| G1 Visual pillars | 3–5 visual pillars + explicit NOT list; production style chosen; budget/platform/readability constraints stated | Creative lead + boss |
| G2 Look-lock | 5–10 key images showing characters inside representative locations at calm / tense / climax beats; tech art confirms it can be built | AD + tech art + boss |
| G3 Vertical slice | Playable slice at near-final quality proves the look and gives a cost-per-asset estimate | Whole team + boss |
| G4 Production | Living bible, golden assets, review cadence running | AD |
| G5 Polish/packaging | End-to-end playthrough checked against the color/intensity curve; store and key art directed under the same bible | AD |

- **How to use it:** don't spend heavily on assets before G2. Changes after G3 need a written reason and a bible update.
- **Failure case.** An unresolved direction or a late override causes repeated rework. Bacher describes the limits of informal direction as a department grows. In a game, test the look on one playable slice and a reusable kit before asking a full team to match it.

### 2. Pillar → visual pillar translation
Each game pillar becomes a statement about how things look, set on a handful of "dials." Bacher's genre matrix sets five coordinated dials: lighting contrast, palette, lens/angle, pacing, abstraction vs. realism (Bacher Ch.3, Ch.8). Block's seven components are the full list of what you can control: space, line, shape, tone, color, movement, rhythm (Block Ch.1). Anything you don't control still communicates, usually against your intent.

| Game pillar (example) | Visual pillar | Dials it sets |
|---|---|---|
| "Lonely survival" | "Small figure, vast indifferent world" | Deep space, wide lens feel, low saturation, horizontals, sparse detail |
| "Snappy tactical clarity" | "Every unit reads in one glance" | Flat/limited space, high value contrast on units, muted ground, simple silhouettes |
| "Slapstick chaos" | "Bouncy, fresh, loud on impact" | Round shapes, fresh daylight hues, even lighting, contrast spikes only on hits |

A visual pillar has to be testable: someone can look at a screenshot and say pass or fail. "Beautiful" doesn't qualify. "Hero always the brightest value in the frame" does.

### 3. Style axes (from Block's components + Bacher's bible disciplines)
These are the axes a style definition has to pin down. Fill every row in the bible.

| Axis | Decide | Grounding |
|---|---|---|
| Shape language | Dominant base shape per faction/zone (circle → calm/soft, square → stable/ordered, triangle → aggressive). Bias for curves vs. straights | Block Ch.4 (conventions are breakable); Bacher Ch.11 |
| Proportion | Head-to-body ratio, scale exaggeration, how far it's pushed from real | Bacher Ch.3, Ch.15. Too much stylization kills facial acting |
| Value structure | Number of value steps; figure-ground polarity (light-on-dark or dark-on-light); which layer owns the darks | Bacher Ch.8 (5-step); Block Ch.5 |
| Palette rules | Gamut mask per chapter, one full-chroma anchor + muted supports, neutrals as staging, cast palette tiers | Gurney C&L Ch.4, Ch.5, Ch.7; Bacher Ch.14 |
| Detail density | Where detail goes: focal/foreground only, washed backgrounds, minimum stroke or texel size | Bacher Ch.1, Ch.11 (smallest-brush floor) |
| Edge quality | Hard vs. lost edges; outline yes/no and weight; soft transitions on hair and organic forms | Gurney IR Ch.11; Gurney C&L Ch.9; Block Ch.4 (subtle line variation gets lost in motion) |
| Texture treatment | Texture as tone and material, not noise. Painterly vs. photographic vs. flat | Bacher Ch.11, Ch.16 |
| Lighting style | Key-to-fill ratio, light direction logic, fog/haze use, stylized vs. physical | Bacher Ch.1; Block Ch.5–6; see [10](10-lighting-and-mood.md) |
| Space type | Deep / flat / limited (2–3 planes) / ambiguous, per mode or zone | Block Ch.3 |
| Wear and age | Pristine vs. lived-in: which places get wear, retrofits, clutter | Gurney IR Ch.9 |

### 4. Constants, progressions, contrast-and-affinity (Block Ch.9–10)
- **Graph story or difficulty conflict from 0 to 100** across levels. Under it, plot each visual lever in one of three modes:
  - **Constant:** fixed everywhere. This is the style and the brand. Write it in the bible as a rule, no graph needed.
  - **Progression:** ramps steadily with the conflict (for example, saturation or diagonal count rises toward the finale).
  - **Contrast & affinity:** targeted spikes such as a twist chapter or a boss arena. Breathers go back to affinity.
- **Where it fails:** too many shifting levers swamp the crew and flatten the peaks. Constant maximum contrast tires players out and leaves the climax with nowhere to go (Block Ch.9–10; Bacher Ch.10).

### 5. Color mood curve and color chapters (Bacher Ch.9, Ch.14; Gurney C&L Ch.7; Gurney IR Ch.3)
- Group levels into **color chapters** (location, season, time, weather). Each gets its own color family. Gurney describes this as a **gamut mask**, a shape drawn on the color wheel that excludes everything outside it (Gurney C&L Ch.7).
- **Transitions:** a smooth blend for continuity, a hard cut to opposing hue or temperature for a twist or entering a new world (Bacher Ch.14). Change the mask's **position** and its **width** (tight moonlit near-mono vs. wide festival gamut) (Gurney C&L Ch.7).
- Hold back climax saturation. Pretty standalone coloring that peaks early flattens the arc (Bacher Ch.14).
- Specify colors with hue/brightness/saturation (HBS) values and swatches, not words like "sand" or "pastel" (Block Ch.6).
- **Cultural context.** Treat a warm/cool association as a hypothesis. Block's discussion of learned meaning (ch. 9) suggests a practical test. Teach the cue through one low-risk interaction, then see if players recognize its role with the hue removed.

### 6. Single handwriting vs. cross-pollination (Bacher Ch.5, Ch.11, Ch.12)
- **Discovery:** cast a wide net, bring in guest specialists, and force mashups of two traditions (Bacher's examples: Arctic abstraction + Balinese silk; Chinese comics + Barbizon washes).
- **Production:** run everything through one design grammar. Unfiltered guest styles and late lead swaps break cohesion.
- **Consistency across teams.** A large production needs shared rules. A small production may revolve around one artist's voice. In either case, capture the decisions in an annotated example so a second artist can make a matching asset without verbal guidance.

## How to do it

### Step 1: Visual pillars and constraints (deliverable: pillar sheet)
1. Gather the inputs: core fantasy, core loop, camera and view distance, platforms and performance budget, audience, team size and skill, schedule, story beginning **and** ending (Bacher Ch.0, Ch.2). If the hero or the ending is still undecided, hold off on heavy asset spending.
2. Write a **one-line visual contract** (for example, "storybook warmth that turns sinister by night"). Check it lines up across light, palette, camera, detail and pacing (Bacher Ch.3).
3. Turn each game pillar into one visual pillar (Framework 2). Write 3–5 of them.
4. Write a **NOT list** of 5–10 things the game must not look like (for example, "no photoreal skin," "no neon outside the magic zone," "no grimdark desaturation in hub areas").
5. State a **readability contract**: the player, threats, interactables and UI must win the value hierarchy (see [04](04-gameplay-readability.md)).

Deliverable format:
```
Visual contract: <one line>
| Game pillar | Visual pillar (testable) | Pass/fail test |

NOT list: ...
Constraints: camera/distance, platform, budget tier, team, schedule
```

### Step 2: Research and reference gathering (deliverable: tagged reference board)
1. **Separate subject truth from style craft** (Bacher Ch.1, Ch.11). Subject truth covers ecology, architecture, costume, anatomy and how machines work. Style craft covers palette, stroke, shape and mood.
2. **Look beyond games:** documentaries, museum and history sources, fashion, industrial design, film, nature photography, and your own photos or sketches from real places (Bacher Ch.1, Ch.13; Gurney IR Ch.10). Competitor games are for benchmarking scope and readability, not for borrowing a look.
3. **Tag on two axes:** by object (vehicles, poses, plants) and by phenomenon (lighting conditions, atmosphere, color schemes) (Gurney IR Ch.9). Flip food or interior photos upside down to read them purely as color schemes (Gurney IR Ch.9).
4. **Keep the world coherent:** creatures, plants and architecture in a biome should plausibly belong together. Ask experts about the secondary details, not just the headline features (Gurney IR Ch.6, Ch.9).
5. **Invent only the new part.** Sky, dirt, water and light behave as they do in reality. Leave them real so the invented part looks believable (Gurney IR Ch.9, Ch.10).
6. **Study master sequences for principles:** thumbnail a strong film sequence frame by frame in its aspect ratio, draw the floor plan with light arrows, and note why each choice was made (Bacher Ch.1). Record principles, not images to copy.
7. **Originality gate:** no single source should be recognizable in the final style. If a reviewer can name the game or artist it came from, rework it.

### Step 3: Visual-development exploration (deliverable: exploration sheets + selection notes)
1. **Work small and in grayscale first.** Use thumbnails smaller than a business card, 8–10 to a sheet, about 10 minutes each at most (Gurney IR Ch.3). Hold off on color and time of day.
2. **Make a lot of them.** Gurney cites Howard Pyle's rule of about 50 thumbnails per illustration, even when the first seems good (Gurney IR Ch.3). Bacher's 4-day team jam produced around 1,000 drawings (Bacher Ch.15). Run short cross-discipline jams rather than isolated solo concepting (Bacher Ch.7, Ch.16).
3. **Force mashups:** each exploration pairs two unrelated traditions, eras or materials (Bacher Ch.4, Ch.11). Gurney's hybrid method transplants specific parts from two sources (Gurney IR Ch.7).
4. **Color sketches:** postage-stamp color roughs with an oversized brush, no detail allowed (Gurney IR Ch.3). Test 3–4 moods for the same composition (Gurney IR Ch.4).
5. **For 3D:** block out simple gray massing models and light them from several directions before locking (Gurney IR Ch.8). This is the game equivalent of Gurney's maquettes.
6. **Converge:** score each option against the visual pillars, readability at gameplay distance, buildability, and cost. Cut anything off-pillar. Merge the survivors into one handwriting.
7. **Key images:** paint or render 5–10 key moments with characters **inside** their environments at calm, tense and climax beats (Bacher Ch.4, Ch.11). Prefer clear, commercially readable images over obscure gallery art (Bacher Ch.11, Ch.16).
8. **Next-day check:** look at each image again the next day with fresh eyes, and stop endless tweaking and filter stacking (Bacher Ch.16).

### Step 4: Define the style (deliverable: style bible v1)
Fill in [templates/style-bible.md](../templates/style-bible.md). Minimum content:
1. Visual contract, pillars, NOT list.
2. The style axes table (Framework 3) with a do/don't image pair for each axis.
3. **Value rules:** number of value steps (Bacher uses 5: black, three grays, white, assigned to foreground/mid-grounds/background/actors before hue). Polarity per mode. Calm zones squeezed into about 1/3 of the gray scale (Bacher Ch.8; Block Ch.5).
4. **Palette rules:** a gamut mask per chapter. One full-chroma anchor and two lower-chroma supports. Mix neutrals from complements, not straight black and white. Ramps of 4–5 steps per main hue, which double as pixel ramps or toon bands (Gurney C&L Ch.4, Ch.5, Ch.7).
5. **Cast palette tiers:** player, allies, enemies, bosses, comic NPCs, interactables. Test each tier against **every** chapter palette, because levels rarely get built in story order (Bacher Ch.9, Ch.14). Bacher's convention (villains high contrast with black plus red/purple, heroes muted, comic relief in fresh pure hues) is a starting point, not a law (Bacher Ch.14).
6. **Known color traps:** saturated yellow pulls the eye hardest, so keep it off backgrounds (Block Ch.6). Bright green looks loud, so mix and vary it (Gurney C&L Ch.4). Each hue hits peak chroma at a different value: yellow light, red mid, blue dark (Gurney C&L Ch.4). Emissives use a pale core with a saturated halo (Gurney C&L Ch.4). At night, darken reds more than greens (Gurney C&L Ch.8).
7. **Discipline sections:** environment/layout, characters, materials and shaders, lighting and post, VFX and UI, camera (Bacher Ch.0). Each section is a short list of rules plus links to golden assets.
8. **Callouts ("do not" sheet):** real failed examples marked up with what's wrong and the fix.

### Step 5: Plan contrast and affinity across the game (deliverable: intensity matrix + color script)
1. List levels or zones and tag each as exposition, conflict, climax or resolution. Plot difficulty/conflict from 0 to 100 and include deliberate valleys (safe rooms, vistas) (Block Ch.9).
2. Choose the constants (2–4) and the active levers (2–5) (Block Ch.9).
3. Fill in the matrix. Columns are levels, rows are the levers. Example (Block Ch.9 pattern; values are illustrative):

| Lever | L1 onboarding | L2 rising | L3 twist | L4 escalation | L5 finale | Epilogue |
|---|---|---|---|---|---|---|
| Conflict (0–100) | 10–25 | 35–50 | dip, then 70 | 70–85 | 95–100 | 0–10 |
| Line/shape | horizontals, circles | H/V, squares | diagonals on threats | diagonals, triangles | opposing diagonals | horizontals |
| Tone | upper third, clear | mid range | low third, hidden subjects | high contrast | max contrast | upper third |
| Color | cool, low saturation | cool + neutral | warm complement spike | warm/cool clash | peak complement contrast | warm, low saturation |

4. **Color script:** a strip of small, semi-abstract color thumbnails, one or more per level or cinematic, in the real aspect ratios (16:9 plus ultrawide or mobile crops if those platforms ship). Add an abstract swatch bar under the strip (Bacher Ch.8, Ch.9, Ch.14; Gurney C&L Ch.7). Mark every transition as a blend or a cut.
5. **Visual exposition:** use Level 1 to teach the game's custom meanings (for example, a particular hue means hazard) (Block Ch.9).
6. Hand lighting execution to [10-lighting-and-mood.md](10-lighting-and-mood.md) and pacing to level design.

### Step 6: Pick the production style for the budget (deliverable: style-track decision)
Rule: **choose the cheapest fidelity that fully delivers the fantasy and the readability.** Bacher's slice test is whether it "looks expensive, cheap to produce" (Bacher Ch.0, Ch.16). Content volume × per-asset cost × animation count matters more than polygon count. The table below is industry practice, not from the source books.

| Style track | Strengths | Main cost drivers | Typical team fit | Key risks | Pick when |
|---|---|---|---|---|---|
| [Pixel 2D](../styles/pixel-2d.md) | Strong identity at low cost; palette discipline comes built in; readable | Animation frames per character/direction; hand-placed tiles | Solo to small | Muddy at small sizes; inconsistent pixel density; directions multiply frames | Readability-first genres, limited budget, nostalgia isn't the only selling point |
| [HD-2D](../styles/hd-2d.md) | Sprite charm with lit depth; strong screenshot appeal | Tech art (lighting, post, depth of field), 3D diorama sets, sprite frames | Small to mid with a tech artist | Post effects (bloom, DoF) wash out readability; scale mismatch between sprites and set | RPG, tactics and exploration where mood matters and the camera is controlled |
| [Low-poly 3D](../styles/low-poly-3d.md) | Fast assets; free camera; palette and lighting carry the mood | Shape design, palette or gradient textures, lighting setup | Small to mid | Looks generic or like store assets without a strong shape language and color script | 3D traversal, sims and party games on modest budgets or broad platforms |
| [AAA 3D](../styles/aaa-3d.md) | Material realism, density, cinematic range | Huge content volume, PBR materials, scanning, mocap, outsourcing management | Large, multi-vendor | Cohesion breaks across many hands; loses identity; cost overruns | Funding and team exist and the fantasy needs realism |

Decision checks: (a) Can the team build a golden asset in this style **now**? (b) Does the camera distance support the detail you're paying for? (c) Does the style hold up in motion and in a static store screenshot? (d) Can outsourcers or AI tools reproduce it from the written bible?

### Step 7: Vertical slice as the style proof (deliverable: slice + cost report)
- The slice is a short, polished, playable section that proves final feel and supports a cost estimate (Chandler Ch.4). Rogers puts it at about 80% of final quality (Rogers Level 17).
- It should include: one complete zone with a calm beat and a tense beat, the hero and one enemy tier, one interactable, the HUD, final lighting/post, and at least one color-chapter transition if possible.
- Build it with the real pipeline: shipping shaders, real brushes or palettes, real import settings (Bacher Ch.11, Ch.16; Schreier Ch.1).
- **Judge it at gameplay distance and frame rate, in motion** (Bacher Ch.16). Also run a grayscale playthrough with sound off (Block Ch.10).
- Output a **cost-per-asset log**: hours per prop, character, tile set and animation. Multiply up to the full content list and cut scope or simplify the style **before** production.
- Freeze the slice assets as golden assets and link them from the bible.

### Step 8: Keep it consistent during production
- **One living bible** as a wiki or board, versioned, with a changelog. Each rule links to a golden asset.
- **Onboarding before scaling:** shared brush packs, master materials, LUTs, palettes and presets. Bacher suggests a 2–6 week calibration before adding headcount (Bacher Ch.0, Ch.11, Ch.16). New artists start with a test piece.
- **Paint-overs:** the AD paints corrections directly over screenshots or work in progress. That's faster and clearer than written notes.
- **Review gates in the build** (Bacher's "Sweatbox" step): rough staging, values and light first. Lock assets and camera *before* set dressing and custom animation (Bacher Ch.2, Ch.16).
- **Standard review passes:** grayscale/squint pass, gameplay-distance pass, palette-mask pass (pull out off-palette props), cast-tier-vs-chapter pass, Albers pass (small UI or hero colors on large backgrounds, complement vibration) (Block Ch.5–6). Full checklist: [checklists/art-review.md](../checklists/art-review.md).
- **Late story changes:** check earlier zones for continuity (Bacher's "magic sword" trap, Ch.2).
- **Archive the masters:** source files, brushes, shaders and lighting presets. Never overwrite them (Bacher Ch.18).

### Step 9: Working with outsourcers
1. Finish pre-production and the bible before contacting vendors (Hill-Whittall Ch.1).
2. Keep layout, hero assets and anything still changing in-house. Outsource modular, well-specified sets that can be swapped in over proxies (Keith Ch.10).
3. Send a **reference kit**: bible, golden assets, asset spec sheet ([template](../templates/asset-spec-sheet.md)), callout sheet, palette files, scale references.
4. Run a **small pilot batch** first to debug feedback and pipeline. Name one point of contact on each side. Ask for frequent drops (Chandler Ch.13).
5. Give feedback as paint-overs plus rule references ("violates palette rule P3"), not taste.
6. Contracts: exact deliverable specs, fixed fee by milestone, full written IP assignment, termination clause (Hill-Whittall Ch.1). Hands-off management and late feedback make vendors stall (Chandler Ch.13).

### Step 10: AI image generation in a style-consistent, original way
- **Use it for:** fast exploration, mood variations, color-script roughs, reference for lighting setups. Treat outputs as concept roughs that a human reviews, paints over or rebuilds, not as final assets by default (industry practice).
- **Build prompts from the bible.** Use the reusable blocks in [image-gen-prompt-guide.md](../templates/image-gen-prompt-guide.md) (subject / style / composition / lighting / palette / negative). Describe the style with your own axis words (shape language, value polarity, palette mask, edge quality), **never** with names of living artists, studios' signature looks, or existing franchises or characters.
- **Review each output against the bible** the same way as human work: grayscale, palette, cast tier, NOT list, originality ("could a reviewer name the source?").
- **Policy hygiene:** check the tool's license terms, the team's or publisher's AI policy, and current storefront disclosure rules before anything generated ships (industry practice; look these up live, since they change).
- Generated images inherit the homogenization problem Gurney describes with web references (Gurney IR Ch.9). Push them with your mashup pairings and your own reference photos.

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Assets from different artists don't look like one game | No written handwriting; guest styles unfiltered; no golden assets (Bacher Ch.0, Ch.12) | Write the axes table, add golden assets and callouts, paint over the outliers |
| Looks muddy or flat | Color chosen before value; mid-value "mumbling" (Bacher Ch.8; Gurney IR Ch.11) | 2-value and 5-value studies; reassign polarity; regrade |
| Climax feels no stronger than Level 2 | Contrast maxed early, or affinity crept into the arena (Block Ch.2, Ch.9) | Calm down the early levels; save complement and diagonal peaks for the finale |
| Looks generic or like store assets | Style made only from rival games or default presets (Bacher Ch.2) | Go back to non-game references and two-tradition mashups; strengthen shape language |
| Concept loved, in-engine version disappoints | Concept used tricks the pipeline can't reproduce (Bacher Ch.11, Ch.16) | Tech art checks feasibility before look-lock; repaint concepts with shipping constraints |
| Busy, cluttered screens; players miss objectives | Detail creep; no detail gradient; bright or saturated non-subjects (Bacher Ch.11; Block Ch.5–6) | Visual-economy pass (delete 3 things); wash out backgrounds; keep the brightest value on the subject |
| Zones built out of order clash in palette | No color script or cast-tier test (Bacher Ch.14) | Build the color script; test every cast tier against every chapter |
| Too much saturation, looks garish | Unrestricted palette (Gurney C&L Ch.4, Ch.7) | Gamut mask per chapter; one anchor hue, muted supports, neutral staging |
| Great in motion, sparse in screenshots | Minimalism without focal texture anchors | Add focal detail clusters; compose marketing shots on purpose |
| Outsourced batch off-style | Missing reference kit or late feedback (Chandler Ch.13) | Pilot batch, callout sheet, paint-over feedback within days |
| AI images look like a famous game | Prompts lean on IP or artist names; no bible vocabulary | Rewrite with axis vocabulary and negatives; check originality; rebuild by hand |
| Style keeps drifting mid-production | Direction reopened; endless tweaking (Bacher Ch.0, Ch.16) | Bible change control after G3; next-day stop check |

## Checklist

- [ ] One-line visual contract agreed and consistent across light, palette, camera, detail and pacing (Bacher Ch.3)
- [ ] 3–5 testable visual pillars, each traced to a game pillar; NOT list written
- [ ] Reference board tagged by object and phenomenon; mostly non-game sources; no single source recognizable
- [ ] Exploration done small and in grayscale first; at least two-tradition mashups tried
- [ ] Key images show characters inside environments at calm, tense and climax beats
- [ ] Tech art confirmed the look can be built in the shipping pipeline
- [ ] Every style axis filled in (shape, proportion, value, palette, detail, edges, texture, lighting, space, wear)
- [ ] Reads in grayscale with the planned number of value steps; figure-ground polarity explicit
- [ ] Gamut mask per chapter; colors specified as swatches and HBS values, not words
- [ ] Cast palette tiers tested against every chapter
- [ ] Constants (2–4) and levers (2–5) listed; intensity matrix and color script exist; climax headroom kept
- [ ] Production style chosen with the decision checks; cost-per-asset measured in the slice
- [ ] Slice judged at gameplay distance, in motion, in grayscale, with sound off
- [ ] Living bible versioned with golden assets, callout sheet and changelog
- [ ] Outsourcer kit ready; pilot batch planned
- [ ] AI prompts use bible vocabulary only; no living artists or existing IP; outputs reviewed against the bible
- [ ] Store and key art follows the same bible

## Numbers and rules of thumb (heuristics)

| Heuristic | Value | Source |
|---|---|---|
| Value steps for staging | 5 (black, 3 grays, white) per frame plan | Bacher Ch.8, Ch.14 |
| Tonal range for a calm zone | About 1/3 of the gray scale (1/2 doesn't read as calm) | Block Ch.5 |
| Constants vs. active levers | 2–4 constants, 2–5 levers | Block Ch.9 (illustrative production estimate) |
| Visual pillars | 3–5 + a NOT list | Bacher Ch.0, Ch.3 (illustrative production estimate) |
| Thumbnails per key image | About 50, each 10 minutes or less, business-card size or smaller | Gurney IR Ch.3 |
| Key look-lock images | 5–10 | Bacher Ch.4, Ch.11 (illustrative production estimate) |
| Team jam output | About 1,000 drawings in 4 days (one film example) | Bacher Ch.15 |
| Calibration before scaling headcount | 2–6 weeks | Bacher Ch.0, Ch.16 (illustrative production estimate) |
| Size where informal taste breaks down | About 60 artists | Bacher Ch.0 |
| Film style guide size | About 60 pages across 6 departments (a living wiki is the modern equivalent) | Bacher Ch.0 |
| Detail floor | A minimum stroke size (Bacher's example: no brush under size 4); in games, a minimum texel or pixel feature size | Bacher Ch.11 |
| Limited palette | 3–5 hues: one full-chroma anchor + two muted | Gurney C&L Ch.5, Ch.7 |
| Color ramp per hue | 4–5 steps (2–3 light, 2 shadow) | Gurney C&L Ch.7 |
| Vertical slice quality | About 80% of final | Rogers Level 17 |
| Outsourcer cadence | Delivery at least 1 week before milestone; negotiate the next batch at 50%, sign at 75% | Chandler Ch.13 |

## Genre notes

| Genre / context | Art-direction guidance |
|---|---|
| Horror / thriller | Ambiguous space, light that hides the subject (with strong audio), cool and subdued palette, hard light. Keep known-scale objects out until the reveal (Block Ch.3, Ch.5; Bacher Ch.3) |
| Comedy / casual | Fresh daylight hues, even lighting, round shapes, clear faces. Contrast spikes on gags and impacts (Bacher Ch.3, Ch.9; Block Ch.5, Ch.8) |
| Action / combat-heavy | Constants that protect readability. Diagonals and triangles on threats. Ramp VFX direction from horizontal, to diagonal, to all axes across the game (Block Ch.9) |
| Epic / exploration | Deep space, tiny figure found through converging lines and pools of light, long calm valleys between peaks (Bacher Ch.1; Block Ch.3) |
| Tactics / strategy | Flat or limited space, muted ground, high-contrast units, strict cast tiers (Block Ch.3; [04](04-gameplay-readability.md)) |
| Story-driven / RPG chapters | A full color script with named color chapters; hard color cuts for world entries (Bacher Ch.14; Gurney C&L Ch.7) |
| Stylized / abstract | Strong graphic identity can cost empathy. Use extreme abstraction in interludes and dream sequences (Bacher Ch.3, Ch.11) |
| Mobile / portrait | Bolder values, tighter framing, test portrait crops in the color script (Block Ch.3, Ch.7; Bacher Ch.10) |
| Live-ops / seasonal | Book sources don't cover this. Define in the bible which constants never change and which seasonal levers may (industry practice) |

## Pitfalls

- **Spending on art while the story or design is still moving:** content gets scrapped and props get patched in later (Bacher Ch.2). Use the slice to fix the look while design iterates.
- **Falling back on generic:** paying for research, then dropping it for safe defaults (Bacher Ch.2).
- **Detail creep:** big canvases or stakeholder anxiety add clutter that costs more and reads worse (Bacher Ch.0, Ch.11).
- **Color before value** (Bacher Ch.8; Block Ch.5).
- **All climax, all the time** (Block Ch.9; Bacher Ch.10).
- **Concept media the pipeline can't reproduce,** and literal 2D tricks that look wrong in 3D. Bacher cites crosshatching that looked "spiky" when translated literally (Bacher Ch.16).
- **Clashing handwritings or late lead swaps** (Bacher Ch.0, Ch.12).
- **Gallery obscurity:** art-history references that educate instead of entertain (Bacher Ch.11).
- **Vague color words** instead of swatches (Block Ch.6).
- **Judging only beauty stills,** never the build in motion (Bacher Ch.16).
- **Copying a reference game's look,** or prompting an AI with an artist's or IP's name. That's an originality and legal risk (industry practice).
- **No archive:** overwritten masters can't be recovered (Bacher Ch.18).
- **Relying on hue alone.** Pair color with a distinct value, shape or pattern, then retest the smallest meaningful cue without hue.

## Related modules

- [01-visual-fundamentals.md](01-visual-fundamentals.md): value, color and space theory behind the style axes
- [02-composition-and-eye-flow.md](02-composition-and-eye-flow.md): framing key images and the in-game camera
- [04-gameplay-readability.md](04-gameplay-readability.md): readability contract, cast tiers, value hierarchy
- [05-character-design.md](05-character-design.md): shape language and palette tiers applied to the cast
- [06-environment-design.md](06-environment-design.md): detail gradient, landmarks, lived-in worlds
- [10-lighting-and-mood.md](10-lighting-and-mood.md): carrying out the color script with light
- Style tracks: [pixel-2d](../styles/pixel-2d.md), [hd-2d](../styles/hd-2d.md), [low-poly-3d](../styles/low-poly-3d.md), [aaa-3d](../styles/aaa-3d.md)
- Templates: [style-bible.md](../templates/style-bible.md), [image-gen-prompt-guide.md](../templates/image-gen-prompt-guide.md), [asset-spec-sheet.md](../templates/asset-spec-sheet.md)

## Sources

- Hans P. Bacher, *Dream Worlds: Production Design for Animation* (2006): primary
- Bruce Block, *The Visual Story*, 3rd ed. (2021): primary
- James Gurney, *Imaginative Realism* (2009), cited "Gurney IR"
- James Gurney, *Color and Light* (2010), cited "Gurney C&L"
- Heather Maxwell Chandler, *The Game Production Toolbox*: vertical slice, outsourcing cadence
- Clinton Keith, *Agile Game Development*: what to outsource
- Paul Hill-Whittall, *The Indie Game Developer Handbook*: contractor contracts
- Scott Rogers, *Level Up!*: vertical slice quality bar
- Jason Schreier, *Blood, Sweat, and Pixels*: slice built on shipping code

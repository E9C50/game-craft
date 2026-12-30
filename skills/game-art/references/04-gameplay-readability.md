# Gameplay Readability

[Frameworks](#frameworks) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Estimates](#numbers-and-rules-of-thumb) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

Use this module whenever art has to carry gameplay information, which is nearly always. It covers what the player has to read at a glance (self, threats, interactables, pickups, hazards, paths, status), how to split contrast, saturation and detail between the gameplay layer and the background, how to code meaning so it survives colorblindness, small screens and on-screen chaos, how to make affordances and enemy attacks read visually, and how to test all of this. Deliverables: a **readability legend** (the project's visual code), **telegraph specs** for attacks, and a **readability audit table**. Readability is the first gate in any art review. Polish does not rescue an asset that cannot be read.

## Key ideas

1. **Readability is a signal-to-noise problem.** The player has to pick the gameplay signal out of the visual noise under time pressure. Higher contrast means fewer misses, and camouflage deliberately produces false alarms (Hodent ch.11, signal detection).
2. **Value first, then hue.** A line or edge only exists where there is tonal contrast. Two saturated hues with the same luminance merge into one shape. Judge readability in grayscale before you judge color (Block ch.4–6).
3. **Spend contrast like a budget.** Contrast raises intensity and affinity lowers it. Give the gameplay layer the contrast and keep the background in affinity. If everything is maximal, the result is noise and fatigue, and the climax has nowhere to go (Block ch.2, ch.9–10).
4. **Attention follows a fixed order.** The eye goes first to movement, then the brightest area (if nothing moves), then eyes, then an on-screen vanishing point, then the newest object, then any other strong contrast. Ambient motion or a bright prop in the wrong place steals focus from the real target (Block ch.7).
5. **Silhouettes carry role.** Form follows function: shape should telegraph role, toughness, speed and weak points before any surface detail (Hodent ch.11; Rogers Level 5, 11). A silhouette that can be read two ways is a bug. Once players misread it, the misreading tends to stick (Hodent ch.3).
6. **Art produces signifiers.** The affordance is what an object lets the player do. The signifier is the perceivable cue that says where and how. Interactive things must look different from scenery and look the same every time they appear (Norman ch.1, 4; Totten ch.5).
7. **Give essential states more than hue.** Combine distinct shapes, light-dark separation and clear labels where needed. Add a timed audio or haptic alternative and test with real players (Hodent chs. 3 and 11, Norman chs. 3–5).
8. **Reserve signal colors.** Keep the danger hue for danger. If team colors, HUD chrome or decoration reuse it, real threats disappear into the noise (Hodent ch.11).
9. **Only the center of vision is sharp.** Anything read in peripheral vision has to be large, simple and iconic. Fear and stress narrow attention further (tunnel vision), so the most urgent cues belong near the center of action (Hodent ch.3, ch.7).
10. **Telegraph before, confirm after.** Every threat needs feedforward (a tell before it hits) and every action needs feedback (fast confirmation afterwards). Fast attacks must have a tell (Norman ch.2; Rogers Level 11).
11. **Test at the real camera distance, on the real screen, in motion.** An asset that reads in a turntable can fail at gameplay zoom, on a phone in sunlight, or during peak VFX chaos (Block ch.6–7; Norman ch.3–4).
12. **Challenge mastery, not perception.** Hide information only on the axis the game is designed to challenge (stealth, horror, secrets). Elsewhere the read must be immediate (Norman ch.6).

## Frameworks

### 1. The readability stack: what must read, in what priority

Assign every on-screen element to a tier. **A lower tier must never out-shout a higher tier.** (This stack synthesizes Hodent ch.11's signs and clarity, Norman ch.2's gulf of evaluation, and Block ch.7's attention order.)

| Tier | Elements | Question answered in one glance | Contrast budget |
|---|---|---|---|
| 0 Self | Avatar, reticle, cursor, drop shadow | Where am I? Where am I aiming or landing? | Highest local contrast against every background in every biome; never lost behind geometry (Rogers Level 5–6) |
| 1 Imminent threat | Attacks mid-tell, projectiles, hazards about to fire, enemies in strike range | What hurts me in the next second? | Strongest combination of motion, value and saturation; owns the reserved danger hue |
| 2 Actors | Enemy type, role and state; allies; neutrals | Who is who, and how dangerous? | Silhouette first, then a hue family per faction |
| 3 Use | Interactables, pickups, breakables, climbables, switches | What can I use or take? | Unique from scenery and consistent across the game (Totten ch.5) |
| 4 Navigation | Main path, exits, objective landmarks, traversable surfaces | Where can I go? | Value and light leading; landmarks win by color and value contrast, not height (Totten ch.4) |
| 5 Status | HP, ammo, cooldowns, buffs, enemy states (stunned, vulnerable) | How am I doing? | Glanceable; bold where peripheral; urgent states escalate (Hodent ch.11) |
| 6 Dressing | Background, props, vistas, decals | Where am I, and what is the mood? | Affinity: compressed value, lower saturation, lower detail frequency |

**Fails when:** the stack is defined but never tested in the busiest frame. Readability breaks at peak load, not in calm.

### 2. Contrast budget per layer (Block ch.2, ch.5–6)

| Lever | Gameplay layer (tiers 0–5) | Background layer (tier 6) |
|---|---|---|
| Value | Sits outside the background's value band (clearly lighter or darker), with crisp edges | Compressed into a narrow band. Heuristic: about one third of the gray scale reads as calm; half is still too wide (Block ch.5) |
| Saturation | Top chroma reserved for signals | Muted. Saturated accents are rare and never sit next to the gameplay plane |
| Hue | Reserved signal hues (danger, interact, ally/enemy) | Analogous or limited palette that avoids signal hues |
| Detail frequency | Large, clean shapes that survive downscaling | Low-frequency texture behind actors; save fine detail for areas the player never has to parse (industry practice) |
| Edges | Sharp silhouette; rim light or outline if needed | Soft; aerial and textural diffusion with distance |
| Motion | Purposeful: tells, pickup bob or pulse, interact highlight | Minimal, slow, low-contrast ambient motion |

- **Hue luminance trap:** at full saturation yellow is the brightest hue, red, green and cyan sit in the middle, and blue and magenta are the darkest. Equal brightness and equal saturation across hues is impossible. A saturated yellow background prop will pull attention away from a dark blue hero (Block ch.6).
- **Color interaction:** a small color on a large field shifts away from the field's brightness, and adjacent complements vibrate. Check small signals such as pickups, UI and projectiles against their actual surroundings (Block ch.6, Albers rules).
- **Fails when:** stylized flat art deliberately compresses everything. Readability then has to come from outline, shape and motion instead of value.

### 3. Foreground / midground / background separation (Block ch.3)

- Find the **gameplay plane** first: the midground in a side-scroller, the walkable ground plane in 3D. Foreground occluders and background vistas serve it.
- Depth cues that push background back: **tonal separation** (brighter advances, darker recedes), **color separation** (warm advances, cool recedes), **aerial diffusion** (haze pulls values toward mid-gray and toward the haze color), **textural diffusion** (less detail with distance), **focus**, size change and overlap (overlap alone is weak).
- **Reversed cues flatten the image:** bright or warm background with a dark or cool foreground. Use that only deliberately.
- **2D/2.5D limited space:** keep to 2–3 distinct frontal planes. Beyond that the layers blur together (Block ch.3).
- **Foreground occluders** that cover the player: darken and desaturate them, or fade/cull them. Never let walls hide the avatar; use transparency, ghosting or an indicator (Rogers Level 6; Totten ch.4 on isometric occlusion).

### 4. Gestalt for the playfield (Hodent ch.3)

| Principle | Readability use | Failure |
|---|---|---|
| Figure/ground | Actors clearly separate from environment | Enemy texture matches the floor |
| Multistability | Ban silhouettes and icons that have two readings | Radar cone read as a pizza slice (Hodent's example) |
| Closure | The brain completes partial shapes, so simplified or occluded icons still work | Gaps so large the shape never resolves |
| Similarity | Same shape or color equals same class (all breakables, all health) | A decorative prop shares the pickup look |
| Proximity | Clusters read as groups; spacing implies order and path | Unrelated hazards bunched until they read as one |
| Symmetry | Symmetric pairs group; helps read 3D form | Asymmetric clutter around a symmetric objective |

### 5. Affordance, signifier, symbol (Norman ch.1, 4; Totten ch.5, 8; Hodent ch.11, 13)

- **Affordance vs signifier:** art does not create affordances; mechanics do. Art creates signifiers. Use Norman's split consistently in specs.
- **Two symbol rules** (Totten ch.5): (1) a unique appearance compared with passive scenery; (2) consistent repetition so players become literate in it.
- **Sensory vs cognitive affordance** (Hodent ch.13, Hartson): is it noticeable (sensory), and is its meaning clear (cognitive)? Test both.
- **Advertising modes** for teaching a visual symbol (Totten ch.8, Bogost): *demonstrative* (show it working safely) → *illustrative* (symbol paired with its payoff in context) → *associative* (symbol alone, once players know it).
- **False affordances** (looks climbable, isn't) and **invisible walls** break trust. Anything that looks reachable should be reachable, and barriers should be visible (Rogers Level 9; Norman ch.1; Hodent ch.11).
- **Stacked constraints** make a read nearly certain: physical (geometry), cultural (conventions), semantic (context), logical (elimination) (Norman ch.4). Two independent cues together are far more reliable than either alone (Norman ch.3).

### 6. Signal detection and deliberate obscurity (Hodent ch.11; Norman ch.6; Totten ch.5; Block ch.5)

- Outcomes: hit, miss, false alarm. Tune contrast to remove misses on tiers 0–3.
- **Deliberate obscurity** is legitimate only on the intended challenge axis: stealth camouflage, horror darkness, hidden secrets. Block's **non-coincidence** (light hides the subject) builds suspense, but the information then has to move to audio.
- **Risk vs blind uncertainty** (Totten ch.5): readable cues plus an uncertain outcome make *risk*, which is engaging. No cues at all is *uncertainty*, which feels arbitrary. Show enough (barrels, enemy rank, escape routes) for players to make a decision.

### 7. Telegraph anatomy (Rogers Level 10–11; Norman ch.2; Block ch.7; Hodent ch.11)

| Phase | Visual job | Notes |
|---|---|---|
| Tell (feedforward) | Pose change, glow or charge, ground decal showing the area, audio cue | Fast enemies need a mandatory tell (Rogers Level 11). Approaching threats should visibly grow and expand on screen (Block ch.7) |
| Commit (active) | Peak contrast and motion; trail or arc shows the hit volume | Diagonal and triangular motion reads as most aggressive (Block ch.4) |
| Result (feedback) | Distinct visuals per outcome: hit, block, parry, miss | Hit and parry must look different (Hodent ch.11 fighting-game example). World-miss VFX matter too (Rogers Level 10) |
| Recovery (opportunity) | Vulnerable cue such as a glowing weak spot or stagger pose | In a boss pattern the vulnerable state ends with a readable push-back (Rogers Level 11) |

- **Danger classes need different looks:** blockable, unblockable, grab and AoE each get their own shape or color, taught early (Block ch.9 uses "diagonal flare = unblockable" as an example of visual exposition).
- **Limit simultaneous tells:** crowds surround the player but only 1–2 attack at once (Rogers Level 11, "Bruce Lee rule"). That keeps the number of tells to read at any moment manageable.
- **Learnable vs reactive:** Rogers reports testers preferring learnable patterns. Modern melee design often uses reactive AI, which is fine if every tell reads (Rogers Level 11).

## How to do it

### Procedure A: Build the readability legend (core deliverable)

1. List every element class by tier (Framework 1). Include enemy *states* (alerted, stunned, enraged, vulnerable).
2. Give each class a **redundant code**. Tiers 0–1 need at least two non-color channels (shape, value, motion, audio) (Norman ch.3; Hodent ch.5, ch.11).
3. **Reserve hues.** Name the danger hue, the interact/loot hue and the ally/enemy hues, and list banned uses (for example, faction banners may not use the danger hue) (Hodent ch.11).
4. Set a **background value band and saturation ceiling** per biome or level.
5. Plan **visual exposition**: teach each code in the first level with safe demonstrations, then keep it consistent. Never quietly turn a learned signal into decoration (Block ch.9; Totten ch.5; Norman ch.1).
6. **Originality:** derive the legend from your game's own fantasy and shape language. Genre conventions (glow means interactable, red means danger) may be kept when switching would only add learning cost (Norman ch.4, convention rule). Never copy another game's specific code, silhouettes or iconography. Block also warns that pure cliché is derivative; custom meanings work when they are taught (Block ch.1, ch.9).

**Legend template**

```markdown
| Element class | Tier | Shape language | Value band (vs BG) | Saturation | Hue | Edge/outline | Motion/idle | Audio | Exceptions |
|---|---|---|---|---|---|---|---|---|---|
| Player avatar | 0 | rounded-heroic, strong top silhouette | lightest in frame | high accent | <hue> | rim light | idle breath | footsteps by surface | stealth zones: rim off |
| Melee enemy | 2 | angular, forward-leaning | darker than BG | mid | enemy family | outline at range | patrol | grunt on alert | elite variant = extra spike shape |
| Unblockable attack | 1 | jagged diagonal flare | brightest flash | max | danger hue | — | 1 tell pose + glow | distinct sting | never reused for anything else |
| Climbable edge | 3 | consistent trim strip | lighter than wall | low-mid | interact hue tint | worn edge | none | grab sound | every instance climbable |

```

### Procedure B: Layer separation pass

1. Capture one typical frame and one peak-chaos frame per biome at gameplay camera.
2. Convert to grayscale. Mark the gameplay plane and the background value band.
3. Push actors and interactables **outside** the background band, or add rim, outline or a drop shadow.
4. Desaturate the background so signals keep the top chroma.
5. Calm high-frequency detail directly behind where actors stand. Put polish where sightlines land, but keep signal-to-noise high (Totten ch.10, Grimsby interview).
6. Add depth cues (haze, cool shift, softer texture) to distant layers.
7. Re-run Procedure C tests 1–3.

### Procedure C: Readability test suite

Run on captured gameplay frames and live play, never on beauty renders. Log every failure in the audit table (Procedure G).

| # | Test | How | Pass when |
|---|---|---|---|
| 1 | **Grayscale test** | Desaturate the full frame (viewport toggle or post filter) (Block ch.5) | Tiers 0–3 separate from the background by value alone; the brightest static area is the intended focus, not sky, lamp or glare (Block ch.5) |
| 2 | **Squint/blur test** | Squint or apply a heavy blur to the frame | Main path and landmark are still the brightest or most contrasting zone (Rogers Level 9); the player and immediate threats are still findable as blobs |
| 3 | **Silhouette fill test** | Fill each character, enemy, pickup and prop as a flat black shape on white (and white on black) | Each class identifiable from shape alone; no two classes confusable; no ambiguous end-on views. Block warns cylinders and cones look alike end-on (Block ch.4) |
| 4 | **Distance and screen-size test** | View at the smallest target screen and the farthest view distance: phone at arm's length (outdoors if mobile), TV from the couch, gameplay zoom at maximum engagement range | Enemy type, telegraph and pickup type still identifiable; text and icons legible. Small screens need tighter framing and bolder values (Block ch.3, ch.7; Norman ch.3–4) |
| 5 | **Muted-color playthrough** | Play through with saturation reduced and colorblind simulation filters (protan, deutan, tritan) (industry practice); also a run with audio muted (Block ch.10, silent playthrough) | No decision depends on hue alone; no critical cue depends on audio alone (Hodent ch.11) |
| 6 | **Motion / peak-chaos test** | Record the busiest encounter (max enemies, VFX, camera shake); review at full speed and frame-by-frame | Tier 0–1 elements stay findable; secondary VFX yield to threat tells (Hodent ch.11); ambient motion never outranks gameplay motion (Block ch.7) |
| 7 | **Fresh-eyes glance test** | Show external players a frame for about half a second: what is the top threat? Also run the icon/prop survey: one unlabeled item per page, random order, asking "what does it look like?" then "what does it do?" (Hodent ch.3, ch.11) | The top threat is named first. Wrong form: fix shape and contrast. Right form, wrong function: change the metaphor. Confidently wrong: scrap it |
| 8 | **Panicked-player lighting test** | Ask: if a stressed player runs toward light, warmth and cover shapes, where do they end up? (Totten ch.6, Bayer interview) | They land in refuges or on the main path, not in kill zones. If not, move the lights or mark the kill zone with harsh glare, gore or jagged shapes |

**Live check:** the developer's own read does not count. The curse of knowledge makes your own art look obvious to you (Hodent ch.2). Use fresh testers and do not coach them (Norman ch.6; Totten ch.3).

### Procedure D: Telegraph spec per enemy attack

1. Classify the attack: blockable, unblockable, grab, AoE, projectile.
2. Design the **tell** in at least two channels (pose + glow, decal + sound). Check it is visible from the farthest distance the enemy attacks from, and from behind or off-screen if the camera allows (consider an edge-of-screen indicator) (industry practice).
3. Make the **active** phase the visual peak, and show the hit volume with a trail, decal or arc.
4. Make **outcome feedback** distinct per result (hit, block, parry), with confirmation within about 0.1 s (Norman ch.1–2).
5. Mark the **recovery/punish window** visibly (weak-spot glow, stagger pose) (Rogers Level 11).
6. Verify in Procedure C tests 4, 6 and 7.

```markdown
| Attack | Class | Tell visual | Tell audio | Active visual | Area indicator | Outcome cues (hit/block/parry) | Punish cue | Readable at max range? | Off-screen warning |

```

**Fairness rules:** never leave an unseen charging exploder in first or third person, an untelegraphed instant kill, or an untelegraphed mimic (Rogers Level 5, 10–11). In 2D, give projectiles enough on-screen travel for a reaction and allow no leaps of faith (Totten ch.4).

### Procedure E: Affordance art pass

| Affordance | Signifier options | Consistency rule | Typical failure |
|---|---|---|---|
| Climbable / grabbable | Dedicated trim, paint or material on edges; worn handholds; character reaches toward it (Rogers Level 5) | Every instance of the treatment works; nothing non-climbable shares it | Decorative ledge shares the climb trim (false affordance) |
| Breakable | Cracks, a contrasting weaker material, visible damage states (Hodent ch.11 cracked-wall example) | Unbreakable look-alikes never appear | Same wall texture breakable in one room only |
| Dangerous / hazard | Must look overtly dangerous: spikes, jagged triangles, danger hue, motion; accidental clues such as scorch marks, stains, grooves (Rogers Level 12; Block ch.4; Norman ch.1) | Hazard look never used as decor; safe/deadly rules (for example water) uniform per level (Rogers Level 5) | Lethal surface reads as background texture |
| Interactable | Unique from scenery; proximity highlight; character head-turn (Totten ch.5; Rogers Level 5) | One highlight language game-wide | Mixed outline styles per team or level |
| Pickup | Bob, spin or sparkle; a distinct silhouette per type; currency distinct from power-ups (Rogers Level 13) | Type always maps to one shape | Loot-like trash props (Norman ch.4) |
| Impassable | Visible anti-affordance: rubble, bars, cliff edge (Norman ch.1) | No invisible walls | Open-looking path blocked by an invisible collider |
| Path / exit | Light and value leading, converging shadows, contrasting landmark (Totten ch.4, ch.6) | Main path vs side path coded consistently (for example complementary vs analogous light) (Totten ch.6) | Pretty light pulls players into a kill zone |
| Safe vs perilous height | Railings and parapets read as safe; no barrier plus downward converging lines reads as perilous (Totten ch.6) | Same edge treatment means same rule | Lethal drop looks like a step |

### Procedure F: Resolve UI vs world conflicts

1. **No hue collisions.** HUD chrome, team colors and markers must not reuse world signal hues. Hodent cites red team UI masking red threat indicators (Hodent ch.11).
2. **Peripheral HUD stays bold, simple and iconic.** Anything needing detailed reading forces the eye away from the action (Hodent ch.3).
3. **Keep the action center clear.** Avoid HUD that brackets the view on three sides (Rogers Level 8).
4. **One critical read at a time.** The eye tracks one spot. Never require two simultaneous critical reads in different screen regions (Block ch.7).
5. **Prefer on-object over remote.** Show information on the object first, adjacent to it second, and as a mirrored HUD layout last (Norman ch.3).
6. **Diegetic cues supplement, never replace,** glanceable clarity (Hodent ch.11).
7. **Damage and low-HP overlays must not blind** the player, which would cause a death spiral (Hodent ch.12; Rogers Level 8).
8. **Set a VFX priority order for peak chaos.** Cut secondary clutter first and never thin out threat tells (Hodent ch.11).
9. For icon, typography and HUD layout detail, hand off to [UI art](09-ui-art.md).

### Procedure G: Readability audit (template)

Score every row **PASS / FLAG / RULE-JUSTIFIED** (Block ch.3 checklist convention). RULE-JUSTIFIED means the obscurity is intended challenge and must say which axis.

```markdown
# Readability audit — <build/level>  date: <>  screens tested: <phone / handheld / monitor / TV @ distance>

| # | Situation (frame/encounter) | Element | Tier | Test (C1–C8) | Result | Observed symptom | Root cause | Fix | Owner | Retest |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Arena 2, wave 3 | Ranged enemy projectile | 1 | C6 motion | FLAG | Testers hit "from nowhere" | Projectile hue matches fire VFX | Change to reserved danger hue + bright core; dim fire VFX | VFX | |
| 2 | Cave biome | Climb ledge | 3 | C1 grayscale | FLAG | Ledge invisible in gray | Trim same value as rock | Lighten trim 2 steps; add worn edge | Env | |
| 3 | Stealth zone | Player rim light | 0 | C1 | RULE-JUSTIFIED | Player darker in shadows | Intended stealth readability (axis: concealment) | Keep; ensure HUD stealth meter | Art dir | |

Top 5 fixes (ranked by tier, then frequency): ...
```

### Procedure H: Accessibility options for readability

- **Baseline, from sources:** never color alone; colorblind support; scalable UI and text; visual equivalents for critical audio; options surfaced at first launch; no-stigma labels (Hodent ch.11; Norman ch.3, ch.6; Rogers Level 15).
- **Colorblind-safe practice (industry practice):** avoid distinctions that depend on red vs green alone; prefer pairs that differ strongly in value as well as hue; add shape or pattern overlays to faction and rarity codes; offer colorblind modes that remap the *gameplay signal colors* (enemy outlines, team colors, hazard tints) rather than only a full-screen filter; verify with protan, deutan and tritan simulation.
- **Further options (industry practice):** high-contrast mode (simplified background, bold actor outlines), adjustable enemy/ally outline color and thickness, reduced screen shake and flashing, reduced background motion, crosshair customization, directional indicators for off-screen threats and sounds, subtitle backing plates.
- For the full accessibility baseline see [onboarding and UX](../../game-design/references/10-onboarding-and-ux.md) (Procedure G there).

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| "I didn't see what hit me" | Tell too short or too subtle; threat hue shared with VFX or decor; tell off-screen | Two-channel tell; reserved danger hue; off-screen indicator; peak-chaos VFX priority (Procedure D, F) |
| Enemies vanish into the environment | Enemy value inside the background band; matching texture frequency | Push value outside the band; rim/outline; calm the background behind the play plane (Block ch.5) |
| Players can't find the path | Brightest area isn't the path; landmark lacks color/value contrast | Squint test; relight the main path; contrast landmark (Rogers Level 9; Totten ch.4) |
| Players try to climb or enter decor | False affordance; decor shares the signifier | Remove the treatment from decor or make it functional (Norman ch.1) |
| Players walk into lethal hazards | Hazard reads as texture; safe/deadly rule inconsistent | Overt danger shape and hue, motion, accidental clues; uniform rule per level (Rogers Level 5, 12) |
| Shooting allies, or picking wrong items | Description-similarity: look-alike silhouettes and colors | Shape-code plus value plus color; separate silhouettes (Norman ch.5) |
| Frame looks noisy and tiring | Max contrast and saturation everywhere; high-frequency detail on the play plane | Compress background to affinity; reserve chroma (Block ch.2, ch.5) |
| Fine on PC monitor, unreadable on phone or TV | Detail and contrast tuned at the wrong scale and distance; color shifts on device | Distance test on target hardware; bolder shapes and values (Block ch.6–7) |
| Colorblind testers fail encounters | Hue-only coding | Add shape, pattern and value; remap signal colors (Hodent ch.11) |
| Testers fixate on a background prop | Saturated yellow or bright element, ambient motion, or on-screen vanishing point pulling the eye | Mute it, stop it moving, or reframe it (Block ch.3, ch.6–7) |
| Lighting leads players to death | Lighting contradicts affordances | Panicked-player test; move lights to refuges (Totten ch.6) |
| Players misread an icon or prop confidently | Multistable or misleading form | Survey; scrap confidently wrong designs (Hodent ch.3, ch.11) |
| Avatar lost behind geometry | No occluder handling | Fade/cull occluders, show a silhouette through walls, drop shadow (Rogers Level 6; Totten ch.4) |
| Hit vs block vs parry confused | Shared impact VFX | Distinct color and shape per outcome (Hodent ch.11) |

## Checklist

- [ ] Every element has a tier, and no lower tier out-shouts a higher one in the busiest frame.
- [ ] A readability legend exists with redundant codes and reserved hues, and it is taught in the first level.
- [ ] Grayscale: tiers 0–3 separate from the background by value alone.
- [ ] Squint/blur: path and landmark are the dominant contrast; player and threats findable.
- [ ] Silhouette fill: every class identifiable and none confusable; no 3+ look-alikes in a set (Norman ch.4).
- [ ] Background held to a compressed value band and saturation ceiling per biome.
- [ ] Signal hues never used decoratively or in HUD chrome.
- [ ] Saturated yellow and other bright accents checked so they don't steal focus.
- [ ] Every attack has a two-channel tell, a distinct active phase, outcome-specific feedback and a visible punish window.
- [ ] Danger classes (blockable, unblockable, grab, AoE) visually distinct.
- [ ] No false affordances, invisible walls or decor sharing interactable signifiers.
- [ ] Hazards look overtly dangerous; safe/deadly rules uniform.
- [ ] The avatar is never fully hidden by foreground or occluders.
- [ ] Tested at the smallest target screen and the farthest viewing distance, on target hardware.
- [ ] Muted-color run, colorblind simulation run and audio-off run all pass.
- [ ] Peak-chaos capture reviewed; VFX priority order defined.
- [ ] Fresh external testers ran the glance test and icon survey; the dev team's own read was not counted.
- [ ] Any deliberate obscurity is documented with the challenge axis it serves.
- [ ] Accessibility: colorblind remap of signal colors, UI scale, outline/high-contrast options, shake and flash reduction.
- [ ] Legend, silhouettes and icons are original to this project.

## Numbers and rules of thumb

All of these are heuristics. Verify them by testing.

| Rule | Value | Source |
|---|---|---|
| Background "calm" value range | About 1/3 of the gray scale; 1/2 still reads as contrast | Block ch.5 |
| Saturated hue brightness order | Yellow brightest > red, green, cyan > blue, magenta darkest | Block ch.6 |
| Limited-space layering (2D/2.5D) | 2–3 frontal planes max | Block ch.3 |
| Perceived vanishing points | Up to 3 matter; an on-screen vanishing point pulls the eye | Block ch.3 |
| Color independence | Check the critical pair without hue, verify in motion and involve people with relevant access needs | Accessibility review |
| Critical alerts | At least 2 sensory channels | Hodent ch.5 |
| Missed cue in playtest | Add at least 2 more modalities (3× redundancy) | Totten ch.3 |
| Look-alike sets | Errors rise sharply once 3+ items look identical; code them by shape, color and layout | Norman ch.4 |
| Paired independent cues | Far more reliable than any single cue | Norman ch.3 |
| Feedback latency | About 0.1 s before the player feels lag | Norman ch.1–2 |
| Glance test | Top threat pops first in about 0.5 s at the center of the screen | Hodent ch.11 |
| Working memory | ~3–4 items; don't demand more concurrent reads | Hodent ch.4 |
| Simultaneous attackers | 1–2 actually attacking, others posture | Rogers Level 11 |
| Squint test | Brightest area = main path | Rogers Level 9 |

## Genre notes

| Genre / context | Readability guidance |
|---|---|
| Platformer (2D/3D) | Avatar and landing spot are top priority: drop or blob shadow under the feet (Rogers Level 5; Totten ch.4); platform tops read distinctly from walls; no leaps of faith; hazards overt |
| Shooter / FPS | Reserve the danger hue (avoid "red overload"); enemies separate from cover by value; team colors must not collide with threat cues (Hodent ch.11); world hit/miss VFX (Rogers Level 10) |
| Fighting | Hit, block and parry each need a distinct look (Hodent ch.11); character silhouettes clear in every stance; stage background calm |
| Top-down / isometric / RTS / MOBA | Readability at small scale: silhouette and color family per unit role; clear elevation cues; occluder culling (Totten ch.4); icons color-plus-shape coded (Rogers Level 8) |
| Action / hack-and-slash | Crowds: limit concurrent attackers; tells survive dense VFX; enemy states (stunned, enraged) visible |
| Survival horror | Deliberate darkness and non-coincidence are allowed, but threats need audio tells and fair warning (Block ch.5; Norman ch.4); avoid predictable "safe" patterns only where tension needs them (Totten ch.10) |
| Stealth | Light/shadow zones read clearly (Totten ch.6); player concealment state is visible via HUD or rim even when the avatar is dark |
| Puzzle / adventure | Interactables unique and consistent; misleading cues only as deliberate puzzles, never in baseline rules (Norman ch.1, ch.6) |
| Mobile / handheld | Small viewing angle: tighter framing, bolder values, larger shapes (Block ch.7); test outdoors for glare; thumbs cover screen areas, so keep critical cues out from under them (Norman ch.3–4) |
| Console / TV | Test from couch distance (Norman ch.6–7); keep critical UI inside safe margins (industry practice); verify on more than one TV calibration (Block ch.6) |
| Competitive multiplayer | Single-scan (casual) vs multi-scan (competitive) room readability (Totten ch.3); cosmetics must not break silhouette or team readability (industry practice) |
| VR | Strong monocular depth cues needed (Block ch.3); avoid camera takeovers; in-world, on-object cues over HUD (Norman ch.3) |
| Pixel / HD-2D | Limited resolution makes silhouette and value contrast even more decisive; outlines and a separate value band for sprites vs diorama background (industry practice). See the style track files |

## Pitfalls

- **Beauty-render review.** Approving assets from turntables or hero shots instead of gameplay frames at gameplay distance.
- **Detail before structure.** Adding texture detail to fix a value problem. Fix value first (Block ch.5).
- **All contrast, all the time.** It produces noise and fatigue and leaves no climax headroom (Block ch.9–10).
- **Color-only coding** of factions, rarities or hazards (Hodent ch.11).
- **Signal hue leaks.** The danger hue used on banners, UI chrome or decorative lights (Hodent ch.11).
- **Minimalist signifier erasure.** Stripping edges and highlights for a "clean" look until nothing reads as interactive. Build signifiers into the style instead (Norman ch.1).
- **Label band-aids.** Floating "Press X" text patching an ambiguous prop. Fix the shape or material first (Norman ch.1).
- **Breaking a learned code.** A red barrel that stops exploding, a climb trim used as decor (Norman ch.1).
- **Ambient motion stealing focus.** Swaying foliage, flicker or particles near the play plane (Block ch.7).
- **Lighting that contradicts the layout,** pulling players into kill zones (Totten ch.6).
- **Dev-team-only review.** The curse of knowledge and hindsight bias make cluttered frames look "obvious" (Hodent ch.2; Norman ch.5).
- **"Hardcore" as an excuse** for unreadable UI or effects. Difficulty belongs only on the intended challenge axis (Norman ch.6).
- **Copying another game's visual code.** Take principles from other games, not their silhouettes, icons or palettes.

## Related modules

- [01-visual-fundamentals.md](01-visual-fundamentals.md): value, color, Contrast & Affinity, depth cues in depth
- [02-composition-and-eye-flow.md](02-composition-and-eye-flow.md): leading the eye, value grouping, framing
- [05-character-design.md](05-character-design.md): silhouette and shape language for characters and enemies
- [08-vfx.md](08-vfx.md): telegraph and impact VFX, effect priority
- [09-ui-art.md](09-ui-art.md): HUD, icons, typography
- [10-lighting-and-mood.md](10-lighting-and-mood.md): guiding light, color scripts
- [../../game-design/references/10-onboarding-and-ux.md](../../game-design/references/10-onboarding-and-ux.md): signifier-first teaching, accessibility baseline, UX testing
- [../../game-design/references/08-level-design.md](../../game-design/references/08-level-design.md): wayfinding, landmarks, encounter space
- [../../game-design/references/07-game-feel.md](../../game-design/references/07-game-feel.md): feedback timing and juice

## Sources

- Bruce Block, *The Visual Story*, 3rd ed. (2021): Contrast & Affinity, depth cues, tone, color interaction, attention order, visual exposition, silent/grayscale audits.
- Celia Hodent, *The Gamer's Brain* (2018): perception, Gestalt, signal detection, foveal limits, signs & feedback, clarity, form follows function, icon testing, accessibility.
- Don Norman, *The Design of Everyday Things*, revised ed. (2013): affordance vs signifier, constraints, feedback/feedforward, multi-feature coding, error types, deliberate difficulty.
- Christopher W. Totten, *An Architectural Approach to Level Design*, 2nd ed. (2019): symbol rules, advertising modes, weenies, lighting for guidance and lighting–affordance inversion, cue redundancy, prospect–refuge height cues.
- Scott Rogers, *Level Up! The Guide to Great Video Game Design* (2010 text): enemy tells, boss vulnerable states, hazard design, squint test, KYSS icons, character visibility, diegetic status.

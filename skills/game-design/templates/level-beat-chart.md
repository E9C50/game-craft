# Level Design Brief + Beat Chart (template)

Fill this in before building geometry. Keep it updated through graybox and playtests; it is a living document. Guidance: [references/08-level-design.md](../references/08-level-design.md). Review with [checklists/level-review.md](../checklists/level-review.md).

> Originality: the layout, set pieces and landmarks must be original. Reference games only for principles (e.g., "compress-then-reveal like a cathedral nave"), never for floor plans.

---

## 1. Identity

| Field | Value |
|---|---|
| Level name / file code | e.g., `Sunken Archive` / `arc01` |
| Position in game | World __ / Level __ of __ ; before: ____ ; after: ____ |
| Target play time | __ min (graybox walk time × ~2 = __ min) |
| Camera / perspective | 2D side / top-down / 3rd person / 1st person / iso |
| Version / date / owner | |

## 2. Purpose and player experience

| Question | Answer (one sentence each) |
|---|---|
| What does the player **do** here? | |
| What does the player **learn** here? | |
| What should the player **feel**? (awe, dread, triumph, curiosity…) | |
| Dominant goal (Escape/Survive · Explore · Educate · Moral choice) | |
| Signature moment (the thing they'll remember) | |
| Story beat carried by this level | |
| Theme / setting (optionally two blended themes) | |

## 3. Mechanics subset

| Element | Status here (new / practiced / twisted / tested / absent) | Where (beat #) |
|---|---|---|
| Core verb: | | |
| Mechanic: | | |
| Hazard: | | |
| Enemy type: | | |
| Ability key / tool: | | |

Rule check: 1–3 **new** elements max; each new element reaches "tested" before the level ends or is scheduled for the next level.

## 4. Metrics sheet (engine units)

| Metric | Value | Geometry standard derived |
|---|---|---|
| Avatar width / height | | Door width __, door height __ |
| Walk / run speed | | Corridor length budget __ |
| Jump height / distance (max) | | Comfortable gap __, tense gap __, impossible gap __ |
| Crouch height | | Vent / crawlspace __ |
| Reach / climb height | | Ledge __, climbable wall __ |
| Cover heights | | Half cover __, full cover __ |
| Enemy sight / hearing range | | Sightline lengths __ |
| Narrow space width (~2 avatar widths) | | |
| Default corridor width | | |

## 5. Structure

- Topology: linear · labyrinth · maze · hub-and-spoke · open · metroidvania segment · arena
- Why this topology serves the goal:
- Locks and keys (show every lock before its key):

| Lock | Where first seen (beat #) | Key | Where obtained (beat #) | Type (1→1, N→1, 1→N ability, consumable) | Sequence-break guard |
|---|---|---|---|---|---|
| | | | | | |

- Shortcuts / one-way drops:
- Landmark(s) (weenie) and where they are visible from:
- Districts / zones and their distinct gameplay:

### Flow diagram

```mermaid
flowchart LR
    S["Start (refuge)"] --> B1["Beat 1"]
    B1 --> B2["Beat 2"]
    B1 -.sightline.-> LM["Landmark"]
    B2 --> H{"Node / hub"}
    H --> K["Key branch"]
    K --> H
    H -->|"lock seen early"| BOSS["Final test"]
    BOSS --> R["Reward / vista"]
```
Legend: solid = walkable, arrow label = gate/one-way, dotted = sightline only.

## 6. Beat chart (one row per space or encounter, in critical-path order)

Intensity: 1 = rest, 2 = light, 3 = moderate, 4 = high, 5 = climax. Teaching stage: Intro / Develop / Twist / Test / — . Space size: Narrow / Intimate / Prospect.

| # | Space name | Size | Activity / objective | Intensity (1–5) | New element *(italics)* | Teaching stage | Guidance cue (landmark, light, sound, signifier) | Reward | Story hook (evocative / staging / embedded / resource) | Checkpoint before? | Est. min |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | | | | |
| 2 | | | | | | | | | | | |
| 3 | | | | | | | | | | | |
| 4 | | | | | | | | | | | |
| 5 | | | | | | | | | | | |
| 6 | | | | | | | | | | | |
| 7 | | | | | | | | | | | |
| 8 | | | | | | | | | | | |

### Intensity curve

Sketch or chart beat # vs intensity. Target shape: overall rise with dips after each peak; reward/vista in the falling action after the climax.

```mermaid
xychart-beta
    title "Intensity by beat"
    x-axis [1, 2, 3, 4, 5, 6, 7, 8]
    y-axis "Intensity" 0 --> 5
    line [1, 2, 3, 1, 3, 4, 2, 5]
```

### Beat chart audit

- [ ] No two adjacent high-intensity beats without a rest/vista/story beat
- [ ] New elements spread out, not clumped
- [ ] No identical beats back-to-back (same enemy mix + same space size + same activity)
- [ ] Every enemy has its counter tool available beforehand
- [ ] Checkpoint before every intensity 4–5 beat
- [ ] Palette / lighting / music vary across beats

## 7. Encounter cards (one per combat or major challenge beat)

| Field | Value |
|---|---|
| Beat # / purpose (teach, practice, twist, test) | |
| Entry refuge (what player sees from it) | |
| Prospect size and cover layout | |
| Secondary refuges / flanks / height options | |
| Enemy roster + combinations (e.g., blocker + shooter) | |
| Spawn points, timing, telegraphs | |
| Resources available (health, ammo, pickups) | |
| Exit framing (light/contrast readable from entry) | |
| Fail state and retry point | |
| Tuning notes from playtests | |

## 8. Environmental storytelling hooks

| Zone / beat | Narrative space type | Hook (vignette, prop, decal, illusional narrative) | Optional or critical? |
|---|---|---|---|
| | | | |

## 9. Asset schedule (hand-off to art after graybox lock)

| Qty | Type (kit piece, prop, landmark, decal, light, SFX) | Asset name | Location (beat #) | Priority (sightline polish first) |
|---|---|---|---|---|
| | | | | |

## 10. Playtest plan and log

| Round | Build stage (graybox / lit graybox / art) | Testers (#, profile) | Questions to answer | Observed issues (hesitations, wrong turns, deaths, missed cues) | Fix | Status |
|---|---|---|---|---|---|---|
| 1 | | | | | | |

---

## 11. Campaign beat chart (multi-level view)

Columns = levels in play order. Italicize new introductions. Audit horizontally.

| Row | L1 | L2 | L3 | L4 | L5 | L6 |
|---|---|---|---|---|---|---|
| Name / file code | | | | | | |
| Objective | | | | | | |
| Story beat | | | | | | |
| Play style / dominant goal | | | | | | |
| Structure (linear/hub/open…) | | | | | | |
| Est. time (min) | | | | | | |
| Time of day / palette | | | | | | |
| Enemies / bosses | | | | | | |
| Mechanics | | | | | | |
| Hazards | | | | | | |
| Power-ups / unlocks / ability keys | | | | | | |
| Economy (income vs. spend) | | | | | | |
| NPCs | | | | | | |
| Bonuses / secrets | | | | | | |
| Music / mood | | | | | | |
| Peak intensity (1–5) | | | | | | |

Campaign audit:
- [ ] 2–3 new elements per level; none clumped late
- [ ] Each mechanic/system appears in ≥3 levels (else cut or repurpose)
- [ ] Full toolkit available by ~75% of the game
- [ ] Consecutive levels differ in play style, palette, music or structure
- [ ] Mood/activity shifts roughly every 15–20 minutes of play
- [ ] Bonuses vary in type

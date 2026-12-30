# Level Design

[Frameworks](#frameworks) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Estimates](#numbers-and-rules-of-thumb) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

Use this module to turn a design request ("make a forest level", "add a boss arena", "the castle feels confusing") into a level that has a purpose, reads clearly, teaches what it needs to, paces its intensity, and can be built and tested cheaply before art arrives. It covers what a level is *for*, spatial vocabulary (size, prospect/refuge, figure-ground), wayfinding, macro structure (linear, hub, open, lock-and-key, metroidvania gating), pacing with beat charts, teaching through space, combat and encounter spaces, metrics-driven geometry, the graybox → playtest → art workflow, multiplayer maps, and environmental storytelling hooks. Deliverables: a level brief, a flow diagram, a beat chart ([template](../templates/level-beat-chart.md)), a metrics sheet, a graybox, and a review pass ([checklist](../checklists/level-review.md)). Layouts must be original: study other games' levels for principles (why a reveal works), never copy their floor plans or set pieces.

---

## Key ideas

1. **A level is a communication device, not a container.** It exists to change player behavior (teach, gate, challenge), carry meaning, and add information to space (Totten ch.2). Build no room without a stated player goal.
2. **Three equal pillars:** it must *function* (collision, metrics, scripts), be *usable* (navigable, readable, teaches indirectly), and *delight* (fear, awe, triumph, grief). Chasing one pillar yields a pretty death trap or a sterile box (Totten ch.1).
3. **The player's avatar is the ruler.** Doors, corridors, ledges, gaps and cover heights all derive from character metrics; lock the metrics (and the 3Cs) before building levels, because later changes ripple through every map (Rogers Level 5; Totten ch.2–3).
4. **Space is felt relative to the previous space.** Tight-then-open, dark-then-light, low-then-high creates the emotional punch; constant intensity flattens it (Totten ch.4).
5. **Keep the mission separate from the space.** The *mission* is the graph of tasks and challenges; the *space* is the geometry. Design both, then map one onto the other (Adams & Dormans ch.10).
6. **Players navigate by what they can see and recognize.** Landmarks, contrast, light and consistent symbols beat arrows and text. When a cue is missed, add more channels rather than more words (Totten ch.3–5; Norman ch.1, 4).
7. **Show the lock before the key.** Players who have seen the obstacle understand the key when they find it and feel clever returning (Adams & Dormans ch.11; Rogers Level 12).
8. **Teach in four beats:** introduce safely → develop with stakes → twist → test under pressure, one new idea per scene (Totten ch.8; Adams & Dormans ch.10; Rogers Level 12).
9. **Pace with contrast.** Alternate intense beats with rest, vistas and story; put a checkpoint before every big beat (Totten ch.3; Rogers Level 9).
10. **Enemies and lighting are architecture too.** A turret blocks a route like a wall; light pulls movement; shadow hides threats or offers stealth (Totten ch.4, 6).
11. **Graybox first, art last.** Iterate layout cheaply with silent playtests until macro changes stop; only then lock geometry for art (Totten ch.2–3; Rogers Level 9).
12. **Looks reachable = reachable; looks dangerous = dangerous.** Any visual promise the level does not keep breaks trust (Rogers Level 9; Norman ch.1).

---

## Frameworks

### 1. Level purpose and experience goals

| Model | Use it to | Notes / failure mode |
|---|---|---|
| **Three LD goals** (Totten ch.2): adjust behavior, transmit meaning, augment space | State what this level must make the player *do*, *understand*, and *notice* | Fails as "LEGO-box" improvising: rooms with no goal |
| **Four level goals** (Rogers Level 9): Escape/Survive, Explore, Educate, Moral choice | Pick the dominant goal; it sets pacing and camera freedom | Mixing all four equally yields no identity |
| **Hierarchy** (Rogers Level 9): World → Level → Experience → Moment-to-moment | Design top-down: a theme for the world, a goal for the level, set-piece experiences inside it, then moment-to-moment verbs | Skipping the "experience" tier gives levels with no memorable set piece |
| **Gameplay narrative** (Totten ch.9) | Write the level as a play-by-play: verbs, camera, branches, light/mood, intended emotion per beat | Plot summaries alone don't tell builders what the player does |

Themes: common settings (fire/ice, sewer, factory, haunted) become fresh when you combine two unexpected ones (Rogers Level 9). Keep any blended theme legible.

### 2. Spatial vocabulary

**Figure-ground / form-void** (Totten ch.4): solid masses carve the walkable "ground" into readable rooms and plazas; in 3D, add and subtract volumes to make alcoves, secrets and sniper niches. Clutter that ignores negative space reads as noise.

**Three size types** (Totten ch.4):

| Size | Definition | Feels like / use for | Watch out |
|---|---|---|---|
| **Narrow** | ~2 avatar widths | Scarcity, claustrophobia, bottlenecks, horror, stealth vents | Camera snags; tedium if long |
| **Intimate** | Comfortably sized to avatar metrics | Safe hubs, tutorials, fair arenas; predator-stealth perches sized to *hero* mobility, not enemies | Can feel bland without contrast |
| **Prospect** | Open, exposed | Boss arenas, vantage, agoraphobia, tactical choice | Pure open space bores and exposes too much |

**Prospect–refuge** (Totten ch.6): people like to see without being seen. Chain *primary refuge* (enclosed, lower ceiling, dimmer, safe) → *prospect* (open, bright, exposed) → visible *secondary refuge* across it. This loop is the backbone of stealth, cover shooters, and horror tension.

**Dualistic height** (Totten ch.6): height with a railing or parapet feels safe and advantageous; height without barriers and with downward converging lines feels perilous.

**Arrivals and genius loci** (Totten ch.4): compress before you reveal. Give gameplay nodes a strong sense of place (light, scale, sound) and keep circulation quieter. Preview a key landmark early, frame it through a portal, and reveal it at a dynamic three-quarter angle rather than flat-on (Totten ch.1, 4).

### 3. Wayfinding and signposting

| Tool | How to apply | Source |
|---|---|---|
| **Weenies / landmarks** | Place a distinctive, visible goal object; color and value contrast beat raw height. Put weenies at loop exits and on long approaches | Totten ch.4; Rogers Level 9 |
| **Lynch's five elements** | Landmarks (orientation and progress), paths, nodes (decision points), edges (abrupt walls vs. gradual transitions), districts (distinct art *and* distinct gameplay) | Totten ch.4 |
| **Light and color** | Brighter/warmer/complementary on the main path, refuges and exits; dimmer/cooler/analogous on side paths. Light at a junction pulls movement | Totten ch.5–6 |
| **Shadow** | Perpendicular shadow bands set rhythm; parallel converging shadows lead the eye; dark alcoves seen from light telegraph ambush | Totten ch.6 |
| **Squint test** | Blur your eyes at a screenshot: the brightest route should be the intended one | Rogers Level 9 |
| **Signifiers vs. affordances** | The *affordance* is what can be done; the *signifier* is the perceivable cue saying where/how. Ledges, breakables and grapple points need consistent signifiers; barriers need visible anti-affordances (rubble, railings), never invisible walls | Norman ch.1, 4; Rogers Level 9 |
| **Constraints** | Stack physical (geometry), cultural (red = danger), semantic (situation meaning) and logical (2 of 3 sockets filled) constraints so the solution is the obvious remaining option | Norman ch.4 |
| **Symbol rules** | Interactive things must look *unlike* scenery and be *repeated consistently* so players build literacy | Totten ch.5 |
| **Information states** | *Certainty* (repeatable patterns like save room → boss), *risk* (uncertain outcome with legible clues), *uncertainty* (no cues). Aim for risk; avoid featureless T-junctions | Totten ch.5 |
| **3D audio** | Positional sounds guide, warn, and turn threats into acoustic barriers; 2D (non-positional) sound sets global mood | Totten ch.13 |

**Advertising a new symbol** (Totten ch.8, after Bogost): *demonstrative* (a safe scripted demo shows it), *illustrative* (context pairs symbol with outcome), *associative* (once learned, the symbol alone suffices; only then may you subvert it).

### 4. Macro structure

**Mission vs. space** (Adams & Dormans ch.10): sketch the mission as a graph of challenges (with optional and mutually exclusive branches), then the space. Fusing them ("the dungeon is the mission") is fast to build but repetitive in pacing.

| Topology | Shape | Best for | Fails when | Source |
|---|---|---|---|---|
| **Linear / alley** | One path, bottlenecks, guaranteed triggers | Tight pacing, authored story, set pieces | It becomes a "long hallway" with no choice; add reward-bearing dead-end "fingers" | Rogers Level 9; Totten ch.4, 10 |
| **Labyrinth** | Single winding path | Meditative, story pacing | Players want agency | Totten ch.4 |
| **Maze** | Branches and dead ends | Risk/reward, exploration | Identical halls; dead ends with no payoff | Totten ch.4 |
| **Hub-and-spoke** | Safe hub with portals to spokes | Mixed biomes, unlock ladders, less backtracking | Hub has no function besides doors | Totten ch.4; Adams & Dormans ch.11 |
| **Open / island** | Many approaches, bypassable events | Sandbox, multi-playstyle | No landmarks or goals; empty districts | Rogers Level 9; Totten ch.4 |
| **Rhizome / fast travel** | Any node to any node | Cutting open-world tedium | Unlocked too early, kills discovery | Totten ch.4 |

Many games alternate: linear dungeons around open hubs (Rogers Level 9). Open worlds stay legible with repeated building types and gradually expanding boundaries (Totten ch.5, 10).

**Lock-and-key topologies** (Adams & Dormans ch.11):

| Pattern | Effect | Guard against |
|---|---|---|
| `1 key → 1 lock` | Pulls a specific lock forward in a non-linear space | Key found before lock is seen |
| `N keys → 1 lock` | Parallel choice of order | Player unsure how many remain (show the count) |
| `1 key → N locks` (abilities: double jump, grapple) | Metroidvania gating, revisits, bonus areas | Sequence breaks past bosses; add secondary locks |
| Consumable keys (small keys, ammo, lockpicks) | Resource tension | Deadlock: guarantee renewable supply or permanent unlocks |
| Dynamic lock | Key gathering via a small tunable economy loop | Over-complexity; use where difficulty scaling matters |

**Metroidvania gating** (Totten ch.10; Adams & Dormans ch.11): code each gate to its tool with a consistent look (block type or metric gap only the new ability clears), leave visible "uncertainty nodes" (unreachable ledges) to drive return trips, and add shortcut nodes that connect distant paths, often an obstacle going up and a drop-down shortcut back (Totten ch.4, "Steiner points").

**Diagrams** (Totten ch.2, 4):
- **Molecule / proximity diagram:** nodes = beats, spawns, size changes; edges = walk (solid), one-way (arrow), main route (thick), sightline only (dotted). One molecule can yield several floor plans; it is not a floor plan.
- **Lock-and-key spine graph** (after Mark Brown's "Boss Keys"): entrance → exit spine, locks on the spine, keys on branches. Quantifies linearity and explorable space, but hides distance, elevation and sightlines; pair it with plans and sections.

### 5. Pacing

| Tool | How | Source |
|---|---|---|
| **Callout map** | Mark intense beats (fights, puzzles, bosses, reveals) on the full map; spread them; put quiet circulation, vistas, meditative or story spaces between; checkpoint before each | Totten ch.3 |
| **Beat chart** | Table with one column per level/beat and rows for objective, story beat, play style, time, palette/time of day, enemies, mechanics, hazards, rewards, music. Italicize new introductions; audit across rows for clumping and sameness | Rogers Level 4, 9 |
| **Intensity curve** | Plot intensity per beat; rising overall with dips; reward placed in the falling action after a climax | Totten ch.3, 9 |
| **Tartans / rhythm** | Nest macro rhythm (dungeons, landmarks) over micro loops (side rooms, collectibles); repeated column spacing, floor patterns and music meter set expectations | Totten ch.13 |
| **Reward spaces** | Reward vault, rewarding vista, meditative space, narrative stage | Totten ch.7 |
| **Denial techniques** | Brief glimpse through a slit (Zen view), 120° obtuse corners, layered walls/fences keeping the goal visible, nested layers concealing pockets | Totten ch.7 |

**Disagreement: is traversal dead time?** Rogers holds that walking is never gameplay and long empty stretches must go (Level 5, 9); Totten deliberately schedules quiet circulation and meditative spaces as contrast (ch.3, 4, 7). Reconcile: rest beats are required, but they must carry something (a vista, a story hook, a landmark reveal, a choice). Unexplained long walks with nothing to perceive are filler.

### 6. Teaching through levels

| Model | Steps | Source |
|---|---|---|
| **Kishotenketsu tutorial** | Introduce safely → develop with stakes → twist (combine/invert) → final exam under pressure; `1 scene = 1 new mechanic`, with practice scenes between | Totten ch.8 |
| **Kihon → Kumite** | Single-skill unavoidable test → drilled repetition → choreographed combination → free-form unpredictable test (often a boss) | Adams & Dormans ch.10 |
| **Music of Mechanics ramp** | Movement + safe pickups → mechanic A alone → B alone → A+B → add hazard → introduce enemies cleanly → enemies + hazards (let players lure foes into traps) → twist an established rule | Rogers Level 12 |
| **Skill atoms** | Action → simulation → feedback → updated model; every state change must be visibly signaled; keep early skill trees deep and narrow | Adams & Dormans ch.10 |
| **Four-step item intro** | Hear about it → see it carried → watch it used → use it | Rogers Level 13 |

All four sequences agree: isolate, then combine, then subvert, then test. Use Totten's for scene-level layout, Rogers' for ordering a level's element list, Adams & Dormans' for campaign-level skill progressions. Constructivist learning needs cheap retries, so a checkpoint belongs just before each major test (Totten ch.5).

### 7. Combat spaces and encounters

- **Prospect–refuge encounter** (Totten ch.3, 6): start at an elevated or recessed refuge with a railing from which the player can scan threats, cover and exit; size the open prospect to tune danger; give visible secondary refuges and flanks; frame the exit with light/contrast readable from the entry.
- **Enemies as architecture** (Totten ch.4, 11): hostile placement blocks or channels routes dynamically. A "shrinking fortress" of advancing foes turns a wide room psychologically narrow.
- **Enemy combinations** (Rogers Level 11): pair complementary behaviors (blocker + shooter, big chaser + flyers, teleporter + chaser, guard + bomber); crowds may surround but only one or two attack at once.
- **Combat pace levers** (Rogers Level 10): cover density, health model and sightline length set the rhythm. Regenerating health suits linear cover-to-cover pacing; finite scavenged health suits non-linear exploration and risk branches (Totten ch.6).
- **Ambush fairness:** telegraph via dark alcoves, sound, or visible spawn points; never a silent instant kill (Totten ch.6; Rogers Level 11; Norman ch.4).
- **Boss arenas** (Rogers Level 11): circular/linear, vertical multi-tier, destructible, chase, or puzzle bosses beaten with the environment; keep both actors framed and respawn the player with boss state handled fairly.
- **Testing rooms** (Rogers Level 9): build a non-shipping *combat arena* (spawner + cover) and a *playground* (jump heights, slopes, hazard timing) before real levels. Totten's equivalent is the "toy box" (ch.3).

### 8. Multiplayer map principles

- **Jacobs' four generators of emergence** (Totten ch.12): mixed-use spaces, short distances between functions, niches for different classes and playstyles, capacity for crowd density. Separating functions across empty sprawl kills interaction.
- **Readability tier** (Totten ch.3): *single-scan* rooms (understand at a glance) for casual audiences; *multi-scan* rooms (peeking, layered cover) for competitive ones.
- **Loops over dead ends**; symmetrical bases across a shared contested middle for team objective modes; tiered perches with counter-routes (Totten ch.12).
- **Spawns by mode** (Totten ch.12): compact and defensible near weapons for deathmatch; safe planning rooms for co-op horde; risk/reward spawn choice for battle royale.
- **Fair access** (industry practice): on symmetric maps, check that travel time from each spawn to each objective and power position is roughly equal; on asymmetric maps, document which side each feature favors and why.
- **Anti-grief** (Rogers Level 14; Totten ch.12): plan against spawn camping and griefing in the layout, not only in rules.

### 9. Environmental storytelling hooks

Detailed craft lives in [09-narrative-design.md](09-narrative-design.md); level designers own the hooks:
- Tag each zone as **evocative** (familiar setting sets tone), **staging** (a set for scripted or background drama), **embedded** (clues, graffiti, reliefs), or **resource-providing** (props that fuel emergent stories) (Totten ch.9, after Jenkins).
- **Vignettes:** cause + interruption + exit trail built from reusable props (Totten ch.9).
- **Illusional narrative:** show state A, turn a corner, show state B; the player's mind fills the event (Rogers Level 9).
- **Material arc:** warm/clean home → harsh middle → corrupted climax, at world or level scale (Totten ch.9).
- **Three story audiences** (Rogers Level 3): active story players, lore divers (optional logs off-path), skippers (the level itself must still convey the beat).

---

## How to do it

### Procedure A: Write the level brief (before any geometry)
1. **Purpose:** one sentence each on what the level makes the player *do*, *learn*, *feel*.
2. **Dominant goal** (escape, explore, educate, moral) and target duration.
3. **Mechanics subset:** list what's available; mark the 1–3 new elements introduced here (Rogers Level 4; Adams & Dormans ch.11).
4. **Structure choice:** linear, hub, open, maze, metroidvania segment; justify against the goal.
5. **Signature moment:** the one set piece or reveal players should remember.
6. **Constraints:** metrics, camera, platform, budget (unique asset count), streaming boundaries.
7. Output: the brief section of [level-beat-chart.md](../templates/level-beat-chart.md).

### Procedure B: Lock metrics and build test rooms
1. Record avatar metrics in engine units: width, height, walk/run speed, jump height and distance, reach, crouch height, sight/hearing ranges of enemies (Totten ch.2; Rogers Level 5).
2. Derive geometry standards: door, corridor, cover heights (full/half), ledge, gap (comfortable / tense / impossible), stair rise, vent size.
3. Build a reference gauge (avatar box + door + wall pieces) to check scale between modeling tools and engine (Totten ch.2).
4. Build a playground (traversal) and combat arena (encounters) that never ship (Rogers Level 9; Totten ch.3).
5. Output: metrics sheet (table in the template).

### Procedure C: Diagram the level
1. List the "building program": required spaces, beats, spawns, size transitions, locks and keys (Totten ch.2, 4).
2. Draw the mission graph (challenges, dependencies, optional and exclusive branches) (Adams & Dormans ch.10).
3. Draw the molecule diagram with typed edges and shortcut nodes.
4. Draw the lock-and-key spine; check that each lock is visible before its key.
5. Derive 2–3 floor-plan options; pick by goal fit. Draw *plan and section* (vertical cut) for any 3D level; plan-only design flattens verticality (Totten ch.2).
6. Optional: paper prototype on grid paper (1 square = 1 hero unit) with a legend: start, spawns and aggro radii, doors, switches, chests, hazards, landmarks, secrets (Rogers Level 9).

Text format for a flow diagram (render with Mermaid if useful):
```mermaid
flowchart LR
    S["Start: refuge ledge"] --> A["Courtyard: intro mechanic"]
    A --> B["Narrow tunnel: practice"]
    A -.sightline.-> L["Landmark tower"]
    B --> C{"Hub plaza"}
    C --> K["Key branch: twist room"]
    K --> C
    C -->|"locked gate (seen early)"| D["Arena: test"]
    D --> R["Vista + reward"]
    R -->|"one-way drop shortcut"| C
```

### Procedure D: Beat chart and pacing pass
1. Break the level into beats (one per space or encounter). For each: space size type, activity, intensity 1–5, new element, teaching stage, reward, checkpoint, guidance cue, story hook, estimated minutes.
2. Plot intensity; ensure dips after peaks and a rising overall shape (see [04-difficulty-and-pacing.md](04-difficulty-and-pacing.md)).
3. Audit (Rogers Level 9): new elements clumped? identical beats back-to-back? palette/music/time-of-day monotony? enemy without a counter available? an element used fewer than ~3 times?
4. Place checkpoints before every callout beat (Totten ch.3).
5. For a campaign, build the multi-level beat chart (levels as columns) and audit horizontally.

### Procedure E: Graybox
1. Block out with simple collision and flat color swatches (one color per role: walkable, climbable, hazard, interactive) (Totten ch.2–3).
2. Keep floors flat except deliberate ramps and stairs; remove non-gameplay realism (Rogers Level 9).
3. Place landmarks, rough key lighting and placeholder audio early; mood and guidance are testable in graybox (Totten ch.6).
4. Walk the critical path unobstructed and time it; multiply by ~2 for a play-time estimate (Rogers Level 9).
5. Try to break it: sequence breaks, stuck spots, playing backwards, out-of-bounds (Rogers Level 9).

### Procedure F: Silent playtest loop
1. Use target-audience players who have not seen the level; give only the brief players would get (Totten ch.3).
2. Observe silently: no explaining, no rescuing. Log hesitation points, wrong turns, deaths, missed cues; death/position heatmaps help (Totten ch.3).
3. For each missed cue, add at least two more modalities (light + sound + motion) rather than a text prompt (Totten ch.3; Norman ch.1).
4. Ask "why" until you reach a design cause; "players didn't notice" is not a root cause (Norman ch.5).
5. Small rounds (around 5 testers), fix, re-test with fresh players (Norman ch.6). Repeat until macro layout edits stop. Details: [14-playtesting.md](14-playtesting.md).

### Procedure G: Guidance, lighting and art pass
1. Lighting-for-guidance pass: assign value/temperature by role (main path, refuges, exits vs. side paths); carve shadow pockets for stealth/ambush (Totten ch.6).
2. **Panic test:** would a stressed player following light and cover land in safety, not a kill zone? Fix inversions (Totten ch.6).
3. Hand off an asset schedule (`Qty | Type | Asset | Location`) to art (Totten ch.2); art polish goes first on high-traffic sightlines (Totten ch.10).
4. Re-test after art: organic meshes can introduce snags and silhouette mismatches that boxy grayboxes hid (Totten ch.3). Art and lighting detail: [../../game-art/references/06-environment-design.md](../../game-art/references/06-environment-design.md), [../../game-art/references/10-lighting-and-mood.md](../../game-art/references/10-lighting-and-mood.md).

### Procedure H: Design an encounter
1. Define encounter purpose: teach, practice, twist, or test (tie to the beat chart).
2. Draft an encounter card: entry refuge, prospect size, cover layout, secondary refuges, exit framing, enemy roster and combinations, spawn timing/telegraphs, flank routes, height options, resources available, fail/retry point.
3. Pick health/resource model alignment (regen → linear cover; finite → explore and scavenge) (Totten ch.6).
4. Check readability from the entry: goal, threats, and at least two routes visible (Totten ch.3).
5. Test in the combat arena, then in place.

### Procedure I: Teach a new mechanic through space
1. **Introduce:** a safe space where the mechanic is the only way forward and failure costs nothing (or a demonstrative scripted demo).
2. **Develop:** same mechanic with mild stakes (a gap over a shallow pit).
3. **Twist:** combine with a known mechanic or invert its use.
4. **Test:** a pressured exam (enemies, timer, chase) right after a checkpoint.
5. Deliver any text as short, function-first, in-world where possible (Totten ch.8). Onboarding detail: [10-onboarding-and-ux.md](10-onboarding-and-ux.md).

### Procedure J: Build order across a game
- **Disagreement:** Totten recommends building a representative mid-game level first and the first level *last*, once you know what players intuit (ch.3); for metroidvanias with linear upgrade chains, build in order. Rogers suggests building the training level first while eyes are fresh, or weaving teaching across the whole game (Level 9).
- **Use:** for systemic or action games, prototype a mid-game level first, but schedule the opening level's final pass late. For tightly chained progression, build in order.

---

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Players get lost / wander | No visible landmark; weak contrast on main path; featureless junctions | Add a high-contrast weenie; squint-test and relight; give each branch a visible hint of what lies ahead (Totten ch.4–5; Rogers Level 9) |
| Players miss the critical interactable | Signifier blends with scenery; single-channel cue | Make it unlike scenery and consistent; add 2 more modalities (Totten ch.3, 5; Norman ch.1) |
| Players walk into a kill zone | Lighting/visual promise inverted (bright = danger) | Move light and warmth to refuges; mark danger with harsh, jagged cues (Totten ch.6) |
| "Boring", sterile arena | Bare open box with cover blocks; no height, no refuge chain | Add prospect–refuge chain, verticality, flanks, secondary refuges (Totten ch.3, 6) |
| Fatigue / slog | Back-to-back high-intensity beats | Insert rest, vista, story beat; re-plot intensity curve (Totten ch.3) |
| Long dull walk | Traversal without content | Shorten, add a reveal/vista/choice, or add a shortcut (Rogers Level 9) |
| Players stuck on a puzzle | Key seen before lock; too many open problems | Show lock first; cap concurrent problems; add layout clues (Adams & Dormans ch.11; Totten, Pruett interview) |
| Sequence break skips boss | `1→N` ability key opens a path around a lock | Add secondary lock or nest an `N→1` gate (Adams & Dormans ch.11) |
| Softlock with no keys left | Consumable keys without renewable supply | Respawning supply or permanent unlocks (Adams & Dormans ch.11) |
| Tedious backtracking | Linear mission in an open map; unchanged revisits | Hub-and-spoke, shortcuts; after repeated visits change enemies/loot/state (Adams & Dormans ch.11; Rogers Level 9) |
| Difficulty spike early | Mechanic tested before it was introduced and practiced; kitchen-sink first level | Re-sequence with introduce → develop → twist → test; cut first-level scope (Totten ch.3, 8) |
| Unfair deaths | Blind jumps, silent ambushes, no reaction time | Remove leaps of faith; telegraph via sound/light/sightline (Totten ch.4; Rogers Level 9) |
| Open world feels empty | Landmarks without distinct district gameplay | Give each district unique activities/NPCs, not only art (Totten ch.4) |
| MP map is dead or one-sided | Separated functions, long rotations, unequal access | Mixed-use nodes, shorter loops, check spawn-to-objective times (Totten ch.12; industry practice) |
| Level looks broken after art | Art changed collision silhouettes | Re-test metrics and snags post-art (Totten ch.3) |

---

## Checklist

Quick pass (full version: [checklists/level-review.md](../checklists/level-review.md)):
- [ ] Brief states purpose (do/learn/feel), dominant goal, new elements, signature moment.
- [ ] Geometry follows the metrics sheet; plan *and* section exist for 3D.
- [ ] Mission graph and space drawn separately; every lock visible before its key.
- [ ] A landmark is visible from the start and from each major node.
- [ ] Main path passes the squint test; no invisible walls; reachable-looking things are reachable.
- [ ] Each new mechanic follows introduce → develop → twist → test.
- [ ] Intensity curve has rests; checkpoint before every major beat.
- [ ] Encounters start from a refuge with readable threats, cover and exit.
- [ ] Silent playtest done with fresh players; missed cues fixed with added channels.
- [ ] Post-art re-test done.

---

## Numbers and rules of thumb

All are heuristics from the sources; validate by playtest.

| Rule | Value | Source |
|---|---|---|
| Narrow (claustrophobic) corridor | ~2 avatar widths | Totten ch.3–4 |
| Default 3D corridor on grid map | ~5 hero-width squares (1 + 2 each side) | Rogers Level 9 |
| Map grid | 1 square = 1 hero unit | Rogers Level 9 |
| Jump gaps | Allow takeoff up to ~half a jump early; add ~0.5–1 jump of landing buffer | Rogers Level 5 |
| Play-time estimate | ~2 × unobstructed walk time of the critical path | Rogers Level 9 |
| Emotional shift | Change mood/activity every ~15–20 min | Rogers Level 9 |
| New elements per level | 2–3 new mechanics/enemies/rewards | Rogers Level 4 |
| Full toolkit unlocked | By ~75% of the game | Rogers Level 4 |
| Minimum reuse | A mechanic/system used ≥3 times, else cut or repurpose | Rogers Level 9 |
| Revisits | Beyond ~2 visits, change the area (enemies, loot, state) | Rogers Level 9 |
| Teaching density | 1 scene = 1 new mechanic, plus practice scenes | Totten ch.8 |
| Missed cue | Add ≥2 extra modalities | Totten ch.3 |
| Tutorial text | Under ~8 words per step | Totten, Stegman interview |
| Adventure puzzles | ≤3 open problems at once | Totten, Pruett interview |
| Layered denial | ~3 rooms escalating simple → medium → hard | Totten ch.7 |
| Curiosity corners | 120° obtuse turns invite peeking more than 90° | Totten ch.7 |
| Look-alike controls | 3+ identical switches/levers in a row cause mapping errors; differentiate by shape/color/position | Norman ch.4 |
| Playtest round | ~5 fresh testers, iterate, repeat | Norman ch.6 |
| Default player tendencies | Drawn to open over constricted space; tendency to follow the right-hand wall | Totten, Grimsby interview |
| Composition | Rule of thirds for focal landmarks | Totten ch.5 |

---

## Genre notes

| Genre | Guidance |
|---|---|
| **2D platformer** | No leaps of faith (target is visible before the jump); fair projectile reaction time; consistent jump metrics; dense checkpoints; isolate one mechanic per screen before combining (Totten ch.4, 8; Rogers Level 5) |
| **3D action / adventure** | Linear dungeons around open hubs; elevation maps and sections; blob shadow under the avatar for jump reading; camera-friendly corridors (Rogers Level 5, 9; Totten ch.4) |
| **FPS single-player** | Regen health → linear cover pacing; eye-level sightlines, colored weenies, leading shadows (Totten ch.4, 6) |
| **FPS multiplayer** | Loops, few dead ends, compact defensible spawns, symmetric bases around a multiuse middle, tiered perches; multi-scan rooms for competitive (Totten ch.3, 12) |
| **Stealth** | Refuge → prospect → secondary refuge loops; shadow pockets; corners and vents as tools; stealth built on waiting plus short bursts, not endless slow walking (Totten ch.6; Rogers Level 5) |
| **Survival horror** | Finite resources, narrow halls, dark negative space, shrinking-fortress threats; break your own patterns occasionally so safe-seeming spaces stay tense (Totten ch.4, 6, 10) |
| **Metroidvania** | Build along the upgrade chain; tool-coded gates; visible unreachable ledges; drop-down shortcuts; guard bosses from ability sequence-breaks (Totten ch.3, 10; Adams & Dormans ch.11) |
| **Open world** | Lynch elements, contrasting landmarks, overview vantage points, repeated building types, districts with distinct gameplay, gradually expanding boundaries (Totten ch.4–5, 10) |
| **Puzzle / adventure** | Show door before key; puzzle dependency chart; obvious clues; don't mix "what to do" puzzles with hard execution (Rogers Level 12; Totten ch.2 and Pruett interview) |
| **Co-op horde** | Safe rooms for planning; dynamic enemy pacing on static geometry; cheap embedded lore (Totten ch.8, 11) |
| **Roguelite / procedural** | Handmade chunks assembled by rules; solution path first, branches second; turn recurring playtest pain into reusable spatial patterns (e.g., rooms with two exits to prevent traps) (Totten ch.11) |
| **Battle royale** | Varied niches across the map; risk/reward spawn choice; one persistent map builds familiarity (Totten ch.12) |

---

## Pitfalls

- **Building before deciding:** improvising rooms with no goal, metrics or diagram (Totten ch.2).
- **Copying real buildings:** real floor plans have too many doors and dead spaces for play (Totten foreword). Borrow experiential ideas, not plans.
- **Copying other games' layouts:** reference principles only; layouts and set pieces must be original (game-craft rule).
- **Plan-only 3D design:** no sections means no verticality (Totten ch.2).
- **Art before graybox:** locks bad layout behind expensive rework (Totten ch.2–3).
- **Kitchen-sink first level:** every mechanic at once overwhelms (Totten ch.3, 8).
- **Loud-loud-loud pacing:** no rests; excitement becomes a slog (Totten ch.3).
- **Sterile simplicity:** a bare box with cover blocks (Totten ch.3, 6).
- **Lighting that lies:** inviting light into kill zones (Totten ch.6).
- **Invisible walls and fake doors:** barriers and non-interactive look-alikes must read as such (Rogers Level 9; Norman ch.1).
- **Text band-aids:** floating prompts patching ambiguous geometry; fix the geometry first (Norman ch.1).
- **Unrewarded dead ends:** every finger needs a payoff, even a small one (Rogers Level 9).
- **Over-predictable patterns:** in horror, if threats never use a spawn type, players learn it is safe (Totten ch.10).
- **Hollow districts:** landmarks with nothing to do (Totten ch.4).
- **Rescuing playtesters:** helping hides the exact failures you need to see (Totten ch.3).
- **Unrealistic realism:** non-gameplay spaces built "because a real place would have them" (Rogers Level 9).
- **Overriding clarity for "immersion":** when comprehension is at risk, blunt readable cues beat diegetic purity (Totten, Pruett interview).

---

## Related modules

- [04-difficulty-and-pacing.md](04-difficulty-and-pacing.md): flow, difficulty and interest curves behind the beat chart.
- [07-game-feel.md](07-game-feel.md): character metrics, camera and controls that set geometry sizes.
- [09-narrative-design.md](09-narrative-design.md): environmental storytelling, quests, story beats.
- [10-onboarding-and-ux.md](10-onboarding-and-ux.md): tutorials, signifiers, information hierarchy.
- [14-playtesting.md](14-playtesting.md): running silent playtests.
- [../../game-art/references/06-environment-design.md](../../game-art/references/06-environment-design.md): modular kits, composition, set dressing.
- [../../game-art/references/10-lighting-and-mood.md](../../game-art/references/10-lighting-and-mood.md): lighting for guidance and mood.
- Template: [../templates/level-beat-chart.md](../templates/level-beat-chart.md) · Checklist: [../checklists/level-review.md](../checklists/level-review.md)

---

## Sources

- Christopher W. Totten, *An Architectural Approach to Level Design*, 2nd ed. (CRC Press, 2019), primary source; includes cited contributor interviews (Pruett, Grimsby, Stegman).
- Scott Rogers, *Level Up! The Guide to Great Video Game Design* (Wiley; text used is the 2010 edition).
- Ernest Adams & Joris Dormans, *Game Mechanics: Advanced Game Design* (New Riders, 2012), chapters 10–11 on missions, spaces, lock-and-key and learning.
- Don Norman, *The Design of Everyday Things*, revised ed. (Basic Books, 2013), on signifiers, constraints and design research.

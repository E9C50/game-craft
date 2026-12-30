# Narrative Design

[Frameworks](#frameworks) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Estimates](#numbers-and-rules-of-thumb) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

Use this module to decide **how much story a game needs, where it lives (cutscenes, dialogue, levels, systems), how it branches, and what it costs**, then produce the documents other disciplines build from: narrative brief, world bible, character sheets, quest tables, scripts and bark specs. The default stance: story serves play. It explains why the player's actions matter, gives an emotional label to the arousal the mechanics create, and never blocks the core loop. All settings, characters and plots must be original. Name existing games only to illustrate a principle, never as templates to copy.

---

## Key ideas

1. **Games answer three questions, not one.** Film answers "what happened?" A game must also answer "what do I do next?" and "why does it matter?" at all times (Heussner Intro).
2. **Pick a spot on the player-story ↔ game-story spectrum first.** That choice sets your tools, your budget and how much authorial control you keep (Skolnick ch.9; Schell ch.17; Sylvester ch.4).
3. **Align three things:** what the player wants, what the character wants, and what the verbs let them do. When these split, players act out of character ("desk jumping") and immersion breaks (Skolnick ch.9; Sylvester ch.4).
4. **Write the story last in the stack.** Build in this order: Fantasy → Actions → Economy → World → Story. The story is the most flexible layer, so it absorbs the quirks of the others (Schell ch.17).
5. **Conflict is the shared engine.** Someone wants something, *but* something blocks them. Every "but" should map to a gameplay obstacle (Skolnick ch.1; Schell ch.17).
6. **Do > Show > Tell.** Deliver story through play first, visuals second, words last. Push only what the player needs *now*. Let the curious pull the rest (Skolnick ch.5; Heussner ch.5; Sheldon ch.5).
7. **Branching costs multiply. Agency is mostly perception.** Choose the cheapest structure that still makes choices *feel* meaningful (Heussner ch.5; Sheldon ch.14; Schell ch.17).
8. **The environment is the most agency-friendly storyteller.** Past events can't be broken by the player, can be found in any order, and reward replays with more detail (Sylvester ch.4; Totten ch.9).
9. **Emergent stories create ownership.** Systems, labels and records let players own "I was there" stories. Authored arcs and emergent play support each other (Skolnick ch.9; Sheldon ch.18; Salen & Zimmerman ch.26).
10. **Character is the muscle on the plot's skeleton.** Give the major cast depth and the extras sharp shorthand. A villain as strong as the hero makes the hero matter (Sheldon ch.3–4; Skolnick ch.4).
11. **Narrative brought in late can only patch.** Involve narrative from pre-production in every decision about what the player sees, hears, does and where (Skolnick ch.8; Sheldon ch.7).

---

## Frameworks

### 1. Story-weight spectrum

| Tier | What it looks like | Primary tools | Fits |
|---|---|---|---|
| **Game-story dominant** | Authored linear spine. Player freedom only inside tactical pockets | Cutscenes, scripted scenes | Linear action, shooters |
| **Balanced** | Authored spine plus side content and choice moments | Critical path + side quests, invisible flags, paths that merge back | Open-world action, story RPGs, episodic |
| **Player-story dominant** | Thin wrapper. Systems generate the memorable moments | Labels, permadeath, records | Strategy, tactics, roguelikes |
| **Context only** | World and characters, no ending | Lore, character voice, barks | Sims, competitive multiplayer, fighters |

(Skolnick ch.9.) The same split appears under other names:
- **Embedded vs. emergent** narrative. Nearly every game blends both (Salen & Zimmerman ch.26).
- **String of Pearls vs. Story Machine** (Schell ch.17).
- **Scripted, world and emergent** tool classes (Sylvester ch.4).

### 2. Ludonarrative alignment

- **Triangle check:** player want ↔ character want ↔ verbs/objectives. Verbs are expensive. A game with few verbs pushes story into non-interactive scenes, so pair the avatar's identity with the core verbs from day one (Skolnick ch.9–11).
- **Desk jumping** (player does what the character wouldn't). Four responses (Sylvester ch.4):
  1. **Disallow.** Only works if the fiction justifies it.
  2. **Ignore.** Cheap, but feels dead.
  3. **Incorporate.** The world reacts in character. Keep the set of reactions closed.
  4. **Align motivations.** The gold standard.
- **Diegetic excuses** for game rules: death, healing, ammo, journals, skill-ups. Sheldon lists 15 death alternatives, such as capture, cloning, medevac, or a villain who needs the hero alive (Sheldon ch.4, ch.15).
- **Immersion is double-consciousness.** Players never forget it's a game. Fiction *adds* an emotional label to the arousal the mechanics create, so never trade clarity for "holodeck" realism (Salen & Zimmerman ch.27; Sylvester ch.1).
- **Fails when:**
  - A cutscene persona contradicts the play: a lovable rogue who kills hundreds.
  - The game forces an atrocity the player rejects.
  - A mission suddenly breaks core rules, like instant-fail stealth in a combat game (Skolnick ch.10–11).

### 3. Conflict, stakes, villains

- **Want/But:** state the main conflict as "X wants Y, but Z." Nest sub-conflicts under it. Exit quickly once it resolves (Skolnick ch.1).
- **Stakes:** personal and primal: life, family, love, home. "Save the galaxy" with no personal hook is hollow (Skolnick ch.4).
- **Transitive stakes:** player cares about hero + hero cares about X → player cares about X (Skolnick ch.4).
- **Player ego:** losing to an NPC insults *the player*. Ration scripted defeats and smoke-bomb escapes (Heussner ch.4).
- **Villain pillars** (Skolnick ch.4 merged with Sheldon ch.4):
  1. A credible threat, equal to or greater than the hero in brains, power and ruthlessness.
  2. Shielded by henchmen, which builds anticipation.
  3. A relatable desire. The evil lies in the *methods*.
  4. A coherent plan that evolves.
  5. Believes they're the hero. Test it with a first-person synopsis.
  6. A direct confrontation at the climax.
- **How the hero wins:** never through villain stupidity. Use better information or allies, a contested objective, a flaw seeded early, or irony (Sheldon ch.4).
- **Factions** may be unequal (underdog appeal). Individual villains should not be (Sheldon ch.6).

### 4. Structure and tension

- **Three-act tension map** (Skolnick ch.2):
  - Setup → Plot Point 1 (hero commits) → Act II (about twice as long, split by a midpoint) → Plot Point 2 → Resolution.
  - Tension rises in spikes (mini sub-conflicts) separated by recovery valleys, peaks at the climax, then drops fast. Never a flat line.
- **Game Act I options:** jump straight into the conflict; a playable low-conflict routine; or *in medias res*, filling in the setup during calm beats later (Skolnick ch.2).
- **Crisis → Climax → Resolution staircase** (Sheldon ch.2, ch.9): escalating crises, gaps stretched for suspense, or overlapping parallel threads (soap model: never resolve every arc at once).
- **The sources disagree:**
  - Skolnick applies three acts at the macro level and again per mission.
  - Sheldon and Heussner reject rigid templates. Sylvester warns that film structure assumes one author and passive time.
  - **Rule:** use three acts for finite campaigns and for single missions or quests. Use the staircase or overlapping threads for 30+ hour, modular, live or endless formats.
- **Hero's Journey:** use it as a diagnostic for missing beats, never as a formula. Archetypes (mentor, herald, guardian, trickster, shapeshifter) are roles a character plays, not cast slots (Skolnick ch.3; Schell ch.17).
- **Interest curve and Emotion Map:** plot hook → rising peaks and troughs → climax, fractally per game, level and encounter (Schell ch.16). Graph the target emotion per numbered beat, shared by Design, Narrative and Audio (Skolnick ch.11). Vary both how pleasant and how intense the emotion is (Sylvester ch.1).

### 5. Characters

- **Player-character types** (Heussner ch.4):
  - **Cipher:** a named blank.
  - **Fixed:** a set character.
  - **Customizable:** never force actions that contradict the player's build.
  - **Fixed background + customizable:** define as little as needed.
- **Blank vs. distinct:** Sheldon finds distinct characters usually earn deeper empathy. Schell balances aspirational ideal against iconic blank slate. Match the choice to the genre's role-play expectations (Sheldon ch.3; Schell ch.20).
- **Knowledge gap — the sources disagree:**
  - Heussner lists amnesia, outsider or implication as fixes, and says to reveal PC-only lore within about 45 minutes.
  - Sheldon says never use amnesia. Sylvester calls it a cliché that exists to justify exposition.
  - **Default:** outsider or unfamiliar setting. Use amnesia only if memory *is* the theme.
- **Major cast:** physical, sociological (filtered to explain *present* choices) and psychological dimensions. Reveal them through choices under pressure, never self-explanation (Sheldon ch.3).
  - A governing trait opposed by a conflicting trait creates inner conflict (Heussner ch.4).
  - Arcs are either **growth** (values change) or **circumstantial** (status changes) (Skolnick ch.4).
- **Minor NPCs:**
  - Give them 1–2 sharp cues: type plus a twist, a tic, a speech rhythm, a costume or a strong opinion (Sheldon ch.3).
  - Stack 2–3 roles per NPC (merchant + gossip + quest giver) (Sheldon ch.4).
- **Relationships:**
  - **Orchestrate** contrasting, uncompromising personalities (Sheldon ch.5).
  - Map them on the **Interpersonal Circumplex** (Friendly–Hostile × Submissive–Dominant) and a **Character Web** of pairwise attitudes. Show status through posture, gaze and space (Schell ch.20).
  - Systemic relationships can use per-player **Like / Trust / Respect** scores that change prices, gossip and access (Sheldon ch.6).
- **Trope vs. stereotype:** a trope is shorthand to build on or subvert. A stereotype is a flat single trait. Write "a character who is X," not "an X character." Use sensitivity readers (Heussner ch.4).

### 6. Exposition and believability

- **Triage every fact** (Skolnick ch.5):
  - **Need to Know** — needed *now* for the player to be entertained.
  - **Could Wait** — defer it.
  - **Incidental** — cut if cluttering.
  - Flag gameplay hints separately.
- **Seeding, planting, foreshadowing:**
  - **Seeding:** drip facts evenly.
  - **Planting:** introduce a concrete item or skill innocently, in a calm beat, long before the climax.
  - **Foreshadowing:** vaguer hints of mood or warning (Skolnick ch.5).
- **Push/pull and the iceberg:** push minimal context and hide depth in optional logs and flavor text. About 10% of the lore is player-facing, about 90% is team reference (Heussner ch.3, ch.5). Backstory is not story. Keep an active, present conflict (Sheldon ch.8).
- **Believability:** balance consistency, coincidence, surprise and spectacle (Skolnick ch.6).
  - **Surprise test:** unexpected, not lucky, planted earlier, makes instant sense in hindsight.
  - **Coincidence** is fine if it *creates* trouble for the hero.
  - It is bad if it shows 2+ of these traits: helps the hero, dumb luck, unlikely, unwarned, noticed live, mockable.
  - It is fatal if it is a rescue at the climax (*deus ex machina*).
  - **Repair:** change the plot, retrofit a plant, or downplay.
- **Spectacle creep:** vet every "wouldn't it be cool if…" against the story's logic (Skolnick ch.6).

### 7. Branching structures and cost

| Structure | How it works | Cost driver | Use when |
|---|---|---|---|
| **Linear / String of Pearls** | Fixed order. Agency comes from how well you play | Lowest | Action, twist-driven stories (Heussner ch.5; Schell ch.17) |
| **Foldback / pinch-point (diamond)** | Choices split, then paths merge back. Flags change flavor, not the spine | At least 2× linear writing, plus QA per path | Story RPGs, episodic choice games (Heussner ch.5; Sheldon ch.14; Skolnick ch.9) |
| **Critical path + side content / hub-and-spokes** | Required spine plus optional quests | Scales linearly. Main plot gets forgotten | RPGs, open-world action (Heussner ch.5; Sylvester ch.4) |
| **Open / web (precondition blocks)** | Free order. Hard gates (locks) or soft gates (skill, level) | Costliest to document and QA | Sandboxes, MMOs (Heussner ch.5; Sylvester ch.4) |
| **Modular / state-based** | Fixed modules (place, local puzzles) plus floating beats (reveals, mobile NPCs). Floating beats are pulled in by checking a stored state of flags, items, facts and attitudes | Logic design; testing every visit order | Open RPGs, investigation (Sheldon ch.13–14) |
| **Multilevel** | Shared World Story + personal Player Story, joined by a "golden thread" | Two pipelines | MMOs, live service (Heussner ch.5) |
| **Nonlinear discovery** | A fixed past explored in any order | Airtight clue design. No branch explosion | Mystery (Heussner ch.5) |
| **Open-world systemic** | Generic dialogue built from interchangeable parts, faction banks, reactive ambients | Voice variety, database discipline | Sandboxes (Heussner ch.11) |

- **Why naive free branching fails** (Schell ch.17; Sylvester ch.4):
  1. Lost unity.
  2. Combinatorial explosion.
  3. Disappointing alternate endings.
  4. Too few "above-the-neck" verbs (talking, persuading, deciding).
  5. Reloading undoes tragedy.
- **Hybrids are the norm:** linear intro → hub with a converging main quest → linear climax (Sylvester ch.4; Sheldon ch.14).
- **Python layout:** open bubbles linked by one-way chokepoints. Each chokepoint is a clean place to flip world state (Sheldon ch.14).
- (Industry practice) **Storylet / quality-based narrative** is the modern tool form of the modular model. Content cards carry preconditions on world state and are drawn when eligible.

### 8. Environmental and emergent narrative

- **Four narrative space types** (Totten ch.9):
  - **Evocative:** familiar vernacular. A texture or poster swap shifts tone instantly.
  - **Staging:** sets for scenes.
  - **Embedded:** reliefs, graffiti, hidden dens.
  - **Resource-providing:** props and landmarks that fuel emergent play.
- **World narrative strengths** (Sylvester ch.4):
  - The player can't break it, because it already happened.
  - Either clue can come first.
  - Later passes reveal motives.
  - It is strengthened when the world's tech or magic shows up consistently in signage, ads and fixtures.
- **Diegetic vs. explicit UI:** environmental cues are preferred for mood. When comprehension is at risk, blunt UI wins (Totten ch.9, citing Pruett).
- **Emergent levers** (Sylvester ch.4):
  - **Labeling:** names, traits, persistent histories.
  - **Abstraction:** show less so imagination fills the gaps.
  - **Recordkeeping:** timelines, albums, scars.
  - **Sportscaster systems:** in-world news that interprets events. Keep it light.
- **Rumor web:** tag events by scope, impact and reaction, then spread them through NPC social graphs with mutation (Sheldon ch.4).
- **Retelling tools:** replays, screenshots, stats (Salen & Zimmerman ch.26).
- **The verb set defines the story set.** No verb, no story about it (Sylvester ch.4).
- **Surrogate heroes** (persistent worlds): major NPCs make the decisive plans and absorb the tragedies players won't accept for their own avatars (Sheldon ch.19).

---

## How to do it

### A. Narrative kickoff (before writing any story)
1. **Restate the fantasy:** who the player is *being* and *doing* (Schell ch.17). Confirm the core loop ("The Road") is fun without story (Heussner ch.2).
2. **Pick the spectrum tier** and player-character type (Frameworks 1, 5).
3. **Plan for non-finishers.** Skolnick notes completion often falls below half, so front-load quality and keep story skippable but recoverable (Skolnick Intro).
4. **Set the budget:** VO or text, cutscene count, structure, languages. Each one multiplies cost.
5. **Write the Narrative Brief** and get sign-off before expanding.

```
NARRATIVE BRIEF (~1 page)
Title / genre / platform / audience
One-liner: 1 familiar element + 1 unique element (no comparisons to other games)
Fantasy: "You are ___ who ___"
Conflict: ___ wants ___, BUT ___ (personal stakes: ___)
Theme: one arguable conviction (not a truism)
Tier + PC type + structure (+ why)
Story integration: how mechanics, levels, quests and UI deliver story
Scope: # cutscenes, VO y/n, # languages, est. lines
Originality: what makes this world/cast ours; principles borrowed (not content)
```
(Heussner ch.2; Sheldon ch.2; Skolnick ch.1)

### B. Conflict, theme, villain
1. Write the main want/but. Then write 5–10 nested sub-conflicts, each mapped to a level or quest obstacle (Skolnick ch.1).
2. State the theme as one arguable conviction. Cut scenes and levels that advance neither plot nor theme (Sheldon ch.2).
3. Write the villain's first-person synopsis. Check all pillars (Framework 3).
4. Choose a world conflict archetype: war-torn, besieged, dystopia, utopia with a hidden flaw, awakening, dying, newly discovered, destroyed (Heussner ch.3). Introduce the single weirdest premise element early so it feels normal (Schell ch.17).

### C. Structure
1. Choose macro structure (Framework 4) and an Act I option. Get the player playing within about 2 minutes (Skolnick ch.2).
2. Draw a tension map / Emotion Map per chapter. Cut or shortcut flat plateaus (Skolnick ch.11; Schell ch.16).
3. Before greyboxing, fill a **level narrative block** for each level: story slot, links to the previous and next level, mandatory beats, NPC emotional states, player emotion curve (Skolnick ch.11). Pair it with a **gameplay narrative**: verbs, camera, light and mood per beat (Totten ch.9).
4. End chapters on unresolved hooks. Deliver every hyped confrontation (Sheldon ch.9).

### D. Cast
1. List the needed functions first, then merge them into as few characters as possible (Sheldon ch.4; Schell ch.20).
2. Place the cast on the circumplex and fill the gaps. Run the **name-strip test**: with names hidden, can you tell who's speaking? (Skolnick ch.7; Schell ch.20)
3. Write full sheets for major characters and a 2-cue shorthand for extras.

```
CHARACTER SHEET (modular — send each block to its discipline)
BASIC: name · species · age · function(s) · profession · class/education · vocabulary · attitude · 3–5 traits
DEPTH: want · fear/guilt · governing vs conflicting trait · values · flaw · secret · arc type + beats · relationships
GAMEPLAY: purpose · screen time · abilities · strengths · weaknesses · growth · variants
VISUAL: silhouette · build · signature poses · costume variants · gear · what the look reveals
AUDIO: voice age · accent · delivery quirks · 3 sample lines (calm / stressed / signature)
PLAYER DETERMINANT (customizable PC): field → Default: ___
```
(Skolnick ch.10, App. I; Heussner ch.4; Sheldon ch.3)

### E. Branching scope
1. Start linear. Branch only where a choice expresses the theme or the player's role.
2. For each choice:
   - Signal that it matters.
   - Give every option credible reasons, including the dark ones.
   - Keep rewards roughly equal, so loot doesn't decide for the player.
   - Pay it off **within about 30 minutes and again at the ending** (Heussner ch.5).
3. Cap the scope with **invisible flags** (flavor lines and reactions) and **binary pinch-backs** (the two paths merge back) (Skolnick ch.9).
4. Never contradict earlier choices or the character's current abilities. Never repeat the same binary template (Heussner ch.5).
5. For modular designs: spread critical facts across several sources so a missed option is caught later, and test every visit order (Sheldon ch.6, ch.14).
6. Flowchart the structure. Give the boss a cost number: unique scenes × lines × VO × languages.

### F. Quests
**Anatomy:** problem · giver · task list · obstacle/verb · reward. Use spoiler-free labels: "Bring water," not "Fight crocodiles" (Heussner ch.6).

**Hierarchy:** task (1 goal) < quest (self-contained; a changed goal means a new quest) / mission (linear chapter) (Heussner ch.5).

| Pattern | Use | Source |
|---|---|---|
| Errand / variable template | Lore bites, cheap scaling. Hide the template by shuffling without repeats and varying by region | Sheldon ch.10 |
| Restricted (class/faction-gated) | Replay value, community talk | Sheldon ch.10 |
| Multi-step, any-order subquests | Top-tier side story | Sheldon ch.10 |
| Twist quest | Hook + reward → travel/combat → twist breaks the premise → counteroffer (more pay, darker path) → choice → path A/B → turn-in | Heussner ch.5 |
| Persistent recognition | Plaques, news, named places | Sheldon ch.10 |
| World-state flip-flop | Factions toggle a state. Use an odd number of factions at large scale | Sheldon ch.10 |
| Character-driven puzzle | The obstacle comes from the hero's goal and the villain's logic, anchored in an NPC's motive | Sheldon ch.10 |
| Fair mystery | Build back to front: truth → visible but misdirected clues → red herrings → delayed payoff | Sheldon ch.16 |

- **Push vs. pull delivery:** the world starts the quest vs. the player seeks out the giver (Sheldon ch.10).
- **Hiring scenes** state the stakes and allow refusal (Sheldon ch.19).
- **Multiplayer test:** does the fiction survive 1,000 players completing it? (Sheldon ch.19)
- **Tie side quests back to the main conflict** (Heussner ch.5).

```
QUEST TABLE (one row per quest)
ID | Name | Pattern | Hub | Prereqs (flags/level) | Giver | Problem (want/but) | Steps (≤5) | Verb(s) | Choice (A/B + flags set) | Reward | Lore delivered | Main-plot tie | Est. lines | Status
```
For quests with choices, add a side-by-side `IF A | IF B` table for the final conversation (Heussner ch.5).

### G. Dialogue
**Rules:**
- Each line serves at least one function — plot (last resort), character, emotion, gameplay — ideally two (Skolnick ch.7).
- **The text carries what and how. Subtext carries why.** Never write literal emotion labels (Heussner ch.7; Skolnick ch.7).
- Start late, leave early. Cut greetings. Two voices in conflict beat a monologue. No "As you know…" lines (Sheldon ch.6, ch.9).
- Show accent through rhythm and word choice, not phonetic spelling. At most one invented name per line (Sheldon ch.6; Heussner ch.7).
- Read aloud with a stopwatch. Keep action-time dialogue to about 15–20 s (Heussner ch.7).
- Tier each line **Must / Should / Can**. Critical info never goes in generic banter (Heussner ch.7–8).

**Interactive quest conversation** (Heussner ch.7):
1. Open with the NPC already busy.
2. Put the hook in the NPC's **last 3–4 words**.
3. Player options: eager/skip · soft decline · ask more.
4. 1–6 middle hubs, with visible NPC reactions.
5. Close on the immediate goal and the exact next step.

No fake choices ("Yes / Sure"). Always allow skipping.

**Barks:**
- Build a trigger list.
- Cap repetition with cooldowns, per-session limits and once-only flags rather than endless variants. Returns diminish past about 20.
- Silence beats a bad bark (Skolnick ch.14).
- Never follow a tragic beat with a cheerful bark (Sylvester ch.1).
- Return visits need at least 3 variants: full → summary → brusque (Sheldon ch.6).

**Localization budget:**
- Budget in characters with spaces.
- Add context notes on every line.
- Audit idioms, jokes, names and gestures.
- Leave room for gendered tokens (Heussner ch.7).
- (Industry practice) Leave text-expansion headroom in UI, never bake text into textures, and freeze line IDs early.

```
VO / LINE SPREADSHEET
Line ID | Speaker | Line | Tier | Trigger/conditions | Listener | Context | Delivery note (one meaning, e.g. "gentle mocking") | Max chars | Loc note | Variant group | Cooldown | Status (TTS placeholder/recorded)
```
- **Cutscenes:** screenplay format with scene slugs, character names in caps on first appearance, short parentheticals, and START / END CUTSCENE markers (Heussner ch.8).
- **VO pipeline:** playable blocking pass → spreadsheet → hook triggers → good TTS placeholders → review in-game with mission, narrative and audio leads → lock → record → narrative helps choose takes → swap in (Skolnick ch.14).

### H. Environmental story
1. Tag each zone as evocative, staging, embedded or resource-providing (Totten ch.9).
2. Run the logic checks (Skolnick ch.12):
   - Who lived here, how wealthy were they, what did they value?
   - Why is it empty now?
   - What is each room for?
   - Are the fixtures plausible? (Guards need a way up; logs sit near their owner's body.)
3. Build **vignettes** from reusable props: cause + interruption + exit trail. Frame them in deep focus: foreground prop, midground action, background landmark (Totten ch.9).
4. Plan a **material progression**: warm natural materials at home → harsh stone and metal in the wild → corrupted, grungy materials at the climax, with matching audio (Totten ch.9).
5. Write an **Environment Description** for art: sensory contrast, light sources, footprint, central architectural anchor, functional props, who uses it and how, wear and era, implied unseen areas. Add a step-by-step addendum for hidden micro-stories (Skolnick ch.12, App. II).
6. Keep optional stories off the critical path and subordinate to it (Skolnick ch.12).

### I. Emergent layer (player-story tiers)
1. List the verbs; they bound the possible stories (Sylvester ch.4).
2. Add labels, records and one light sportscaster layer.
3. Use authored scaffolding: handmade story anchors in procedural content (Totten ch.11), tagged rumors (Sheldon ch.4), NPCs reacting to world state.
4. Ship retelling tools (Salen & Zimmerman ch.26).

### J. Documents and collaboration

| Doc | Contents |
|---|---|
| Narrative pitch (2–5 pp) | One-liner → one in-world mood quote → setting/factions/conflict → story integration (Heussner ch.2) |
| World bible | Change log → setting → timeline → tech/magic **with limits** → cultures → characters → arcs → glossary → maps (Heussner ch.3, ch.5) |
| Narrative bible | Story brief → character list → critical-path breakdown → mission breakdowns → side-quest addendum (Heussner ch.6) |
| Character sheets, quest table, VO sheet | Templates D, F, G |
| Exposition triage sheet | Need / Could Wait / Incidental, with hints separated (Skolnick ch.5) |

Every page opens with a point of contact and a crisp summary (Heussner ch.1).

| Discipline | Narrative gives → needs | Watch for |
|---|---|---|
| Design | Fiction for rules, quest framing → loop, verbs, progression | VO used to patch bad mechanics (Heussner ch.6) |
| Level design | Narrative blocks, vignettes → layouts, encounters | Exposition from a cut level dumped into one neighbor — spread it across several (Sheldon ch.12) |
| Art/animation | Docs with the *whys* → concept feedback, budget | Unbudgeted custom animations (Heussner ch.6) |
| Audio | VO sheets, emotion map → placeholders, schedule | Ambiguous or stale delivery notes (Heussner ch.8) |
| Engineering | State/flag needs → fast iteration, stable IDs | Database IDs shifting after hookup (Heussner ch.11) |
| QA | Branch coverage matrix, comprehension questions | Untested orders and edge-case parties (Heussner ch.9) |

**Feedback:** separate the feeling from the suggested fix. Make minimum-viable revisions. Use table reads and cold readers (Heussner ch.9; Sylvester ch.6). Gather input widely, but keep one keeper of the vision (Sheldon ch.11–12).

---

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Players skip cutscenes, then get lost | Critical info only in skippable scenes | Restate goals in play, UI and journal. Use scripted scenes the player can still move in (Salen & Zimmerman ch.26; Sylvester ch.4) |
| "Why am I doing this?" | No visible want/but; impersonal stakes | Restate the conflict. Route stakes through a character the player likes (Skolnick ch.1, ch.4) |
| Story fights the play | Verbs and character want misaligned | Align motivations. Add in-fiction excuses. Cut the contradicting scene (Sylvester ch.4) |
| Forgettable villain | Absent, weak, or beaten through stupidity | Show the villain's moves and minions in play. Make them the hero's equal. Seed the flaw (Sheldon ch.4) |
| Opening drags | Long Act I, lore up front | *In medias res*. Triage exposition (Skolnick ch.2, ch.5) |
| Mid-game sag | Main plot forgotten, flat tension | Tie side quests back. Add crisis spikes. Run overlapping threads (Heussner ch.5; Sheldon ch.9) |
| Choices feel fake | Visible merge points, no payoff, repeated template | Pay off within about 30 minutes and at the ending. Make flags change reactions. Vary the choice forms (Heussner ch.5) |
| Branching over budget | Naive branching | Switch to foldback or diamond. Move variety into world and systemic narrative (Sheldon ch.14) |
| Twist feels cheap | Unplanted or lucky | Apply the surprise test. Retrofit a plant (Skolnick ch.6) |
| NPCs feel like vending machines | One role, no memory, repeated lines | Give multiple roles, return variants, NPC-to-NPC interruptions (Sheldon ch.4, ch.6) |
| Everyone sounds alike | Author's own voice for all | Name-strip test. Distinct vocabulary and rhythm per character (Skolnick ch.7) |
| Annoying barks | Too few variants, no cooldowns | Add caps and cooldowns. Cut weak lines (Skolnick ch.14) |
| Environment doesn't make sense | No macro/micro logic | Run the logic checks. Rebuild vignettes (Skolnick ch.12; Totten ch.9) |
| No emergent stories | Anonymous units, no history | Add labels and records. Abstract the presentation (Sylvester ch.4) |
| Localization breaks UI | No length budget or context | Character budgets, context notes, no baked text (Heussner ch.7) |

---

## Checklist

- [ ] Brief signed off: fantasy, tier, player-character type, structure, scope.
- [ ] Core loop is fun without story, and story never blocks it.
- [ ] Main conflict is a want/but with personal stakes. Obstacles map to "buts".
- [ ] Player want, character want and verbs align. Desk-jumping responses chosen.
- [ ] Theme is one arguable conviction. Off-theme content cut.
- [ ] Villain passes the pillars and the first-person test. The hero wins without villain stupidity.
- [ ] Tension map has spikes and valleys. Player is playing within about 2 minutes. Chapters end on hooks.
- [ ] Major cast has depth and arcs. Extras have shorthand. Name-strip test passed. Stereotype audit done.
- [ ] Exposition triaged. Plants not telegraphed. No "As you know" lines. No bad coincidences.
- [ ] Every choice is signaled, credible on all sides, paid off within about 30 minutes and at the ending.
- [ ] Branch cost estimated and approved.
- [ ] Quests: full anatomy, at most about 5 steps, tied to the main plot.
- [ ] Dialogue tiered, skippable, goals restated. Barks have cooldowns.
- [ ] Environments pass the logic checks.
- [ ] Emergent layer has labels, records and retelling (if player-story tier).
- [ ] Localization budgets and context notes in place.
- [ ] All content original. Other games cited only for principles.

---

## Numbers and rules of thumb
*Heuristics from the sources. Starting points, not laws.*

| Heuristic | Value | Source |
|---|---|---|
| Act II length / midpoint | About 2× Act I or III / around 50% | Skolnick ch.2 |
| Time to first play | Seconds to about 2 minutes | Skolnick ch.2 |
| Story completion | Often under half of players | Skolnick Intro |
| Game vs. film length | About 10× longer, so keep the plot lean | Sheldon ch.7 |
| PC-only lore revealed by | About 45 minutes | Heussner ch.4 |
| Lore iceberg | About 10% player-facing / 90% reference | Heussner ch.3 |
| Branching cost | At least 2× linear | Heussner ch.5 |
| Choice payoff | Within about 30 minutes, plus the ending | Heussner ch.5 |
| Side quest | About 4–5 steps max | Heussner ch.5 |
| Dialogue functions per line | At least 1, ideally 2+ | Skolnick ch.7 |
| Action-time dialogue | About 15–20 s | Heussner ch.7 |
| In-flow cutscene / micro-reaction | Up to about 30 s / 2–3 s | Heussner ch.8; Sheldon ch.8 |
| Middle hubs; hook position | 1–6; last 3–4 words | Heussner ch.7 |
| Invented names per line | At most 1 | Heussner ch.7 |
| Return-visit variants | At least 3 | Sheldon ch.6 |
| Bark variants per intent | Diminishing returns past about 20 | Skolnick ch.14 |
| Custom ambient scene | 4–8 lines | Heussner ch.11 |
| Systemic VO math | Lines × actors = recordings (16 × 8 = 128) | Heussner ch.11 |
| Interaction pairs | 1 NPC = 1. 2 NPCs = 3 | Sheldon ch.6 |
| Bad-coincidence flag | 2+ bad traits | Skolnick ch.6 |
| VN chapter | 2–5 scenes. At most 12 lines without the main character's face | Heussner ch.10 |
| VN premiums | At most 2–3 per chapter, at least 1 free scene between, 5–10 lead-in lines | Heussner ch.10 |
| Live cadence | About 1 storyline per 3 months. 2–3 months script lead | Heussner ch.11; Sheldon ch.19 |

---

## Genre notes

| Genre | Guidance |
|---|---|
| **RPG** | Critical path + hubs, or modular. Companion arcs. NPCs that react to player stats. Foldback for major choices. Cutscenes at natural breaks (Heussner ch.5; Sheldon ch.15). |
| **Adventure / mystery** | Character-driven puzzles are the loop. Build mysteries back to front. Puzzles should combine mechanics in non-obvious ways that work consistently, not rely on fictional guesswork. At most about 3 open problems at once. Prefer turn-based or event-driven time to real-time clocks (Sheldon ch.10, ch.15–16; Sylvester ch.5; Totten ch.8). |
| **Action / linear** | Game-story dominant. Never brake pace. Scripted scenes the player can move in, not cutscenes. Ground health and ammo in the fiction. Squad chatter as a chorus (Sheldon ch.15; Sylvester ch.4). |
| **Open world** | Three-tier dialogue pyramid: generic systemic → custom one-shot ambients → ambients that react to player deeds. Ambients never promise quests that don't exist. Lock the database early. A disaster or war-zone fiction justifies sparse NPCs and caps VO scope (Heussner ch.11; Skolnick ch.12). |
| **Visual novel** | Fantasy fulfillment + agency. Few *story* choices (they branch the spine); many *role-play* choices (flavor). Branch only on obvious, recent choices. The main character drives the plans. Premium choices never paywall the core fantasy (Heussner ch.10). |
| **Live service / MMO** | Open-ended vs. finite seasons. A World Story latecomers can join, plus modular Character Stories. A Loremaster and changelogs. Quest logic that survives mass repetition. Instanced private beats. Plan the sunset ending (Heussner ch.11; Sheldon ch.18–19). |
| **Roguelite / procedural** | Player-story dominant. Permadeath adds real risk. Handmade story anchors inside procedural layouts. Make death a story beat (Skolnick ch.9; Totten ch.11; Sheldon ch.4). (Industry practice) Reactive dialogue queues advance the story per run, not per victory. |
| **Strategy / sim** | Offset overhead detachment with portraits, hero units and labels. Social sims thrive on caretaking and rivals (Sheldon ch.15; Sylvester ch.4). |
| **Casual / mobile** | "Bits of story": the mechanic is the motive, obstacles have attitude, character-counted text (Heussner ch.1, ch.7). |

---

## Pitfalls

- **Late or isolated writer**, or a script locked before the mechanics (Skolnick ch.8; Sheldon ch.7; Schell ch.17).
- **Story as master:** cutscene ghettos, hijacked avatars, unskippable lore (Sheldon ch.8, ch.14).
- **Passive PC, confusing goals, unconvincing NPCs:** the "three deadly sins" (Heussner Intro). Lore-dump NPCs (Heussner ch.3).
- **Expert turned incompetent:** a trained ace who fumbles the tutorial (Sheldon ch.3). Forced opinions on a customizable PC (Heussner ch.4).
- **Cosmetic branches and broken flags** (Sheldon ch.14).
- **Crutch clichés:** amnesia, murdered-family revenge, stupid villains, *deus ex machina* (Sheldon ch.3–4, ch.16; Skolnick ch.6).
- **Borrowed content:** copied fantasy races, demonized real nations, unchecked names that may be trademarks (Heussner ch.3). Originality is a hard rule.
- **Emotion clash:** tragedy followed by a cheerful bark (Sylvester ch.1).
- **Bad VO pipelines:** a single dummy placeholder hiding voice mismatches, takes picked without context (Skolnick ch.13–14).
- **Assuming everyone skips text.** Measure reading and skipping in context. Keep essential action cues visible during timed sequences. Let narrative players revisit dialogue at their own pace (Sheldon ch. 3).

---

## Related modules

- [01-fun-and-motivation.md](01-fun-and-motivation.md): the motivations and emotions narrative labels and amplifies.
- [08-level-design.md](08-level-design.md): spatial pacing, wayfinding, and building environmental storytelling into levels.
- [11-retention-and-long-term-engagement.md](11-retention-and-long-term-engagement.md): seasonal story cadence and long-term hooks.
- [../../game-art/references/05-character-design.md](../../game-art/references/05-character-design.md): character sheets → silhouettes, costumes, poses.
- [../../game-art/references/06-environment-design.md](../../game-art/references/06-environment-design.md): environment descriptions and vignettes → art.

---

## Sources

- Skolnick, E. *Video Game Storytelling* (2014) — "Skolnick".
- Heussner, T., Finley, T. K., Hepler, J. B. & Lemay, A. *The Game Narrative Toolbox*, 2nd ed. (2024) — "Heussner".
- Sheldon, L. *Character Development and Storytelling for Games* (2004) — "Sheldon" (dated hardware/MMO specifics excluded).
- Salen, K. & Zimmerman, E. *Rules of Play* (2003/2004) — "Salen & Zimmerman".
- Totten, C. *An Architectural Approach to Level Design* — "Totten".
- Sylvester, T. *Designing Games* — "Sylvester".
- Schell, J. *The Art of Game Design: A Book of Lenses* — "Schell".

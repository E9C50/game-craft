# Onboarding, Tutorials and Game UX

[Frameworks](#frameworks) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Estimates](#numbers-and-rules-of-thumb) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

Use this module to decide **what the player must learn, when, and how**, and to make sure everything around the intended challenge (controls, HUD, menus, prompts, saves, settings) is effortless. It gives the agent a shared vocabulary (affordance, signifier, mapping, feedback, gulfs, cognitive load), a step-by-step onboarding plan with a fill-in table, HUD and screen-flow procedures, error-prevention rules, an accessibility baseline, and hooks for verifying learning in playtests. The standard to aim for: players fail because the game is *meant* to be hard, never because they couldn't read, find, or understand something.

---

## Key ideas

1. **UX = usability + engage-ability.** Usability removes friction nobody intended; engage-ability (motivation, emotion, flow) keeps players wanting to continue. Usability is easier to test objectively, so fix it first (Hodent ch.10–12).
2. **Make the game hard, not the interface.** Games may deliberately hide things, demand precise timing or withhold feedback, but only on the intended challenge axis. Menus, saves, settings and legibility must stay fully usable (Norman ch.6; Hodent ch.10).
3. **Players only know the system image.** Their mental model is built from what they see, hear and touch (UI, art, audio, levels, tutorials, store page), never from the designer's intent. If the two models diverge, change the system image (Norman ch.1; Hodent ch.2).
4. **Developers can't judge clarity.** The curse of knowledge (and hindsight bias) makes everything look obvious to the team. Only external first-time players reveal what is unclear (Hodent ch.2, ch.14; Norman ch.5).
5. **Working memory holds roughly 3–4 items** and shrinks under stress. Never ask a player to learn a new mechanic while also fighting, reading, and listening to dialogue (Hodent ch.4–5; Norman ch.3).
6. **Teach by doing, in context, with a reason.** Deep, action-based processing sticks; reading a text box does not. Each lesson needs a "why do I care now" (Hodent ch.4, ch.8; Totten ch.5).
7. **Space and interleave lessons.** One new mechanic per scene, practice it, then mix it with earlier ones (A, B, then A+B). Massed front-loaded tutorials are forgotten quickly (Hodent ch.4; Totten ch.8; Rogers Level 12).
8. **Signifiers first, text last.** Shape, light, color, motion and sound should say "act here, like this". A floating "Press X" is a band-aid that often exposes a failed visual cue (Norman ch.1, ch.4; Totten ch.5).
9. **Every input gets immediate, multi-channel feedback**, including invalid inputs ("why not") (Norman ch.1–2; Hodent ch.11).
10. **Errors are design bugs.** Classify them (slip vs. mistake), then prevent with constraints and recover with undo. Confirmation pop-ups are a weak last layer (Norman ch.5; Hodent ch.11).
11. **Don't punish the first attempt.** Early failure during a lesson creates stress that hurts learning and can produce learned helplessness (Hodent ch.8, ch.12; Norman ch.2).
12. **Verify learning by behavior, not by asking.** "Was it clear?" is useless; watch whether players use the mechanic correctly later, unprompted (Hodent ch.14).

---

## Frameworks

### 1. Norman's interaction grammar (apply to every interactable, widget and room)

| Concept | Meaning | Game application | Typical failure |
|---|---|---|---|
| **Affordance** | An action that is actually possible for this player (object x ability) | Ledge is truly grabbable at the avatar's reach | Looks climbable, isn't (false affordance) |
| **Anti-affordance** | Something that blocks action | Visible rubble, bars, cliff edges | Invisible walls |
| **Signifier** | Perceivable cue for *where/how* to act | Yellow paint on climbables, glow on usable doors, hover highlight, cracked wall | Minimalist art erases cues; decorative and interactive look alike |
| **Mapping** | Correspondence between control and effect | On-object prompt > adjacent gauge > HUD layout that mirrors the world | 1D button row controlling a 2D grid; mixed camera/character-relative controls |
| **Constraints** | Narrow options before trial-and-error: physical, cultural, semantic, logical | Crouch-height vents; red = danger; 3 sockets, 2 filled, 1 orb left | Physical limit invisible until death |
| **Forcing functions** | Interlock (sequence), lock-in (prevent premature exit), lockout (block danger) | Door opens only after first successful dodge; save prompt on quit; can't scrap equipped gear | So annoying players work around them |
| **Feedforward / feedback** | What will happen (before) / what happened (after) | Aim arc, ghost placement, lock icon with reason / hit-stop, sound, rumble | Green ghost that then fails; silent or late feedback |
| **Conceptual model** | The player's simplified story of how the system works | One-sentence model written before building | Coupled stats shown as independent sliders |

Sources: Norman ch.1, ch.3–4. **Terminology note:** older game texts say "affordance" for what Norman now calls a signifier. Hodent uses Hartson's four affordance types, a useful audit lens: *physical* (easy to reach/press), *cognitive* (meaning is clear), *sensory* (noticeable), *functional* (helps the task: sort, compare, filter) (Hodent ch.13). Use Norman's affordance/signifier split in specs to avoid ambiguity.

### 2. Gulfs of execution and evaluation (seven-stage audit)

Every action crosses two gulfs (Norman ch.2):
- **Execution:** Goal → Plan → Specify → Perform. Bridged by signifiers, mapping, feedforward.
- **Evaluation:** Perceive → Interpret → Compare. Bridged by feedback and a clear conceptual model.

| Stage | Question the design must answer | Typical fix |
|---|---|---|
| Goal | Is the current objective clear without opening a menu? | Persistent objective line, landmark |
| Plan | Are options readable before committing? | Preview, tooltip comparison |
| Specify | What can I use right now? | Contextual prompt, highlight |
| Perform | Does the input map naturally and respond instantly? | Remap, buffer, adjacency |
| Perceive | Did feedback arrive within ~0.1 s? | Sound + VFX + haptic |
| Interpret | Is the result in goal terms ("3 hits left") not raw math? | Rounded or relative display |
| Compare | Is progress toward the goal unmistakable? | Progress bar, world-state change |

**Fails when:** used only on menus. Run it on core verbs (attack, build, craft, ping) too.

### 3. Hodent's game UX framework (7 usability + 3 engage-ability pillars)

| Usability pillar | Core test |
|---|---|
| Signs & feedback | Can players tell what to touch and whether it worked, without prose? |
| Clarity | Does the most important threat/info win a half-second glance? |
| Form follows function | With text hidden, do players guess correctly what each element does? |
| Consistency | Does knowledge from object A predict object B? |
| Minimum workload | What memory or finger-travel chore can be removed? |
| Error prevention & recovery | What single slip hurts most, and can it be undone? |
| Flexibility (incl. accessibility) | Playable muted, colorblind, low-vision, one-handed? |

Engage-ability pillars: **Motivation**, **Emotion** (game feel, presence), **Game flow** (difficulty, pacing, learning curve) — see [03](03-player-psychology.md) and [04](04-difficulty-and-pacing.md). The pillars map onto Nielsen's ten software heuristics (Hodent ch.11). **Fails when** treated as a mandate to remove intended tension (e.g., a horror game's deliberate panic) or applied as isolated silos (Hodent ch.10, ch.12). Practice-derived, not academically validated.

### 4. Memory-deficit diagnosis (why players "forgot")

| Deficit | What happened | Fix |
|---|---|---|
| **Encoding** | Never really processed (shallow, unattended, dual-tasking) | Capture attention; learn by doing; remove competing tasks |
| **Storage** | Learned, then decayed between sessions | Spaced repetition across contexts; resume recaps |
| **Recall** | Stored but not retrievable in the moment | Persistent recognition cues (button hints, codex, objective line) |

Source: Hodent ch.4. Norman's version: keep rare or complex facts *in the world*; let frequent twitch verbs move *into the head* through practice (Norman ch.3).

### 5. Teaching sequences (pick one per mechanic)

- **Four-beat arc (kishotenketsu):** Introduce safely → Develop with stakes → Twist (combine/invert) → Final exam under pressure (Totten ch.8).
- **Mechanic ramp:** core movement → mechanic A alone (~2 reps) → B alone → A+B → add a hazard to familiar verbs → introduce enemies cleanly → combine enemies + hazards → twist an established rule (Rogers Level 12).
- **Four-step item introduction:** hear about it → see it carried → watch it used → use it yourself (Rogers Level 13).
- **Three advertising modes** for environmental teaching: *demonstrative* (an NPC or scripted event shows the hazard safely), *illustrative* (symbol placed beside its payoff), *associative* (symbol alone once literacy exists; may subvert, but only after the rule is learned) (Totten ch.8).
- **Learning paradigms:** conditioning (reward correct behavior; don't punish learners), cognitive (protect working memory, check transfer), constructivist (purposeful experimentation with immediate feedback) (Hodent ch.8; Totten ch.5).

**Fails when:** the sequence is followed mechanically but the lesson has no meaning in context (Hodent ch.12), or the "twist" subverts a rule players never learned (Totten ch.8).

### 6. Error taxonomy (Norman ch.5)

| Error | Who/when | Game example | Fix |
|---|---|---|---|
| **Capture slip** | Experts on autopilot | Habitual Confirm deletes a save | Make destructive flows diverge at step 1; default cursor on safe choice |
| **Description-similarity slip** | Anyone, look-alikes | Sells the wrong look-alike item | Code by shape + color + value; separate destructive slots |
| **Mode error** | Hidden states | Fires weapon while in build mode | Fewer modes; show active mode boldly (tint, reticle, sound) |
| **Memory lapse** | After interruption | Forgets objective after pause | Persistent tracker, recap card, non-vanishing tips |
| **Rule-based mistake** | Applying the wrong rule | Uses old cover rules on a parry boss | Distinct cue flagging the exception |
| **Knowledge-based mistake** | Novel situation | Doesn't grasp shield-generator link | Visual tether, accurate diagram, non-blaming hint |
| **Deliberate violation** | Rules clash with flow | Quits/exploits to skip tedious reruns | Remove the friction that provokes it |

Swiss-cheese rule: disasters need several holes to line up (look-alike icon + no lock + no confirm + no buyback), so stack defenses (Norman ch.5). In games, distinguish tedious-friction workarounds from joyful creative exploits, which may be worth keeping.

---

## How to do it

### Procedure A — Build the onboarding plan (core deliverable)

1. **Define the audience** (genre literacy, platform habits, age) before judging what is "intuitive" (Hodent ch.3).
2. **Write the conceptual model** in one sentence a new player could repeat (Norman ch.1).
3. **List every learning item** for the opening hours, grouped by system: controls, core verbs, rules, UI screens, resources, fail states, meta-systems (Hodent ch.13).
4. **Prioritize** each: 0 critical (can't progress or will churn without it), 1 important, 2 nice-to-have, 3 optional/discoverable.
5. **Rate difficulty for the target audience:** Simple (genre-standard verb), Moderate, Difficult (unique to this game). Update ratings after every test (Hodent ch.13).
6. **Write the "why"** for every non-simple item from the player's view. Create the need before the solution: show the locked door before the key (Hodent ch.12; Rogers Level 12).
7. **Order and space:** one new mechanic per scene; never put two Difficult items back to back; interleave reviews of earlier items into later scenes (Totten ch.8; Hodent ch.4). Aim for ~2–3 new elements per level and the full core kit before late game (Rogers Level 4).
8. **Choose the teaching method:** Moderate/Difficult → a safe, purpose-built play scenario with repetition; Simple → contextual prompt or persistent button hint; reminders → loading screens or resume recaps (Hodent ch.4, ch.13).
9. **Define the verification signal** for each item: an observable behavior proving it was learned (see table).
10. **Write the narrative wrapper last**, so story serves the learning order rather than distorting it (Hodent ch.13).
11. **Build order:** plan early; build or finalize the first level late, once mechanics are stable and you've seen what testers intuit. Rogers wavers between building the training level first and last (Level 9); Totten recommends building a mid-game level first and authoring the opening last for complex games (Totten ch.3). Default to "plan first, build last" unless the game is a simple linear upgrade chain.

**Onboarding plan template** (deliver as a table or CSV; extra columns optional: Priority, Difficulty, Why it matters, Narrative wrapper, Telemetry event):

| Mechanic | When introduced | Teaching method | Practice | Verification signal |
|---|---|---|---|---|
| Move + camera | Minute 0, first room | Signifier-led path; persistent stick hints that fade after use | Short loop with pickups | Reaches first landmark without stalling >N s |
| Basic attack | Scene 2 | Safe single weak enemy; no fail state | 3 more weak enemies, then a pair | Uses attack unprompted in scene 4; prompt never re-triggered |
| Dodge (Difficult) | Scene 4, after attack is fluent | Interlock: telegraphed attack, gate opens on first successful dodge | Mixed with attack (A+B) in scenes 5–6 | Dodge success rate rises across the next 3 encounters |
| Crafting menu | First time a needed item is craftable | Contextual prompt at the moment of need; one recipe pre-pinned | Second craft without prompt | Opens crafting within 30 s of next need, no hint |
| Fatal rule (e.g., hazard zone) | Before first lethal exposure | Demonstrative: hazard shown affecting something else | Low-penalty exposure with checkpoint right before | No repeated deaths to that hazard after first |

The rows are illustrative placeholders; replace with the project's own mechanics. Design teaching scenes originally; reference other games only for principles.

### Procedure B — Signifier-first teaching pass ("zero-text graybox")

1. Graybox the lesson with **no text**; rely on signifiers, mapping, and constraints (Norman ch.1–2, ch.4).
2. Layer constraints: physical → cultural → semantic → logical; add a safe interlock for the lesson and lockouts against catastrophic loss (Norman ch.4).
3. Make interactive symbols **unique** from scenery and **repeat them consistently** so players build literacy (Totten ch.5).
4. Add feedforward and feedback (~0.1 s, at least two channels) (Norman ch.1–2; Hodent ch.5).
5. Playtest silently. When a cue is missed, add at least two more modalities (e.g., particles + sound + light) before resorting to text (Totten ch.3).
6. Add text only where nuance exceeds world cues; log every "Press X" as a flagged band-aid to review (Norman ch.1).

**Counterpoint:** when comprehension is at risk, blunt readable UI beats elegant diegesis (Totten, Pruett essay; Hodent ch.11). Diegetic cues should supplement, not replace, glanceable clarity.

### Procedure C — Contextual tutorial prompt rules

- Trigger **at the moment of need**, conditionally: skip if the player already did it, nudge only if idle (Totten ch.8).
- Function-first wording, under ~8 words per step (Totten ch.8, Stegman essay).
- **Never during combat, over dialogue, or on a timer that auto-expires** critical info (Hodent ch.5, ch.11; Norman ch.3).
- Pair reminder **signal + message** at the action point, not a vague blinking dot (Norman ch.3).
- Keep core-loop action fully on screen; don't teach at the screen edge (Totten ch.8, Stegman essay).
- Keep a re-readable codex/tooltip archive for everything taught (Hodent ch.11).
- For unavoidable briefings, stage a recognizable "meeting space" and keep it short; prefer play over cutscenes, and place breathers *after* intense play (Totten ch.8; Hodent ch.5; Rogers Level 16).
- Loading screens: at most ~3 simple tips, favoring *why* over *how* (Hodent ch.13).
- Returning players: resume recap (objective, last event, key controls) (Hodent ch.4).

### Procedure D — HUD and information hierarchy

1. **Inventory every piece of information** and tag it: critical-now, frequent, occasional, rare (Pareto: a small share of features gets most use) (Hodent ch.11).
2. **Default HUD shows only critical/frequent info**; occasional info appears contextually or auto-hides with one-button recall (Rogers Level 8; Hodent ch.11). Hodent warns against deleting the HUD wholesale "for immersion" — hide what is not needed, never what is critical.
3. **Place by attention:** detail is only sharp at the center of gaze, so peripheral widgets must be large, simple and iconic; critical status can sit near the reticle or on the character (diegetic) (Hodent ch.3; Rogers Level 5).
4. **Escalate** critical informative signs into inviting signs (low health pulses, sound joins) (Hodent ch.11).
5. **Express state in goal terms**, rounded when possible (Norman ch.2–3).
6. **Icons:** current metaphor, coded by color + shape, strong outline, distinct set, short labels for abstract icons; test with a form/function survey (Rogers Level 8; Hodent ch.3, ch.11).
7. **Color discipline:** reserve red for threat/damage; ≤3 font families and ≤3 text colors; never rely on color alone (Hodent ch.3, ch.11).
8. **Minimaps** in first/third-person games default to player-facing-up to cut mental rotation (Hodent ch.3).
9. **Layout:** group by proximity/similarity (Gestalt); keep the screen center clear; keep HUD inside platform safe margins (industry practice) (Hodent ch.3; Rogers Level 8).
10. **Sterile periods:** suppress non-essential toasts and invites during bosses, jumps and other high-load moments (Norman ch.5).

**Deliverable — HUD spec table:** `Element | Info conveyed | Priority (critical/frequent/occasional/rare) | Position | Visibility rule (always/contextual/on-demand) | Channels (visual/audio/haptic) | Escalation state`. Hand visuals to [UI art](../../game-art/references/09-ui-art.md).

### Procedure E — Menus and screen flow

1. **Draw the screen flowchart** first: boot → (accessibility/brightness setup) → title → play → pause → options → save/load → results → credits (Rogers Level 4, Level 8).
2. **Depth limit:** any screen reachable in ≤3 presses (Rogers Level 8).
3. **Organize by player activity**, not by subsystem: merge loadout, consumables, party and queue into one pre-mission screen rather than distant tabs (Norman ch.4, ch.6).
4. **Sort by frequency**; the pause button also closes pause; frequent actions get large, close targets (Fitts) and short lists (Hick–Hyman) (Rogers Level 8; Hodent ch.10–11).
5. **Consistent navigation:** same confirm/back bindings everywhere; respect platform/regional conventions (Hodent ch.11; Norman ch.3).
6. **Instant, toy-like feedback** on hover/select; menus can carry game feel (Hodent ch.12).
7. **Saves:** autosave plus clearly labeled slots (time, chapter, thumbnail); warn about distance to last checkpoint on quit (Rogers Level 8; Hodent ch.11).
8. **Waits:** animated activity indicator and progress bar; under-promise estimates rather than stalling at 99% (Hodent ch.13; Norman ch.2).

**Deliverable:** screen-flow list or diagram with, per screen: purpose, entry/exit paths, default focus, back behavior, and press count from gameplay.

### Procedure F — Error prevention and recovery ladder

Apply in order; stop when the risk is covered (Norman ch.5; Hodent ch.11):
1. **Remove the error** (constraint, lockout: can't sell equipped/favorited gear).
2. **Separate** opposite or destructive controls physically and visually.
3. **Forgive** in core play: generous hit/hurt boxes, ledge tolerance, input buffers (Hodent ch.11).
4. **Undo / buyback / grace window** — preferred over confirmation.
5. **Confirm sparingly**, only for irreversible loss; show the exact object and consequence; make the destructive path break habit (e.g., hold or typed word for permanent deletion).
6. **Recover:** nearby checkpoints, respec, plain-language errors that state the fix, crash-safe autosave.

Confirmations on routine actions train players to click through, then fail exactly when needed (Norman ch.5). Also run **sensibility checks** for extreme values (spending nearly all currency at once) (Norman ch.5).

### Procedure G — Accessibility baseline (ship-blocking defaults)

- Surface key options at **first launch** (subtitles, text size, colorblind support, difficulty) (Hodent ch.11).
- Sweep five barrier types: **motor, hearing, speech, vision, cognitive** (Hodent ch.11, citing Ian Hamilton).
- Full control remapping, hold/toggle choice, sensitivity, one-handed viability where feasible; invert-Y option (Hodent ch.11; Rogers Level 7).
- Scalable text/UI, legible subtitles with backing plate, never color alone, visual equivalents for critical audio (Hodent ch.11; Rogers Level 15).
- Difficulty/assist options offered openly; never silently lower difficulty, offer it (Rogers Level 13).
- No-stigma labels ("comfort", not "disabled mode") (Norman ch.6).
- Check against current platform accessibility guidelines and the community Game Accessibility Guidelines (industry practice).

### Procedure H — Friction audit: intended challenge vs. accidental friction

1. List every point where testers hesitated, erred, died or quit.
2. Tag each **Intended** (the designed skill/knowledge test) or **Accidental** (UI, camera, controls, readability, unclear goal) (Norman ch.6).
3. Use Five Whys; ban "player didn't read" as a final cause (Norman ch.5).
4. Accidental → fix with this module. Intended → keep, but ensure crisp, fair feedback so failure is understood ("why did I die?" must be answerable) (Hodent ch.12; Norman ch.6).

**Deliverable:** `Friction point | Observed behavior | Intended/Accidental | Root cause | Fix | Retest result`.

### Procedure I — UX testing hooks

- **Before building**, attach a verification signal and (optionally) a telemetry event to each onboarding row: first use of verb, time-to-first-success, prompt re-trigger count, deaths per hazard, menu exits/backtracks, quit points (Hodent ch.15).
- Verify every exit path logs (no silent drops) (Hodent ch.15).
- Test **objectively**: recall questions, labeling a lettered HUD screenshot — not "was it clear?" (Hodent ch.14).
- Observe silently; never rescue or explain (Totten ch.3; Hodent ch.14).
- Run small rounds of ~5 fresh target players, fix, repeat (Norman ch.6). Pair telemetry (what/where) with observation (why) (Hodent ch.15; Norman ch.6).
- Early icon survey: one unlabeled icon per page, random order, ask form then function; confidently wrong consensus → replace (Hodent ch.3, ch.11).
- Full protocols: [14-playtesting.md](14-playtesting.md).

---

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Players stall in the first minutes | Unclear goal; no signifier for first action; text-wall start | Landmark + lit path; first verb in first seconds; cut opening exposition |
| Players "forget" a mechanic later | Massed teaching, no spaced reuse (storage); taught during combat (encoding) | Interleave A/B/A+B; reteach in new context; persistent hint |
| Tutorial prompts ignored | Shown during high load, too wordy, or auto-dismissed | Trigger at moment of need, <8 words, persist until done |
| Testers press wrong buttons repeatedly | Poor mapping; inconsistent bindings across states; convention break | Remap to convention; same verb = same button everywhere |
| "Why did I die?" | Untelegraphed threat; missing feedback; unreadable cause | Telegraph + death feedback that names the cause; check readability |
| Players walk into hazards | Hazard not distinct from scenery; lighting lures into danger | Unique hazard look; light leads to safety; demonstrative intro |
| Players miss obvious cues | Inattentional blindness under load; single-channel cue | Add 2+ modalities; place cue at gaze; teach during calm |
| Menu dives and backtracking | Device-centered tabs; depth >3; poor defaults | Activity-centered screen; flatten; frequency sort |
| Accidental sells/deletes/quits | Look-alike icons, no lock, no undo | Lock + undo/buyback; distinct shapes; diverge destructive flow |
| Confirmation spam clicked through | Confirms on routine actions | Remove routine confirms; reserve for irreversible loss |
| Players use exploits to skip sections | Tedious friction (long reruns, harsh timers) | Checkpoint closer; shorten repeated segments |
| Early quits with no visible obstacle | No meaning/goal; onboarding feels like homework | Hook first, teach inside exciting context; show short/mid/long goals |
| Testers say "it's fine" but fail tasks | Self-blame and social bias | Rely on behavioral signals and objective recall tests |
| Returning players lost after a break | Storage/recall decay | Resume recap, objective tracker, re-show controls |

---

## Checklist

**Onboarding**
- [ ] Target audience and one-sentence conceptual model written down
- [ ] Onboarding plan table exists, prioritized 0–3, with difficulty ratings and a "why" per item
- [ ] One new mechanic per scene; no consecutive Difficult items; spaced reuse planned
- [ ] Every Moderate/Difficult item taught by doing in a safe space with no fatal first-try penalty
- [ ] Each item has an observable verification signal (and telemetry event if available)
- [ ] Narrative wrapper written after the learning order
- [ ] No tips during combat, over dialogue, or auto-expiring
- [ ] Resume recap and re-readable codex exist

**Interaction and feedback**
- [ ] Interactables distinct from scenery; no false affordances or invisible walls
- [ ] Every valid input acknowledged within ~0.1 s on 2+ channels; invalid inputs explain why
- [ ] Controls follow platform/genre conventions or the break is deliberate and taught
- [ ] Modes minimized and the active mode is obvious

**HUD and menus**
- [ ] HUD spec table done; default HUD shows only critical/frequent info
- [ ] Peripheral elements bold and iconic; red reserved for danger; no color-only coding
- [ ] Status expressed in goal terms
- [ ] Any screen reachable in ≤3 presses; menus grouped by activity
- [ ] Autosave on; quit warns about lost progress

**Errors and accessibility**
- [ ] Destructive actions locked, separated, and undoable; confirms only for irreversible loss
- [ ] Accessibility options at first launch; five barrier types swept
- [ ] Remapping, text scaling, subtitles, hold/toggle, difficulty/assist options present

**Challenge vs. friction**
- [ ] Friction audit done; every accidental friction point has a fix or a justification
- [ ] Every intended failure gives clear, fair feedback
- [ ] External (non-team) players tested; no team member explained anything during sessions

---

## Numbers and rules of thumb

All are heuristics; verify with your own playtests.

| Rule | Value | Source |
|---|---|---|
| Working-memory capacity | ~3–4 items (adults; lower under stress) | Hodent ch.4 |
| Practical cap on simultaneous unpinned items | 3–5 chunks | Norman ch.3 |
| Feedback latency before lag is felt | ~0.1 s | Norman ch.1–2 |
| Channels for critical alerts | ≥2 (visual + audio, haptic if available) | Hodent ch.5 |
| Extra modalities when a cue is missed | add ≥2 more | Totten ch.3 |
| New mechanics per tutorial scene | 1 | Totten ch.8 |
| New elements per level | ~2–3 | Rogers Level 4 |
| Tutorial text per step | under ~8 words | Totten ch.8 (Stegman essay) |
| Loading-screen tips | ≤3 simple, why over how | Hodent ch.13 |
| Menu depth | ≤3 presses to any screen | Rogers Level 8 |
| Font families / text colors | ≤3 / ≤3 | Hodent ch.11 |
| Look-alike controls before mapping errors spike | 3+ identical items → differentiate | Norman ch.4 |
| Open problems at once (adventure/puzzle) | ≤3 | Totten (Pruett essay) |
| Hook window before quitting | ~30 s casual mobile; longer in committed contexts | Totten (Stegman essay) |
| Recall after a break | Test unprompted reuse after a relevant delay. Re-teach only what the player needs | Hodent ch. 4 |
| Color-independent cues | Match information using shape, labels or other cues and test in context | Hodent ch. 3 |
| Usability test round | ~5 players, iterate multiple rounds | Norman ch.6 |
| Think-aloud / task-analysis samples | ~6 / ~15 | Hodent ch.14 |
| Decision time vs. options | grows with log of option count (Hick–Hyman) | Hodent ch.10 |
| Target acquisition | bigger and closer is faster (Fitts) | Hodent ch.10 |

---

## Genre notes

| Genre / context | Specific guidance |
|---|---|
| **F2P / mobile** | Near-zero tolerance for early friction; hook within the first minute; thumb-arc layout, large targets, rare settings in corners; touch has no resting signifiers, so add swipe/drag indicators (Hodent ch.11, ch.13; Norman ch.4; Totten Stegman essay) |
| **Console / gamepad** | Couch-distance legibility; consistent confirm/back; virtual cursors need acceleration and snapping; beware modifier/radial mode errors (Hodent ch.11; Norman ch.4) |
| **PC / mouse & keyboard** | Dense HUDs acceptable; hover feedforward; screen-edge targets; always pair hotkeys with clickable equivalents (Hodent ch.10; Norman ch.7) |
| **VR / spatial** | Never take camera control; on-object mapping and physical handles; skeuomorphic bridges for unfamiliar interactions (Hodent ch.12; Norman ch.4) |
| **Action / soulslike / rhythm** | Difficulty lives in timing, never in UI; no modal pop-ups mid-fight; readable telegraphs; fast retry (Norman ch.6; Rogers Level 10) |
| **Platformer** | Forgiving hurtboxes, ledge tolerance, non-fatal first fall; no leaps of faith (Hodent ch.11; Totten ch.4) |
| **Puzzle / metroidvania** | Hidden parts are valid challenge, but base rules must stay honest; show door before key; never mix what-to-do puzzles with hard execution (Norman ch.6; Rogers Level 12; Totten Pruett essay) |
| **Strategy / RPG / sim** | Progressive disclosure of depth; bullet + bar comparisons; undo/respec; clarify modes (Norman ch.6; Hodent ch.11) |
| **Horror / stealth** | Withheld info and panic are intended; keep menus, saves, settings fully usable (Norman ch.6; Hodent ch.10) |
| **MOBA / competitive** | Short onboarding must still teach fatal rules; shop undo; bot practice before ranked (Hodent ch.11–12) |
| **Open world** | Persistent objective and prompts; landmarks; resume recaps; teaser of later content (Hodent ch.4, ch.12; Totten ch.4) |
| **Kids** | Lower working-memory and stress tolerance; minimal reading; simple controls (Hodent ch.4; Rogers Level 2) |

---

## Pitfalls

- **Text-wall or front-loaded tutorial** that teaches everything before play (Hodent ch.4, ch.8; Totten ch.8).
- **Kitchen-sink first level** dumping all mechanics at once (Totten ch.3, ch.8).
- **Tutorial as UI patch:** explaining a confusing interface instead of fixing it (Hodent ch.11).
- **Context without meaning:** teaching a verb with no reason to use it yet (Hodent ch.12).
- **Fatal punishment during the first lesson** (Hodent ch.8).
- **Dual-task lessons:** tips over combat or dialogue (Hodent ch.5).
- **Vanishing critical info** (toasts that expire before being read) (Norman ch.3).
- **Minimalism that erases signifiers** for a sleek look (Norman ch.1).
- **Mixed metaphors:** half auto-doors, half manual; inconsistent confirm/back (Norman ch.3–4).
- **Confirmation fatigue** instead of undo (Norman ch.5).
- **Assist handoffs that hide core verbs** then drop players at an unassisted skill wall (Norman ch.5).
- **Breaking conventions for marginal gain** — keep the standard unless the new way is decisively better, and then commit fully (Norman ch.4).
- **Feature creep in UI:** extra currencies, tabs and options that bloat onboarding (Norman ch.6).
- **Judging clarity internally** or testing with friends and teammates (Hodent ch.2, ch.14).
- **Coaching testers** during sessions (Totten ch.3).
- **Treating accessibility as a late add-on** (Hodent ch.11).
- **Copying another game's tutorial wholesale** — extract the principle, design the lesson for your mechanics and audience.

---

## Related modules

- [03-player-psychology.md](03-player-psychology.md) — attention, memory, motivation, emotion foundations
- [04-difficulty-and-pacing.md](04-difficulty-and-pacing.md) — flow, difficulty curves, failure design, assist options
- [08-level-design.md](08-level-design.md) — teaching through space, landmarks, signposting, tutorial levels
- [14-playtesting.md](14-playtesting.md) — test protocols, surveys, analytics, reporting
- [../../game-art/references/04-gameplay-readability.md](../../game-art/references/04-gameplay-readability.md) — silhouettes, contrast, VFX/audio priority
- [../../game-art/references/09-ui-art.md](../../game-art/references/09-ui-art.md) — HUD/menu visuals, icons, typography

---

## Sources

- Celia Hodent, *The Gamer's Brain: How Neuroscience and UX Can Impact Video Game Design* (CRC Press, 2018) — primary.
- Don Norman, *The Design of Everyday Things*, Revised & Expanded Edition (Basic Books, 2013) — primary.
- Scott Rogers, *Level Up! The Guide to Great Video Game Design* (Wiley, 2010 text) — HUD, menus, screen flow, tutorial ramps.
- Christopher W. Totten, *An Architectural Approach to Level Design*, 2nd ed. (CRC Press, 2019) — tutorial levels, teaching through space, signifier iteration (including contributor essays by Stegman and Pruett).

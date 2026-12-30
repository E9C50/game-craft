# Design Lenses: Review Question Library

[Review method](#how-to-run-a-lens-review-quick-start) · [Frameworks](#frameworks) · [Question library](#the-lens-library) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist-for-the-review-itself) · [Estimates](#numbers-and-rules-of-thumb-heuristics-not-laws) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

This module is a library of original review question sets ("lenses"), grouped by theme, for stress-testing any game design: a one-line pitch, a GDD, a prototype, or a live game with data. A lens is a deliberate change of viewpoint. Each one surfaces problems the other viewpoints miss, and no single lens is enough (Schell, lens method throughout). Use this module to decide **which questions to ask**, **what answers should worry you**, and **how to report findings** so the boss gets a short, ranked list of fixes instead of a pile of opinions. The deeper "how to fix it" material lives in modules 01–14.

## How to run a lens review (quick start)

1. **Restate the goal.** Write one sentence each for the target player, the intended experience, and the platform/session context. If you can't, run themes EX and PM first. Every other answer depends on these.
2. **Pick 3–5 themes** using the selector below. Always include **EX (experience & fun)**. Add ET (ethics) whenever the design involves minors, money, or sensitive themes.
3. **Answer every question in the chosen themes** about *this* design, in writing, citing evidence: a doc section, a prototype observation, playtest data, or explicit reasoning. Mark each answer *Healthy / Concern / Red flag / Unknown*. "Unknown" counts as a finding: it becomes a test to run.
4. **Check the red-flag lists.** Any answer that matches one is a finding.
5. **Find root causes.** Trace each symptom down to the rule, number, asset, or UI element behind it before you propose a fix (Schell ch.5; Hunicke et al., M→D→A). Look for one cause that explains several symptoms.
6. **Rank findings** by impact on fun and retention (see severity scale), then by confidence, then by cost to fix.
7. **Propose fixes**, each with a cheap way to verify it (prototype, playtest question, metric). Prefer systemic changes over narrow patches (S&Z, Knizia essay).
8. **Report** in the format below. Lead with the top 3, and include what already works so it doesn't get "fixed" away (Hodent ch.14).

### Theme selector

| Request / situation | Run these themes |
|---|---|
| New concept or pitch | EX, PM, CL, TP, ET |
| "It's boring" | EX, CL, DS, CP, CS |
| "Too hard" / early quitting | CP, OL, UI, FF |
| "Feels bad to play" | FF, UI, CP |
| "No reason to come back" | RT, ER, PM, SO |
| Economy, loot or progression design | ER, BF, CS, MF |
| PvP or co-op feature | SO, BF, CS, ET |
| Story-heavy game | WS, CH, SL, EX |
| Level or map review | SL, CP, UI |
| F2P / store design | MF, ER, RT, ET |
| Milestone or scope review | TP, EX, CL |

### Severity scale (adapted from Hodent ch.14)

- **Critical:** breaks the core promise, blocks progress, or drives players away early (unclear goal, unfair death, dominant strategy in the core loop, pay-to-win). Fix before anything else.
- **Major:** noticeably cuts fun or retention for many players (flat mid-game, dead currency, confusing HUD element).
- **Minor:** polish, or affects few players.
- Raise a finding one level if it touches a core pillar or monetization (Hodent ch.14).

### Output format for review findings

```markdown
## Lens Review: <design name> (<date>)
Goal restated: <player> / <intended experience> / <context>
Themes run: EX, CP, OL, UI (why: <request>)

### Top 3 findings
1. <one-line headline> (Critical): fix: <one line>

### Findings
| ID | Lens Q | Finding + evidence | Severity | Confidence | Root cause | Proposed fix | How to verify | Module |
|---|---|---|---|---|---|---|---|---|
| F1 | CP4 | Testers solve the level-3 puzzle type in <2 min, then idle (obs. 4/5 testers) | Major | High | Variations unlock too slowly | Introduce modifier B in level 3, not 6 | Re-test: time-to-solve, idle time | 04 |

### What works (keep)
- <strength + evidence>

### Unknowns → tests to run
- <question> → <prototype/playtest/metric>
```

## Key ideas

- **The design is not the experience.** You ship rules and content. Players live through a subjective experience. Review the experience you expect from the design, and test to confirm it (Schell ch.2; Hunicke et al.).
- **Review backwards and fix forwards.** Players meet the aesthetics first, then the dynamics, then the mechanics. Start each review from the intended feeling, and then trace failures down to code and numbers (Hunicke et al.).
- **Meaningful play means the player can see each choice's result and the result matters later** (S&Z ch.3). Most "boring" or "arbitrary" complaints come from a break in one of those two links.
- **Fun runs out when learning runs out.** A finite pattern space eventually gets solved, so ask what the player is learning and when they'll be done (Koster ch.2–3).
- **Fairness is about how a loss feels.** Players accept losing when they can trace it to their own choices. They reject results that look rigged or unexplained (Schell ch.11; Hodent ch.7).
- **Wanting to play beats having to play.** Hooks built on obligation or fear of loss lift short-term numbers and then sour players on the game (Schell ch.11; Hodent ch.6, ch.12).
- **The team can't judge its own clarity.** The curse of knowledge makes developers blind to novice confusion, so answers about clarity need outside testers (Hodent ch.2).
- **"Unknown" is an honest answer.** Turn it into a cheap test rather than guessing (Schell ch.8, ch.28).
- **Lenses are viewpoints, not gates.** Some deliberately violate a "rule" (horror needs panic, puzzles need a single answer). Judge every answer against the intended experience (Hodent ch.10; S&Z ch.7).

## Frameworks

| Framework | How to use it in a review | When it fails |
|---|---|---|
| **MDA, both directions** (Hunicke et al.) | Name the target aesthetics. Check that dynamics produce them and that mechanics produce those dynamics. Trace bugs forward from M | Misses the UI/presentation layer. Bad UI can hide good dynamics (pair with UI theme) |
| **Discernable + integrated** (S&Z ch.3) | For each core verb, ask whether the result is perceivable now and whether it changes later state | Deliberately opaque art or mystery games may break it on purpose |
| **Anatomy of a choice** (S&Z ch.6) | Locate the failing stage: choice feels arbitrary → internal impact; "what do I do?" → how the choice is conveyed; "why did I lose?" → how the result is conveyed | Real-time play blurs the stages. Use it on paused moments or replays |
| **Ludeme audit** (Koster ch.7) | Check preparation, space, core mechanic, range of challenges, range of abilities, required skill, variable feedback, protection from veteran farming, cost of failure. A missing element predicts a specific failure (no skill → tedium, no preparation → pure chance) | Sandboxes and narrative toys omit win/fail rules by design |
| **Boredom triggers** (Koster ch.3) | Classify why interest died: solved too fast, depth that feels irrelevant, noise, variation too slow, variation too fast, fully mastered | Comfort or meditative play aims for low learning on purpose |
| **Elemental tetrad** (Schell ch.5) | Check that mechanics, story, aesthetics and technology support each other and that none is starved | Doesn't rank priorities. Pair it with the experience goal |
| **Rules / play / culture schemas** (S&Z ch.5, ch.10) | Fix locally in one schema, then check ripple effects in the other two | Tempts over-analysis of small features |
| **UX pillars** (Hodent ch.11–12) | Usability (signs & feedback, clarity, form follows function, consistency, workload, error recovery, flexibility) plus engage-ability (motivation, emotion, game flow) | Practice-derived, not validated. Don't use it to strip out intended friction |

## The lens library

Codes: EX experience, PM player/motivation, CL core loop, DS decisions, CP challenge/pacing, BF balance/fairness, CS chance/skill, ER economy/rewards, FF feedback/feel, UI interface, WS world/story, CH character, SL space/level, SO social, OL onboarding, RT retention, MF monetization, TP team/scope, ET ethics/originality.

### EX: Experience & fun
**Use when:** every review (run it first), new pitches, "it's not fun." **Basis:** Schell ch.2, 4; Hunicke et al.; Koster ch.2–5, 10.
- **EX1** In one sentence, what should a player feel during a session and just after quitting? Which current feature works against that most?
- **EX2** Rank the top three target aesthetics (challenge, discovery, fellowship, expression…). Does each major feature serve at least one?
- **EX3** Remove score, timers and rewards. Is the core verb still something people fiddle with for its own sake?
- **EX4** What pattern is the player learning, and roughly when will they have learned all of it?
- **EX5** Which kind of enjoyment carries the game: mastery, delightful surprise, physical skill, or social status? Is a weak mastery core being hidden by the others?
- **EX6** Where do the rules, content or opponents produce real surprise rather than predictable repetition?

**Red flags:** "fun" is the only stated goal. The feature list has no target emotion. The core verb is dull without its rewards. A game meant to last months exhausts its pattern in one session. Every surprise is authored (cutscenes) and none comes from the systems.

### PM: Player & motivation
**Use when:** defining the audience, a feature nobody uses, motivation design. **Basis:** Schell ch.3, 9, 11; Hodent ch.6, 12, 14.
- **PM1** Who exactly is the target player: venue, session length, genre literacy? Who is explicitly *not* the target?
- **PM2** Where does play feed competence, autonomy and relatedness, and which of the three is starved?
- **PM3** Place each motivator on a "want to ↔ have to" line. Which hooks rely on guilt, fear of loss or obligation?
- **PM4** Can a new player say why the next goal matters to *them*, right now?
- **PM5** Which features exist for the team's taste rather than the target player's habits?

**Red flags:** the audience is "everyone." The persona is the lead designer. External rewards are bolted onto tasks that were already fun, which risks overjustification (Hodent ch.6). Player-type taxonomies are used to predict individuals (Hodent ch.6).

### CL: Core loop & mechanics
**Use when:** concept and prototype reviews, "shallow" or "samey" feedback. **Basis:** S&Z ch.14, 23; Schell ch.12–13; Koster ch.4.
- **CL1** Write the core loop as *action → outcome → reward → next decision*. Does each step hand off cleanly to the next?
- **CL2** Can you state the win or progress condition in ten plain words or fewer?
- **CL3** Could an existing verb work on more object types instead of adding a new button?
- **CL4** Do objects affect each other in context-dependent ways, so that combinations emerge?
- **CL5** How many jobs does each rule, prop or resource do? Merge single-purpose clutter, but protect quirks that give character.
- **CL6** Is the structure new, or a reskin of a familiar one with more stuff? What new dimension does it add?

**Red flags:** dead ends in the loop diagram. Every new piece of content needs a new verb. Elements never interact. "Unless/except" patches keep piling up (Schell ch.13). The core is a reference game's structure with extra weapons (Koster ch.4).

### DS: Decisions & strategy
**Use when:** "nothing to think about," builds, loadouts, tactics. **Basis:** S&Z ch.3, 6, 19; Schell ch.13; Koster ch.7.
- **DS1** For each key choice, is the result visible right away *and* felt later?
- **DS2** Is there a dominant option? Name the counter to every strong choice.
- **DS3** Where does the player face a fork between a safe small gain and a risky large one?
- **DS4** Does the number of options match what players actually want to choose between?
- **DS5** Do moment-to-moment choices feed a longer strategic arc?
- **DS6** Must players prepare before a challenge, and is there more than one viable way to prepare?

**Red flags:** the community converges on one build. Options differ in name or skin but not in effect. Consequences hide inside invisible percentages (Hodent ch.12). Twenty options at first contact. Risky options are strictly worse in expected value.

### CP: Challenge & pacing
**Use when:** difficulty complaints, death or quit spikes, "it drags," level sequencing. **Basis:** Schell ch.10, 13, 16; Hodent ch.12; Koster ch.3–4, 7.
- **CP1** Sketch the intended intensity curve: hook, rising peaks, rests, climax, exit. Where does observed play depart from it?
- **CP2** Does challenge rise in a sawtooth (gain power → dominate → meet a new counter), or in a straight climb?
- **CP3** At what exact moments do testers lose focus? Was it a spike, a lull or a distraction?
- **CP4** Which boredom trigger applies: solved too fast, irrelevant depth, noise, variations too slow, variations too fast, or exhausted?
- **CP5** Can experts skip easy material? Can people who are struggling get help without being humiliated?
- **CP6** Is the cost of failure proportionate, and does the player know *why* they failed?

**Red flags:** a linear ramp with no breathers. The first boss is a wall. Players ask "why did I die?" Difficulty is tuned only by developers. Adaptive difficulty is noticeable or can be gamed by sandbagging (Schell ch.13). Time pressure lands on strategic thinking (Koster ch.4).

### BF: Balance & fairness
**Use when:** classes, factions, PvP, catch-up mechanics, "unfair" feedback. **Basis:** Schell ch.11, 13; S&Z ch.18, 20–21; Hunicke et al.; Koster ch.7.
- **BF1** Is the design symmetric or asymmetric, and does that fit the goal (clean skill ranking vs. varied, characterful matchups)?
- **BF2** Map the feedback loops. Which amplify a lead, which dampen it, and is each one capped?
- **BF3** Can a trailing player see a plausible route back? Do standings stay readable while catch-up works?
- **BF4** Would a loser accept the result as fair? Can every loss be traced to a decision?
- **BF5** Has it been attacked by optimizers and rules-lawyers, not just earnest players?
- **BF6** Is each supported player count balanced on its own?

**Red flags:** the first lead decides the match. Rubber-banding erases skill. Catch-up math is opaque. Outcomes come out of a black box (S&Z ch.8). Balance was checked only at one player count.

### CS: Chance & skill
**Use when:** RNG, crits, drops, card draws, "it feels rigged." **Basis:** Schell ch.12–13; S&Z ch.15.
- **CS1** What is the mix of skill, chance and strategy, and is it communicated honestly?
- **CS2** Does the *player's* skill grow, or only the character's numbers?
- **CS3** Has expected value been calculated with wasted overkill capped, and compared with how the odds *feel*?
- **CS4** Do random results create decisions afterward, or do they simply settle the outcome?
- **CS5** Does the overall outcome stay uncertain late in a session?

**Red flags:** streaks feel rigged because the gambler's fallacy was ignored. Stats inflate but no new decisions appear. A dice roll decides the winner after the skill phase. Summed rolls produce an unintended bell curve. RNG has indexing bugs (S&Z ch.15).

### ER: Economy & rewards
**Use when:** currencies, loot, crafting, unlocks. **Basis:** Schell ch.4, 13; S&Z ch.24, 27; Hodent ch.6, 12.
- **ER1** Does every currency and item buy something players want for in-game reasons?
- **ER2** List the sources and sinks for each resource. Where does stock pile up or run dry?
- **ER3** What is the mix of reward types (status, sustenance, access, new abilities)? Does each reward point toward the next goal?
- **ER4** What schedule does each reward follow (fixed or variable; per action or per time), and does it suit the activity?
- **ER5** Does reward size scale with effort, and do rewards stay fresh instead of becoming wallpaper?
- **ER6** Are penalties preventable, readable and outweighed by rewards? Could a penalty be turned into a bonus instead?

**Red flags:** dead currencies. Inflation. A tiny payoff for a long grind. An expected reward is withheld, which players feel as punishment (Hodent ch.6). Variable-ratio payouts are the main engine.

### FF: Feedback & feel
**Use when:** controls feel off, combat lacks punch, "did that work?" **Basis:** Schell ch.15; Hodent ch.11–12.
- **FF1** Does every input get a response within about 100 ms, in at least two senses?
- **FF2** Do blocked or invalid actions say why they failed?
- **FF3** Is moving around an empty test room enjoyable?
- **FF4** Do animations lock the player in too long before control comes back?
- **FF5** Does feedback carry a judgement (good, bad, how good)? Is the extra polish focused on success moments without hiding game state?

**Red flags:** silent actions. Wind-up lag. Visual-only feedback. Effects everywhere, so nothing stands out. A tutorial explaining what the feedback should show.

### UI: Interface & clarity
**Use when:** HUD, menus, icons, readability, overload. **Basis:** Schell ch.15; Hodent ch.3–4, 11.
- **UI1** Sort every piece of displayed information into constant, glance or occasional. Does on-screen prominence match?
- **UI2** In a half-second glance at peak chaos, does the biggest threat read first?
- **UI3** With text hidden, can new players tell what each icon or object does?
- **UI4** Does the same look always mean the same function, and do controls stay consistent across modes?
- **UI5** What must the player remember that the screen could show instead?
- **UI6** Which single slip costs the most, and is there a confirmation, undo or easy recovery?
- **UI7** Is it playable without sound, with color-blindness, low vision or one hand? Are those options offered at first launch?

**Red flags:** red used for both team color and danger. Icons that testers confidently misread. Color as the only signal. Critical text that disappears on its own. The HUD removed "for immersion" with nothing taking its place (Hodent ch.11).

### WS: World & story
**Use when:** narrative, setting, theme, story/mechanics fit. **Basis:** Schell ch.6, 17; Koster ch.5, 10; S&Z ch.26–27.
- **WS1** Who does the player get to *be*, and what do they get to *do*? Was that fantasy locked before the plot?
- **WS2** Does the core mechanic act out the story's central verb, or contradict it?
- **WS3** Can someone who skips every cutscene still state their goal and the stakes?
- **WS4** Does play produce stories players would retell? Are there tools to share them?
- **WS5** What single theme should every element serve, and which element argues against it?
- **WS6** Do store page, UI, props and terrain promise only what is actually interactive?

**Red flags:** a lore-first pitch. Story gated behind chores (Koster ch.5). The hero's obstacles differ from the player's challenges. Decorative props imply interactions that don't exist. Branches quietly converge without acknowledging the player's choice.

### CH: Character
**Use when:** avatars, companions, casts, villains. **Basis:** Schell ch.20; Hodent ch.11–12.
- **CH1** Is the avatar a blank surface for projection, an aspirational ideal, or a deliberate blend?
- **CH2** With names hidden, do three to five traits come through in dialogue, motion and silhouette?
- **CH3** Map the cast on warmth vs. dominance and draw their relationships. Where are the gaps or duplicates?
- **CH4** Which gameplay roles does the cast fill? Could one character carry two?
- **CH5** Who changes over the course of play, and does the player cause any of it?

**Red flags:** voice and personality added at the end. A static cast. Near-human faces with lifeless eyes. Companions who only hand out quests. Customization that's invisible during play, which wastes the attachment it could build (Hodent ch.12).

### SL: Space & level
**Use when:** levels, maps, arenas, open worlds. **Basis:** Schell ch.14, 18, 21; S&Z ch.27; Koster ch.4.
- **SL1** Reduce the space to nodes and edges. Is this layout (linear, hub, grid, web, open) right for the intended play?
- **SL2** Which landmarks, sightlines and lighting pull the player forward without arrows?
- **SL3** Does every prominent feature have a gameplay purpose? Is decoration clearly non-interactive?
- **SL4** Is scale consistent (character vs. doorways, eye height, camera clearance)?
- **SL5** When a player is stuck, are there parallel tasks or alternate routes?

**Red flags:** players lost or backtracking without purpose. Uniform mazes. False affordances (a ladder you can't climb). One mandatory bottleneck. A cramped camera.

### SO: Social & multiplayer
**Use when:** co-op, PvP, guilds, chat, community. **Basis:** Schell ch.24–25; Hodent ch.12; Koster ch.7; S&Z ch.21, 28.
- **SO1** What does multiplayer give that solo can't, and is that worth its much higher cost?
- **SO2** In co-op, do roles depend on each other, or could everyone solo side by side?
- **SO3** How are griefing routes (kill-stealing, blocking, trade scams, friendly fire) removed by design rather than policed?
- **SO4** With the sound off, can a spectator read momentum and great plays?
- **SO5** Is there a path from newcomer to regular to elder (teaching, organizing, creating)?
- **SO6** What stops veterans from farming beginners?

**Red flags:** "multiplayer" means parallel solo play. Open PvP right next to new players. Reports disappear with no response. Toxicity is left to a code of conduct alone, which is the weakest lever (Hodent ch.12).

### OL: Onboarding & learning
**Use when:** first-time experience, tutorials, new mechanics, complexity creep. **Basis:** Hodent ch.2, 4, 8, 13; S&Z ch.12, 24; Schell ch.14.
- **OL1** Is the path from launch to first meaningful action short, free of friction and playful?
- **OL2** List every learning item with priority and difficulty. Are two hard items ever taught back to back?
- **OL3** Is each mechanic taught by doing, in context, with a reason to care?
- **OL4** Is a first failure during a lesson safe and informative?
- **OL5** Do lessons come back at spaced intervals and in combination (A, then B, then A+B)?
- **OL6** Which unwritten rules or genre conventions won't the target player already know?

**Red flags:** walls of text over a paused game. A long opening cutscene. A tutorial covering for broken UI. Developers saying "it's obvious." No recap for returning players.

### RT: Retention & long-term goals
**Use when:** "no reason to return," meta-progression, live planning. **Basis:** Hodent ch.12; Schell ch.11, 25; Koster ch.3, 8; S&Z ch.28.
- **RT1** By the end of the first session, can players name a short-, mid- and long-term goal?
- **RT2** What is visible but locked (locks before keys) that pulls them forward?
- **RT3** Once the core patterns are mastered, what new variability takes over: deep math, other humans, user content, new structure?
- **RT4** Do return hooks invite rather than threaten? Missing a day should never punish.
- **RT5** What do the most invested players get after the main goal is done?
- **RT6** What do players bring into a session, take out of it, and do between sessions?

**Red flags:** nothing remains after the content ends. Streak resets. Later acts are completely invisible, with no teaser. Novelty is the only hook. The endgame is a grind of the same content.

### MF: Monetization fairness
**Use when:** any purchase: F2P, store, DLC, passes. Hand deep work to the `game-business` skill. **Basis:** Schell ch.11–12, 32, 34; Hodent ch.2, 7, 12, 15.
- **MF1** Does money buy content, expression or convenience, or does it buy power over other players?
- **MF2** Can a non-paying player progress and compete with dignity?
- **MF3** Do purchase prompts play on loss aversion ("pay or lose your loot") or artificial time pressure?
- **MF4** Are prices and bundles framed honestly, with no decoy tiers or fake reference prices meant to mislead?
- **MF5** Are odds for random paid rewards disclosed, and is spending visible and limitable, especially for minors? (industry practice)

**Red flags:** pay-to-win. Paid continues to protect accumulated loot (Schell ch.12). Fake discounts. A design that depends on a tiny group of big spenders. Little or no purchase friction for children.

### TP: Team, process & scope
**Use when:** plan or milestone reviews, "add more features." **Basis:** Schell ch.7–8, 28; S&Z ch.2; Hodent ch.13–14.
- **TP1** What three risks are most likely to kill the project, and what's the cheapest test for each this week?
- **TP2** Was the core tested early as an ugly prototype?
- **TP3** If the budget were cut in half, what shippable game would remain?
- **TP4** Does every feature trace back to the experience goal, with a written reason?
- **TP5** Who outside the team played it recently, and what changed as a result?

**Red flags:** core systems still not playable at the halfway mark (Schell ch.8). Polished prototypes that discourage criticism. Docs standing in for play. Scope growing after every playtest. Multiplayer added as a checkbox.

### ET: Ethics & originality
**Use when:** briefly in every review; in full for minors, money, chat, or sensitive themes. **Basis:** Schell ch.33–34; Koster ch.10, epilogue; S&Z ch.24; Hodent ch.12.
- **ET1** What could heavy play change in people's lives, for good (skills, connection) and for ill (compulsion, toxicity, money harm)?
- **ET2** Reskin test: put the same rules under a repugnant theme. What is the current theme actually saying?
- **ET3** At full scale, which rare harm becomes frequent (stranger contact, harassment, minors spending)?
- **ET4** Would players, thinking back later, endorse the time they spent, or did the design trap them?
- **ET5** Is the design original? Referenced games should inform principles only: no copied names, characters, content, assets or distinctive presentation.

**Red flags:** "addictive" used as praise (S&Z ch.24). Daily obligations. Dark patterns. Open chat with minors and no safety design. A design doc that reads like a clone of a named game.

## Diagnose problems

| Symptom | Run first | Likely cause | Fix direction |
|---|---|---|---|
| Testers say "fine" but never replay | EX3–4, CP4, RT3 | Pattern exhausted, or the core isn't intrinsically fun | Deepen the core verb, add variability ([02](02-core-loops-and-mechanics.md)) |
| Everyone uses the same strategy | DS2, BF2, CS4 | Dominant option or runaway loop | Add counters, cap loops ([05](05-numbers-and-balance.md)) |
| "Unfair" / "rigged" | BF4, CS1, CS3, FF2 | Unexplained losses, odds that feel wrong | Surface causes of failure, tune perceived odds |
| Quits within the first minutes | OL1–3, UI3, EX1 | Friction, unclear goal, text walls | Teach by doing, cut the intro ([10](10-onboarding-and-ux.md)) |
| Mid-game drop-off | CP1–2, RT1–2 | Flat curve, no visible next goal | Sawtooth pacing, tease locked goals ([04](04-difficulty-and-pacing.md)) |
| Feels unresponsive | FF1, FF4 | Latency, long commitment animations | Tighten input and cancel windows ([07](07-game-feel.md)) |
| Currency piling up | ER2, ER1 | More sources than sinks, nothing desirable to buy | Add sinks and wanted goods ([06](06-economy-design.md)) |
| Co-op players ignore each other | SO2, CL4 | No real interdependence | Split abilities or information ([12](12-multiplayer-and-social.md)) |
| Story skipped and resented | WS2–3, CH5 | Story fights the verbs, cutscenes gate play | Carry story through the mechanics ([09](09-narrative-design.md)) |
| Players lost | SL2–3, UI1 | Weak landmarks, misleading decoration | Sightlines, landmarks ([08](08-level-design.md)) |
| Team argues in circles | TP1, TP4, EX1 | No shared experience goal | Restate goal, prototype the dispute ([13](13-design-process-and-prototyping.md)) |

## Checklist (for the review itself)

- [ ] Target player, intended experience and context restated in one line each
- [ ] 3–5 themes chosen to fit the request; EX included; ET included if minors, money or chat are involved
- [ ] Every question answered with evidence or marked Unknown
- [ ] Red-flag lists checked for each theme
- [ ] Root cause found for each finding (rule, number, asset or UI element)
- [ ] Findings ranked by severity, then confidence, then cost
- [ ] Every fix has a cheap verification step
- [ ] Clarity claims backed by outside testers, not team opinion
- [ ] Strengths listed so they survive the fixes
- [ ] Unknowns converted into a test plan ([14](14-playtesting.md))
- [ ] Originality checked: references used for principles only

## Numbers and rules of thumb (heuristics, not laws)

- **~100 ms** input-to-feedback ceiling. Longer feels broken (Schell ch.15).
- Critical alerts should use **≥2 senses** (Hodent ch.5).
- Working memory holds about **3–4 items** for active processing, fewer under stress (Hodent ch.4). Don't ask players to juggle more.
- An element that serves **fewer than two purposes** is a candidate to cut or merge (Schell ch.13).
- Schell reports that roughly **8 in 10** "not fun" prototypes lacked a safe-vs-risky choice. Check DS3 first (Schell ch.13).
- Online multiplayer costs about **4×** the effort of single-player to build and balance (Schell ch.24).
- Have an ugly playable core by about **20% of the schedule** (S&Z ch.2). All core systems should be playable by the **50% mark** (Schell ch.8).
- A **halved budget** should still leave a shippable game (Schell ch.8).
- Long games are judged on their **first five minutes** (S&Z ch.24).
- When tuning, **double or halve** a value rather than nudging it ±10% (Schell ch.13).
- At **5M players**, a one-in-a-million harm happens about **5 times** (Schell ch.34).
- Social casino: a weekly win rate between **25% and 75%** retained best. Both extremes hurt (Hodent ch.12). This is genre-specific.

## Genre notes

| Genre | Themes that matter most | Specific guidance |
|---|---|---|
| Action / platformer | FF, CP, SL | Forgiving hitboxes and ledges, non-fatal first failure (Hodent ch.8, 11) |
| Competitive PvP | BF, SO, CS, UI | Readable for spectators; non-kill and personal-best stats soften losses (Schell ch.24; Hodent ch.12) |
| RPG / progression | CS2, ER, DS | Make sure player decisions grow, not just character numbers (Schell ch.12) |
| Strategy | DS, BF2, CS5 | No time-attack on strategic thinking; hunt dominant strategies (Koster ch.4; S&Z ch.19) |
| Puzzle | OL, SL5, CP4 | Visible progress, parallel puzzles, tiered hints (Schell ch.14) |
| F2P / mobile | MF, RT4, OL1 | Tolerance for friction is near zero; streaks must not punish (Hodent ch.12–13) |
| Narrative adventure | WS, CH, EX6 | Story readable without cutscenes; mechanics act out the theme (S&Z ch.26) |
| Co-op | SO2, SO3 | Shared systemic threat beats "please cooperate" rules (S&Z, Knizia essay) |
| Sandbox / sim | CL4, RT6, WS4 | Small goals inside open play; retelling tools (S&Z ch.7, 26) |
| Horror | UI, FF | Intended panic is valid. Don't "fix" deliberate low visibility (Hodent ch.10) |
| Kids / family | ET, OL, MF | Stranger safety, spending protections, simple input (Schell ch.9, 34) |
| VR | FF, SL4 | Presence breakers (sickness, offset limbs) outrank gameplay issues (Schell ch.22) |

## Pitfalls

- **Running all 19 themes.** It produces checklist fatigue and shallow answers. Go deep on 3–5.
- **Opinions dressed as findings.** Every finding needs evidence or an Unknown tag.
- **Trusting team judgement on clarity** (curse of knowledge, Hodent ch.2).
- **Fixing symptoms.** A new tutorial popup won't fix a confusing mechanic (Hodent ch.11).
- **Narrow patches** instead of systemic features (S&Z, Knizia essay).
- **Treating lenses as laws.** Judge against the intended experience. Horror, puzzles and comfort games break "rules" on purpose.
- **Reviewing only the rules.** Also check play (feel, social) and culture (theme, ethics) (S&Z ch.5).
- **Hindsight dismissal.** Calling test findings "obvious" after the fact (Hodent ch.10).
- **Copying the reference game's fix.** Extract the principle and design an original solution.

## Related modules

- [01-fun-and-motivation.md](01-fun-and-motivation.md) · [02-core-loops-and-mechanics.md](02-core-loops-and-mechanics.md) · [03-player-psychology.md](03-player-psychology.md)
- [04-difficulty-and-pacing.md](04-difficulty-and-pacing.md) · [05-numbers-and-balance.md](05-numbers-and-balance.md) · [06-economy-design.md](06-economy-design.md)
- [07-game-feel.md](07-game-feel.md) · [08-level-design.md](08-level-design.md) · [09-narrative-design.md](09-narrative-design.md)
- [10-onboarding-and-ux.md](10-onboarding-and-ux.md) · [11-retention-and-long-term-engagement.md](11-retention-and-long-term-engagement.md) · [12-multiplayer-and-social.md](12-multiplayer-and-social.md)
- [13-design-process-and-prototyping.md](13-design-process-and-prototyping.md) · [14-playtesting.md](14-playtesting.md)
- Compact version: [../checklists/design-review.md](../checklists/design-review.md)

## Sources

- Jesse Schell, *The Art of Game Design: A Book of Lenses*, 3rd ed. (2019/©2020). The lens method and thematic coverage; all questions here are newly written.
- Raph Koster, *A Theory of Fun for Game Design*, 2nd ed. (2013).
- Robin Hunicke, Marc LeBlanc & Robert Zubek, "MDA: A Formal Approach to Game Design and Game Research" (2004).
- Celia Hodent, *The Gamer's Brain* (2017/©2018).
- Katie Salen & Eric Zimmerman, *Rules of Play* (2003/©2004), including the Reiner Knizia essay.

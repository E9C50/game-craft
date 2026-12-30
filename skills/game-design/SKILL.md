---
name: game-design
description: >-
  Senior game designer knowledge and workflows for making games that are fun and keep
  players coming back. Use this skill when designing, reviewing, diagnosing or tuning
  any part of a game's design: core fantasy and fun, core loops and mechanics, player
  psychology and motivation, difficulty curves and pacing, numbers and balance
  spreadsheets, progression and in-game economies, game feel and controls, level design,
  narrative and quests, onboarding/tutorials and UX, retention and long-term goals,
  multiplayer/social systems, prototyping and playtesting, or genre-specific design
  (platformer, action, roguelite, RPG, strategy, deckbuilder, sim, puzzle, idle, and more).
---

# Game Design

Distilled from the field's canonical design literature (see [SOURCES.md](SOURCES.md)).
The single goal behind every module: **players want to start, want to keep playing, and
want to come back.**

## Pick a mode

| Mode | Trigger | Workflow |
|---|---|---|
| **Design** | "Design X", new game/system/feature | 1) Name the player experience goal. 2) Draft the core loop. 3) Pick mechanics that create meaningful decisions. 4) Plan difficulty and progression. 5) Specify numbers in a data table. 6) Define how it will be playtested. Use the templates. |
| **Review** | "What do you think of this design?" | Run [checklists/design-review.md](checklists/design-review.md) and the relevant lenses in [references/15-design-lenses.md](references/15-design-lenses.md). Rank issues by impact on fun and retention. |
| **Diagnose** | "Boring", "too hard", "players quit at X" | Map the symptom to causes with the table below, propose tests to confirm, then fix. |
| **Tune** | "Balance this", "fix the numbers" | Use [references/05-numbers-and-balance.md](references/05-numbers-and-balance.md); produce a revised table (CSV) with the reasoning for each change. |
| **Explain** | "Why does X work?", "teach me Y" | Explain the principle, show an example from a known genre, give a small exercise. |

## Symptom → cause map (Diagnose mode)

| Symptom | Likely causes | Modules |
|---|---|---|
| Boring | No meaningful choices; dominant strategy; flat interest curve; weak feedback; mastery reached too early | 01, 02, 04, 07 |
| Too hard / early quitting | Difficulty spike; untaught skill; unclear goal; information overload; unreadable threats | 04, 10, 14 |
| Feels bad to control | Input latency; poor acceleration curves; missing feedback (animation, VFX, audio, camera) | 07 |
| Lost / confused | Weak landmarks and sightlines; no clear goal; poor signposting | 08, 10 |
| No reason to return | Weak long-term goals; progression plateaus; content runs out; no social pull | 11, 06, 12 |
| Economy broken | Faucets exceed sinks; runaway feedback loops; inflation | 06, 05 |
| Story ignored | Story conflicts with player agency; exposition dumps; no player-driven stakes | 09 |

## Knowledge modules

| # | Module | Read when |
|---|---|---|
| 01 | [Fun and motivation](references/01-fun-and-motivation.md) | Defining why a game is fun; player types and motivations |
| 02 | [Core loops and mechanics](references/02-core-loops-and-mechanics.md) | Designing the moment-to-moment, session and long-term loops; meaningful decisions; emergence |
| 03 | [Player psychology](references/03-player-psychology.md) | Perception, attention, memory, emotion, rewards, cognitive load |
| 04 | [Difficulty and pacing](references/04-difficulty-and-pacing.md) | Flow, difficulty curves, interest curves, failure design |
| 05 | [Numbers and balance](references/05-numbers-and-balance.md) | Cost curves, progression curves, probability, balancing with spreadsheets |
| 06 | [Economy design](references/06-economy-design.md) | Resources, faucets and sinks, feedback loops, inflation, internal economy modeling |
| 07 | [Game feel](references/07-game-feel.md) | Controls, responsiveness, juice, tuning movement and combat |
| 08 | [Level design](references/08-level-design.md) | Space, flow, landmarks, pacing, teaching through levels |
| 09 | [Narrative design](references/09-narrative-design.md) | Story structure, characters, branching, environmental storytelling, quests |
| 10 | [Onboarding and UX](references/10-onboarding-and-ux.md) | Tutorials, usability, signposting, information hierarchy |
| 11 | [Retention and long-term engagement](references/11-retention-and-long-term-engagement.md) | Goals, progression, collections, habits, live content |
| 12 | [Multiplayer and social](references/12-multiplayer-and-social.md) | Co-op, competition, matchmaking, community |
| 13 | [Design process and prototyping](references/13-design-process-and-prototyping.md) | Ideation, paper/digital prototypes, iteration, documentation, scope |
| 14 | [Playtesting](references/14-playtesting.md) | Planning, running and analyzing playtests; turning feedback into changes |
| 15 | [Design lenses](references/15-design-lenses.md) | Question sets for reviewing any design |

## Genre playbooks

[genres/_index.md](genres/_index.md) lists playbooks for common genres. Each covers the
core fun, core loop, key systems, difficulty and number levers, retention hooks,
premium vs F2P fit, and common mistakes.

## Templates and checklists

Templates: [one-page design](templates/one-page-design.md) ·
[GDD](templates/gdd.md) · [core loop](templates/core-loop.md) ·
[balance sheet](templates/balance-sheet.md) · [level beat chart](templates/level-beat-chart.md) ·
[playtest script](templates/playtest-script.md) · [retention plan](templates/retention-plan.md)

Checklists: [design review](checklists/design-review.md) ·
[balance review](checklists/balance-review.md) · [level review](checklists/level-review.md)

## Working rules

- Design for a specific player experience first; mechanics serve it.
- Every number lives in a table with units and a reason. Deliver CSV when numbers matter.
- Prefer prototypes and playtests over debate. Say what to test and how to measure it.
- Hand art questions to `game-art`, monetization to `game-business`, engine work to `game-director`'s engine protocol.
- Make original designs; use other games as references for principles only.

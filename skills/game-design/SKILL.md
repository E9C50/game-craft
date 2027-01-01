---
name: game-design
description: >-
  Design, review and tune game mechanics, difficulty, controls, levels, progression,
  counterplay, reward odds, resource economies, retention, narrative, multiplayer,
  Metroidvania maps, match-three and merge puzzles, collection RPGs and gacha,
  auto battlers, MMOs, fighters, stealth, immersive simulations and playtests. Use when a game feels boring,
  unfair or confusing, a combat CSV needs revision, a drop guarantee or shared pool needs checking, or a genre idea needs
  playable rules, a prototype or an observable test.
---

# Game Design

Start from the player’s decision. Preserve the requested scope and work on the provided project or data when available. Give a concrete change or the requested analysis. For a hybrid game use [the genre index](genres/_index.md) to choose a primary playbook and only the necessary secondary mechanic.

## Pick a mode

| Mode | Trigger | Workflow |
|---|---|---|
| **Design** | "Design X", new game/system/feature | Identify a player goal, specify the smallest repeatable decision, give rules and a failure case, then deliver the requested artifact with a test. |
| **Review** | "What do you think of this design?" | Run [checklists/design-review.md](checklists/design-review.md) and the relevant lenses in [references/15-design-lenses.md](references/15-design-lenses.md). Rank issues by impact on fun and retention. |
| **Diagnose** | "Boring", "too hard", "players quit at X" | Use the table below to choose competing causes. For level exits, check [the event trace](templates/level-flow.md) before tuning. Test the explanation and fix the responsible step. |
| **Tune** | "Balance this", "fix the numbers" | Use [references/05-numbers-and-balance.md](references/05-numbers-and-balance.md); produce a revised table (CSV) with the reasoning for each change. |
| **Change a table** | “Make this four hits, keep armor special” | [Combat tuning](scripts/combat_tune.py) and [inputs](templates/balance-sheet.md). Check all linked rows and return a new table or explain the incompatible outcomes. |
| **Check rewards** | “How many visits to earn this?” or a contested shop | [Reward odds](scripts/reward_odds.py) and [worked examples](templates/balance-sheet.md#check-the-time-to-a-reward-and-the-actual-remaining-pool). Check session boundaries, actual inventory and an earned alternative. |
| **Explain** | "Why does X work?", "teach me Y" | Explain the principle, show an example from a known genre, give a small exercise. |

## Symptom → cause map (Diagnose mode)

| Symptom | Likely causes | Modules |
|---|---|---|
| Boring | No meaningful choices; dominant strategy; flat interest curve; weak feedback; mastery reached too early | 01, 02, 04, 07 |
| Too hard / early quitting | Difficulty spike; untaught skill; unclear goal; information overload; unreadable threats | 04, 10, 14 |
| Feels bad to control | Input latency; poor acceleration curves; missing feedback (animation, VFX, audio, camera) | 07 |
| Lost / confused | Weak landmarks and sightlines; no clear goal; poor signposting | 08, 10 |
| No reason to return | Weak long-term goals; progression plateaus; content runs out; no social pull | 11, 06, 12 |
| Economy broken | Capacity, settlement order, missing recovery, compounding income or rising prices | 06, 05 |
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

## Short routes for a gameplay problem

- If a feature sounds fun but the action is unclear, describe one [experience hypothesis](references/01-fun-and-motivation.md) and trace a [choice](references/02-core-loops-and-mechanics.md) with a counterexample where a different answer wins. For a timing issue, mark cue, input acceptance, lock, activation and impact on one clock.
- For a weak weapon check [actual breakpoints and counterplay](references/05-numbers-and-balance.md) before changing a shared stat. For an unreachable upgrade test [cap, billing order and recovery](references/06-economy-design.md) over several periods with [progression.py](scripts/progression.py) and [its input contract](templates/balance-sheet.md).
- If the goal is return visits, separate a [healthy stop and meaningful return](references/11-retention-and-long-term-engagement.md) from menu opens, retries or content already completed. For multi-day event exports use the [cohort reader](../game-business/templates/cohort-return.md) with a predefined qualifying action. Test the smallest weak transition in the available evidence.

## Genre playbooks

[genres/_index.md](genres/_index.md) lists playbooks for common genres. Each covers the
core fun, core loop, key systems, difficulty and number levers, retention hooks,
premium vs F2P fit, and common mistakes.

For connected maps use [Metroidvania gates and recovery](genres/23-metroidvania.md) and the [route checker](scripts/route_audit.py). For an action with a timing question, use the [contact and counter sheet](../game-art/references/details/code-pixel-motion.md) with the actual combat clock.

## Templates and checklists

Templates: [one-page design](templates/one-page-design.md) ·
[GDD](templates/gdd.md) · [core loop](templates/core-loop.md) ·
[balance sheet](templates/balance-sheet.md) · [level beat chart](templates/level-beat-chart.md) ·
[playtest script](templates/playtest-script.md) · [level flow](templates/level-flow.md) · [retention plan](templates/retention-plan.md)

Checklists: [design review](checklists/design-review.md) ·
[balance review](checklists/balance-review.md) · [level review](checklists/level-review.md)

## Evidence and execution

- For a symptom, distinguish what was observed from the likely cause. Check the baseline, identify a rival explanation, make the smallest useful change and define the observation that would disprove it. Without a build or player evidence label the diagnosis provisional.
- For numeric work preserve the input, document units, show a before/after table and check threshold cases. The [optional Python calculator](scripts/balance.py) accepts [combat](examples/combat.csv), [economy](examples/economy.csv) or [independent drop](examples/loot.csv) data. See the [sheet](templates/balance-sheet.md) for assumptions. Use the actual game's model when it differs.
- For retention, protect a satisfying end and a voluntary return. Inspect [ethics](../game-business/checklists/monetization-ethics.md) for incentives and [analytics](../game-business/references/09-analytics-and-ab-testing.md) for cohort claims. Never imply a planned playtest was run.
- For a missed cue, consult [art](../game-art/SKILL.md). For an engine change, check [current official documentation](../game-director/engine/engine-protocol.md). Work in the same conversation. Create original content and respect the user’s supplied material.

Read only the relevant files. Answer in the user’s language. Lead with what the user can inspect, explain technical terms on first use and state any consequential assumption or unverified result. [Sources and coverage](SOURCES.md).

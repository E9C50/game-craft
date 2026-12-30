# Intake: turning a request into a Request Card

Read the boss's message and fill this card before doing anything else. Write the card
into your working notes (not necessarily to the boss) and carry it through the task.

```markdown
## Request Card
- Request (verbatim):
- Request type: new game | feature | fix/tuning | review/critique | plan/pitch | business decision | art direction | other
- Size: small | medium | large
- Goal (what success looks like for the boss):
- Target players (who, what they already play):
- Platform(s):
- Reference games (and what specifically to take from each):
- Business model: premium | F2P | hybrid | undecided
- Art style: pixel 2D | HD-2D | low-poly 3D | AAA 3D | other | undecided
- Engine: Unreal | Unity | Godot | other | undecided
- Scope signals (team size, time, budget):
- Constraints / must-haves / must-not-haves:
- Unknowns -> filled by default (see defaults.md) | must ask (see key-questions.md)
- Deliverables I will produce:
- Skills involved: game-design | game-art | game-business | engine docs
```

## How to read vague requests

Boss language is usually about **feelings and outcomes**. Translate it into craft
problems before choosing a solution.

| The boss says | Usually means | First place to look |
|---|---|---|
| "It's boring" | No meaningful decisions, flat pacing, weak feedback, or mastery is reached too early | game-design: fun, core loop, difficulty/pacing, game feel |
| "It's too hard" / "players quit" | Difficulty spike, poor onboarding, unclear goals, unreadable visuals | game-design: difficulty, onboarding; game-art: readability |
| "It doesn't feel good" | Input latency, weak animation/VFX/audio feedback, camera | game-design: game feel; game-art: animation, VFX, audio |
| "It looks cheap" | Inconsistent style, weak value structure, noisy detail, bad color harmony, poor lighting | game-art: art direction, fundamentals, lighting |
| "Players don't come back" | Weak long-term goals, no progression hooks, content runs out, no social pull | game-design: retention; game-business: live ops, KPIs |
| "It doesn't make money" | Wrong model for genre/audience, weak store presence, poor conversion, value mismatch | game-business |
| "Make it like X" | Wants specific qualities of X (feel, loop, tone, monetization) | Ask or infer *which qualities*; build an original game |

## Identify the real deliverable

Always end intake knowing exactly what you will hand back. Prefer concrete artifacts:

- Design: one-page pitch, GDD section, core-loop diagram, balance spreadsheet (CSV),
  level beat chart, tutorial flow, playtest script.
- Art: style bible, mood/reference brief, asset spec sheet, color script, critique list,
  image-generation prompts.
- Business: model recommendation, price analysis, monetization map, KPI dashboard spec,
  launch plan, store page copy.
- Tech: working code/scenes in the chosen engine, with doc citations.

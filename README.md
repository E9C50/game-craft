# Game Craft

**English** | [简体中文](README.zh-CN.md)

A plugin of four agent skills that work like a small, senior game development team.
You describe what you want in plain language; the team figures out the professional
details, does the work, and reports back simply.

> Status: **v0.1, work in progress.** The skeleton and the director's execution
> protocol are in place; knowledge modules are being distilled.

## The team

| Skill | Role | What it covers |
|---|---|---|
| `game-director` | Producer / creative director | Turns requests into specs, asks only the key questions (with recommendations), plans, delegates, self-reviews, reports in plain language. Resolves engine questions by reading the **latest official docs** of Unreal, Unity or Godot at the time of the task. |
| `game-design` | Senior game designer | Fun and motivation, core loops, player psychology, difficulty and pacing, numbers and balance, economies, game feel, level design, narrative, onboarding, retention, multiplayer, prototyping, playtesting, genre playbooks. |
| `game-art` | Art director | Visual fundamentals, composition, art direction and style bibles, readability, characters, environments, animation, VFX, UI art, lighting, 3D pipeline, PBR and tech art, audio. Four style tracks: **pixel 2D, HD-2D, low-poly 3D, AAA 3D**. |
| `game-business` | Business and launch lead | Premium and F2P models, pricing, monetization design, live ops, KPIs, Steam and mobile launch, marketing, analytics, ethics and compliance. |

## How it works

```
You: "Make a small roguelite for Steam that feels great to play."
        │
        ▼
game-director ── parse → fill defaults → ≤3 key questions → plan → execute → self-review → report
        │
        ├── game-design    (loop, difficulty, numbers, levels)
        ├── game-art       (style bible, asset specs, readability)
        ├── game-business  (model, price, launch plan)
        └── official engine docs (looked up live)
```

Design principles:

- **Executor, not lecturer.** Deliverables are documents, spreadsheets, code and specs, not just advice.
- **Few questions, always with a recommendation.** Everything else is a labeled default you can override.
- **Progressive disclosure.** Each `SKILL.md` is a short router; detailed knowledge loads only when needed.
- **Engine-agnostic knowledge.** No engine API is baked in, because engines change too fast.
- **Ethics floor.** No deceptive monetization, no mechanics targeting minors.

## Install

### Antigravity

Clone into your global plugins folder:

```bash
git clone https://github.com/E9C50/game-craft.git ~/.gemini/config/plugins/game-craft
```

On Windows: `%USERPROFILE%\.gemini\config\plugins\game-craft`. The skills are picked up
automatically on the next agent turn.

### Other agents

Each folder under `skills/` is a standard skill (`SKILL.md` with YAML frontmatter plus
linked reference files), so it can be copied into any agent that supports this format.

## Repository layout

```
game-craft/
├── plugin.json
└── skills/
    ├── game-director/   SKILL.md · protocol/ · production/ · engine/ · architecture/ · templates/
    ├── game-design/     SKILL.md · references/ · genres/ · templates/ · checklists/ · SOURCES.md
    ├── game-art/        SKILL.md · references/ · styles/ · templates/ · checklists/ · SOURCES.md
    └── game-business/   SKILL.md · references/ · templates/ · checklists/ · SOURCES.md
```

## Sources and copyright

The knowledge is distilled from about fifty canonical books and papers on game design,
art, animation, rendering, production and business. Each skill lists them in its
`SOURCES.md`. All content is **written in our own words**, cites the book and chapter
it draws on, and contains no copied passages. No book files or extracted text are
included in this repository. Please buy the books. They are worth it.

## Roadmap

- [x] Plugin skeleton, director execution protocol, engine protocol
- [ ] game-design and game-director knowledge modules
- [ ] game-art modules and the four style tracks
- [ ] game-business modules
- [ ] Genre playbooks
- [ ] End-to-end test project and regression scenarios

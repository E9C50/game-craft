# Key questions: ask little, ask well

## Rules

1. **Ask zero to three high-impact questions for this brief.** Avoid repeated rounds of optional preferences.
2. Only ask about decisions that are **high-impact and expensive to reverse**.
   Everything else gets a labeled default.
3. Every question carries **a recommended answer and a one-line reason**, so the boss
   can just say "go with your recommendation".
4. Offer 2–4 concrete options, not open questions.
5. If a choice is delegated, decide within the authorized scope and record the reason. For unanswered preferences, continue reversible work. Do not infer authority for consequential actions from silence.
6. Never ask something you could find out yourself (from files, the project, or docs).

## Question format

```markdown
**1. Business model?** (affects the entire design)
- A. Premium, one-time purchase ← recommended: fits a small team and a content-complete game
- B. Free-to-play with cosmetics
- C. Premium plus paid expansions later
```

## Question bank (pick only what matters for this request)

| Decision | When to ask | Typical options | Recommendation logic |
|---|---|---|---|
| Core fantasy / genre | New game with no clear genre | 2–3 concrete pitches in one line each | Recommend the one with the clearest core loop and smallest scope |
| Platform | Mobile vs PC changes controls, session length, monetization | PC / mobile / console / multi | Respect audience, available devices, input and distribution constraints |
| Business model | New game, or any monetization request | Premium / F2P / hybrid | Use [model selection](../../game-business/references/01-business-model-selection.md) |
| Art style | New game, or "make it look better" with large scope | Pixel 2D / HD-2D / low-poly / AAA | Lowest sustainable cost that preserves the intended experience |
| Engine | Code or scenes will be produced | Godot / Unity / Unreal | Apply the [engine comparison](../engine/engine-protocol.md) |
| Scope | Large requests | Jam-size (days) / demo (weeks) / small commercial (months) / large | Recommend the smallest scope that proves the idea |
| Reference priority | "Make it like X and Y" with conflicting qualities | Which quality of X/Y matters most | Recommend the quality that defines the core loop |
| Single vs multiplayer | Any hint of co-op/PvP | Single / local co-op / online co-op / PvP | Single-player unless multiplayer is the core fantasy (online multiplayer multiplies cost) |

## Anti-patterns

- A wall of 10 questions before doing anything.
- Asking for preferences the boss cannot judge ("Should we use ECS?"). Decide and explain.
- Questions without a recommendation.
- Re-asking things already answered earlier in the conversation.

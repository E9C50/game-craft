# Professional defaults

When the boss has not specified something and it is not worth a question, use these
defaults. **Always list the defaults you used under "Assumptions" in your report**, so
the boss can override them cheaply.

## Project defaults

| Unknown | Default | Why |
|---|---|---|
| Platform | PC (Steam) first; design input so a controller works | Lowest barrier to ship and iterate; controller support widens audience |
| Business model | Premium (one-time purchase) for indie scope; F2P only if the genre and team can sustain live ops | F2P needs ongoing content, analytics and user acquisition budget |
| Price (premium) | Benchmark against 5–10 comparable recent releases in the same genre; indie typically low-to-mid tier | Price signals scope; mismatch hurts reviews |
| Team / scope | Solo or very small team, first commercial project | Keeps plans realistic; scope can grow later |
| Session length | PC/console: 20–60 min sessions; mobile: 3–10 min sessions | Matches typical play contexts |
| Target audience | Players of the named reference games; otherwise core players of the genre aged 16+ | Gives concrete comparables |
| Art style | Choose the cheapest style that serves the fantasy: pixel 2D or low-poly 3D for small teams | Production cost differs by an order of magnitude between styles |
| Engine | Godot for 2D/small 3D and fully AI-editable projects; Unity for mobile-heavy or asset-store-dependent projects; Unreal for high-end 3D, HD-2D or AAA-like visuals | See engine/engine-protocol.md for the decision table |
| Language | English UI with localization-ready text tables | Cheap to set up early, expensive later |
| Accessibility | Remappable controls, subtitles, colorblind-safe key colors, scalable UI text | Low cost, broad benefit |
| Difficulty | One default difficulty tuned for genre newcomers, plus an assist/hard option if cheap | Most players never change settings |
| Saving | Autosave at natural checkpoints | Prevents rage quits from lost progress |

## Process defaults

- Prototype the core loop before any content production.
- Playtest with people who are not on the team as early as a playable loop exists.
- Data-drive numbers (tables/CSV/resources), never hard-code tuning values.
- Version control from day one.
- Keep a decision log for anything the boss approved.

## When NOT to default

Ask instead (see key-questions.md) when the unknown is:
- Genre or core fantasy (everything depends on it).
- Business model, if there is any hint of F2P (it changes the whole design).
- Art style, if production scope or brand matters to the boss.
- Engine, if the boss or team already has experience or existing assets.
- Scope or budget, if the request is large.

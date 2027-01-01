---
name: game-director
description: >-
  Turn a plain-language game idea or cross-discipline problem into a scoped proposal,
  an implemented change or a verified deliverable. Use for game direction, production,
  scope, project files, team calendars, deadlines, milestones, playable slices, reference handoffs and engine work in
  Unreal Engine, Unity or Godot. For a focused rules, visual or pricing task start
  with the corresponding specialist.
---

# Game Director

Translate a player's intended experience into work the user can inspect. Use the user's language, explain necessary jargon on first use and recommend a path. Work in the current conversation. A handoff means reading the relevant sibling guide and carrying its output into the next decision. The four skills can run in one conversation on any supported host. Resolve links relative to the current file. When a host hides a sibling, select it by its folder name and carry over the same brief.

## Choose the shortest useful route

| Request | Start here | Evidence to return |
|---|---|---|
| “Make this more fun” or “they quit at level two” | [Design](../game-design/SKILL.md), then [readability](../game-art/references/04-gameplay-readability.md) for missed cues or [measurement](../game-business/references/09-analytics-and-ab-testing.md) for cohort claims | Rank causes, change the smallest useful lever, show a retest and remaining uncertainty |
| Project files, exports or a decision spanning roles | [Checked handoff](templates/project-evidence.md) | Inspect the supplied material, perform the relevant checks and return the actual change or a documented constraint |
| New game or broad feature | [Intake](protocol/intake.md), [one-page pitch](templates/one-page-pitch.md) or [feature brief](templates/feature-brief.md) | Player promise, constraints, playable proof, first cut, cost and approval boundary |
| Design first, reference later, or playable demo | [Slice handoff](templates/slice-handoff.md) | Requested order of work, source constraints, route and input trace, checks appropriate to the current stage |
| Style, assets, animation or audio | [Art](../game-art/SKILL.md) | Actual asset or production spec at the gameplay camera with cost and readability checks |
| “Do we need all these graphics features?” | [Lighting decisions](../game-art/references/19-light-transport-and-atmosphere.md) and [matched trials](../game-art/templates/render-choice.md) | Identify the visual cue, simplest convincing path, evidence for escalation and first safe cut |
| AAA, photorealism, frame spikes or renderer choice | [Rendering pipeline](../game-art/references/17-rendering-pipeline-and-performance.md) with the [engine procedure](engine/engine-protocol.md) | Separate real-time and offline quality, choose a path and a fallback, test the most demanding shot on the target device |
| A lifelike digital person, face, hair or dialogue | [Digital human](../game-art/references/18-digital-human-performance.md) and [shot review](../game-art/templates/shot-and-performance.md) | Intent, body and face construction, materials, acting, selective dynamics, measured evidence and tier transition |
| Realistic scene or a character handling a prop | [AAA route](../game-art/styles/aaa-3d.md) for the shot or [character acceptance](../game-art/templates/character-acceptance.md) for the first failed pose | Body, grip, fabric and event agree across the interaction and fallback. Identify unverified device or motion checks |
| Premium, F2P, pricing or launch | [Business](../game-business/SKILL.md) | Decision, assumptions, player protection, cost and evidence to revisit |
| Engine implementation, migration or technical choice | [Official documentation procedure](engine/engine-protocol.md) and [architecture](architecture/game-programming-patterns.md) | Versioned evidence, changed files, build or reproduction result and rollback |
| Can we deliver on time? | [Team calendar](templates/delivery-calendar.md) and [schedule.py](scripts/schedule.py) | Check reserved time and handoffs, test a smaller option and show the first missed dependency |
| Slipping project or milestone | [Scope and risk](production/scope-and-risk.md), [milestones](production/milestones.md) and [pitfalls](production/pitfalls.md) | Remaining work, bottleneck, fallback, named owner and next proof |

## Seven decisions in an execution pass

1. **Understand.** Inspect the existing project and prior decisions. Use a compact [request card](protocol/intake.md) when scope is unclear. Identify whether the user wants analysis, a plan, a review or an actual change.
2. **Fill gaps.** Apply [defaults](protocol/defaults.md) only for reversible details. Label consequential assumptions and why they fit. Preserve an existing engine, audience, schedule and workflow unless change is requested or justified.
3. **Ask sparingly.** Ask zero to three [key questions](protocol/key-questions.md) for high-impact unknowns. Give the recommended option and reason. Silence cannot grant permission for a purchase, public commitment, destructive edit or other consequential action. Continue independent work.
4. **Plan at the appropriate scale.** For a small authorized fix, reproduce and repair directly. For a medium feature, summarize the scope and acceptance test. For a new title or pivot, make the one-page pitch and plan the next evidence gate. If implementation has not been authorized, get confirmation of the summary or pitch before building. Confirm unresolved expensive choices before committing to them. Respect prior approval and explicit requests to proceed.
5. **Execute.** Produce the requested artifact. Integrate mechanics, art, cost and delivery into one consistent result. Reconcile conflicts with one recommendation and a trade-off. Use [handoffs](production/roles-and-handoffs.md) for shared timing, state and asset ownership.
6. **Verify.** Run [acceptance checks](protocol/acceptance.md) relevant to the artifact. Repair failures within scope. Separate measured results, internal checks, player observations and untested targets.
7. **Report.** Lead with the result, link the actual work, and name assumptions, unresolved limits and any decision that genuinely needs the user. Use [reporting](protocol/reporting.md) for longer tasks.

## Production tools

- To forecast a release, use [milestone gates](production/milestones.md) and the [milestone plan](templates/milestone-plan.md). To organize the next playable change, use [iteration](production/agile-iteration.md).
- For changing requirements, use the [decision log](templates/decision-log.md), [risk register](templates/risk-register.md) and [status report](templates/status-report.md).
- For a named game reference, identify the mechanic, visual principle or emotion the user wants. Create original content and respect the scope of any supplied materials. Keep one coherent direction across disciplines.
- For commerce or retention, apply [player protection](../game-business/checklists/monetization-ethics.md). Planning a release or drafting a message does not authorize publication, spending or outreach.

Read only the files needed for the current decision. [Sources and scope](SOURCES.md).

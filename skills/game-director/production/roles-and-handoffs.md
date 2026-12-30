# Roles, decisions and handoffs

Use this when an asset looks correct in isolation but fails in play, a feature crosses disciplines, or a team is waiting on an unclear decision. A solo developer can wear every hat in order. In a single conversation, read the sibling skill that owns the next question, keep one decision record and return one integrated result. Do not assume extra agents, tools, or people are available.

## Give each decision a home

| Question | Accountable role | Consult before locking | What the next person needs |
|---|---|---|---|
| Who is this for, what is funded, what can change? | Product owner or user | Director, commercial owner | Approved promise, constraints, deal breakers and date of next review |
| What is playable at the milestone? | Director or producer | All affected disciplines | Scope floor, allowed shortcuts, acceptance evidence, named cuts |
| Which action is fair and what resolves it? | Designer | Engineering, animation, user research | Rules, state transition table, units, edge cases, tuning data |
| Can players read and hear it? | Art or audio lead | Design, accessibility, engineering | Key poses, camera framing, cue timing, budget and low-cost variant |
| Can the build reproduce it on target devices? | Engineering lead | Design, technical art, QA | Implementation contract, profiler capture, migration and test path |
| Is the offer honest and supportable? | Commercial owner | Design, legal or policy specialists where needed, support | Player entitlement, real price, restrictions, verification and remedy |
| Does it work outside the team? | QA or research lead | Target players, producer | Build ID, reproduction or observation, severity, retest result |

The accountable role chooses within the agreed scope. Testers report what happened. The person making a creative decision must resolve the trade, without overruling safety, access or purchase protections. A solo maker should separate the pass that proposes a rule from the pass that tries to break it.

## Define a contract at the point of friction

Use a [feature brief](../templates/feature-brief.md) for the shared source of truth. Small changes can use one row of the [decision log](../templates/decision-log.md). Capture these details where two disciplines could interpret the rule differently.

1. **State and unit.** Give each state an owner. Specify the coordinate basis, timebase, event ID, transition priority, cancellation rule and who reads the result. “At frame 8” is ambiguous across animation, simulation and rendered frames.
2. **Inputs and outputs.** Name the source asset and the generated runtime asset, export settings or data schema, allowed ranges, scale, pivot, color space, collision and fallback. Always identify which file is edited next time.
3. **Proof at point of use.** Include the camera, input device, smallest screen, worst-case load and a repeatable capture path. For a localized UI include a long string, a supported right-to-left layout when relevant, text scaling and a missing glyph test.
4. **Change boundary.** Mark values still safe to tune. Define what invalidates the contract, who must be consulted and which tests to repeat. Version data that persists across builds, including saves, purchases, identifiers and remote configuration.
5. **Acceptance and rework.** Agree on a visible pass condition. A rejected submission returns a reproduction, severity and requested change. Accepted work has an integrated build or an explicitly limited proof.

### Example across design, animation, audio and engineering

An enemy rings a bell before a wave. The intention is to let players dodge on sight, sound or both. Example values are provisional. The simulation runs at 60 ticks/s. The input and renderer may run at different rates.

| Simulation tick relative to attack start | Rule | Presentation | Test |
|---|---|---|---|
| 0 | Begin wind-up, tracking allowed | Lift bell, show outer ring, start rising rattle | Identify danger on muted playback |
| 18 | Commit direction | Lock ring position and change outline shape | Step sideways and confirm it stays fixed |
| 30 | First damaging tick, resolve once per target for this wave | Clapper contact, sharp transient, wave reaches ring | Compare event log to recorded pose and actual hit |
| 33 | End damage, enter recovery | Ring breaks and tail decays | Enter late with no hit. No duplicate sound on replay |
| 54 | Return to idle | Lower bell | Repeat and test an interruption before commitment |

Authoritative damage is active on the half-open interval [30,33). That is 50 ms at this simulation rate. Art may change the follow-through within recovery. Changing contact time reopens combat timing, cue audibility, input and hit tests. If the enemy is stunned before tick 18, the agreed example cancels the attack and clears all cues. From tick 18 onward the wave completes unless the encounter itself ends. Pause, restart and save restoration must preserve or explicitly clear pending events according to the agreed rule.

**A review failure.** A slow device shows contact late even though the simulation log is correct. First capture simulation, render and audio timestamps against the same clock. If event dispatch is late, fix the presentation path. If contrast hides the pose, change the silhouette. Making every attack slower would change a rule before identifying the failure. See [animation](../../game-art/references/07-animation.md), [game feel](../../game-design/references/07-game-feel.md) and [audio](../../game-art/references/13-audio.md).

## Outside contributors and release work

- For commissioned work, start with a representative paid sample where appropriate. Define source file delivery, tool compatibility, revision rounds, rights, credit, acceptance and payment terms before scaling. No outreach, assignment, purchase or external upload follows from writing a brief.
- For dialogue, lock line IDs, context, timing and pronunciation before recording. Keep strings separate from IDs. Reserve time for pickups and in-context checks. A changed quest state can affect translated text, subtitles, recordings and tests together.
- For live changes, give release and rollback authority to named people. Specify what can be reversed without losing progress or entitlements. Prepare the plain-language player explanation and support remedy before approval.
- For overlapping ownership, make the disagreement observable. For example, capture a single muted crowded encounter at target size to decide between atmosphere and hazard clarity. Record what would reverse the decision.

## Handoff acceptance

- [ ] A recipient can reproduce the intended outcome from the named source and build.
- [ ] State ownership, units, failure behavior and data compatibility are explicit where they matter.
- [ ] Every temporary shortcut has a replacement decision or an end date.
- [ ] Review covers the integrated player path, a failure path and a constrained device or access mode.
- [ ] The final [status report](../templates/status-report.md) distinguishes completed work, assumptions and decisions reserved for the user.

## Sources

Chandler, *The Game Production Toolbox*, chs. 10–11 (roles), 13–14 (external work and pipelines), 15–18 (UX, audio, localization and QA). Keith, *Agile Game Development*, chs. 3, 7, 15–17 and 23 on ownership, maturity, collaboration and small teams. Fullerton, *Game Design Workshop*, chs. 13–14 on teams and working documentation. The bell timeline is an original integration example.

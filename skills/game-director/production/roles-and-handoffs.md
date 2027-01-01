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

## Issue a brief that a recipient can act on

Choose the smallest durable record that prevents a costly misunderstanding. For a minor number change, a rule, data row and regression check may suffice. For an actor crossing a wet floor and operating a lever, geometry, movement, cloth, surface, light and the gameplay result have independent owners. A beautiful render does not resolve disagreement about the location of the handle, the moment of grip or the lowest supported version.

Give each handoff a sender, recipient, decision owner, editable source, integration location, naming and units, state dependencies, required evidence, failure path and fallback. Include who can change the contract and what that change reopens. Exact names of people are only required when real responsibilities have been assigned. On an early proposal, roles are enough. Avoid inventing a team or implying contributors have agreed to work.

### A combined character and environment handoff

| Owner of the decision | Delivers | Recipient tests | Change that reopens review |
|---|---|---|---|
| Encounter designer | Trigger, permitted approaches, reach rule, commitment and interruption | Gameplay engineer checks first and last legal contact | Handle position or interaction duration changes |
| Environment artist | Floor height, lever axis, travel arc, clear space and lighting variants | Animator reaches the handle with a full outfit from both approaches | Revised collision, stairs or camera obstruction |
| Character artist | Proportions, body and garment volumes, attachment points, expression range and material inputs | Technical artist checks bind, topology, maps and a low-detail version | New glove thickness, shoulder silhouette or hairline |
| Technical animator | Joint and control mapping, motion transfer, interaction anchors, cloth relationship, fallback and reset | Animator and engineer compare source, import and final evaluated contact | Rig hierarchy, solver update or detail switch |
| Performance lead | Gaze, phrase, timing, weight transfer and grip on one clock | Audio, face and gameplay owners compare the same moment | Changed line reading or capture take |
| Rendering lead | Lighting assumptions, camera, reflection path, visibility, cost and fallback | QA repeats the pan and checks off-screen reflection, eyes and near contact | Changed pipeline, scaling, light state or hardware |
| Production and QA | Candidate identifier, known exceptions, supported targets and review sequence | Another person reproduces a fresh start, completion and interruption | A replacement asset or configuration changes the evidence |

The first useful delivery can be a capsule, proxy coat and marked lever with a single timed operation. If the shoulder cannot reach the handle, change stance, prop or interaction rule before approving expensive hair or detailed cloth. For an actual build use the [character sheet](../../game-art/templates/character-acceptance.md) and [shot worksheet](../../game-art/templates/shot-and-performance.md) on the same export. A visual reviewer can reject a pose with correct coordinates if the intention fails. A technical reviewer can reject a convincing animation that grants the result twice.

## Run outside work as a reproducible production step

Start with a **calibration assignment** representative of the difficult work. A simple crate may demonstrate delivery discipline while saying little about a deforming coat. A short, paid sample can include the key risk, such as a bend, an imported cloth proxy and a strict material limit. Prepare the brief and cost comparison before making any commitment. A proposed vendor list is independent of authorization to contact a vendor or provide access.

1. **Package the minimum input.** Provide the intended audience, function, scale, active camera, neutral and difficult states, target tool and version, allowed formats, export and color conventions, protected details and failure examples. Strip unrelated project data and use purpose-made reference scenes where possible. Identify approved sources and restrictions on transfer, retention and reuse.
2. **Define what returns.** List editable source, runtime export, dependency list, original textures, variants, rig version, fonts, usage permissions, attribution details, import instructions, small review renders and change history. Verify that a clean internal workspace can open the files. A render with unavailable linked libraries is an incomplete asset delivery.
3. **Stage reviews by cost of reversal.** Approve silhouette, layout and interaction boundaries first. Then approve topology or construction, motion and materials. Finish with import, target budgets and a regression. Assign one consolidator for notes so contradictory opinions are resolved before they become paid revisions.
4. **Separate defect from changed request.** A missing agreed socket, broken export or lost silhouette at the specified size is a failure against the stated acceptance test. A new alternate costume requested after approval expands scope. Record the change, review cost, deadline and who can authorize it. Verify actual agreements with the responsible specialists.
5. **Budget both sides.** Include internal briefing, translation, review, integration, support and pickup work. A lower price per model can hide a larger internal bottleneck. Record waiting time across time zones and holidays separately from active hours. Keep a fallback such as a reduced set of variations or a compatible internal proxy.

### Example batch decision

A fictional studio receives a sample that takes two internal hours for style review, one for import and one for retest. At four internal hours per unit, eight further assets demand 32 internal hours even if all external modeling is prepaid. If the receiving artist has six hours per week available for this work, five weeks cover only 30 hours. Six weekly allocations are needed without further improvements or extra revisions. A template and shared preview scene that genuinely reduce review to three hours per unit would bring the same batch to 24 hours, four weekly allocations. Confirm the saving on another difficult sample before changing a delivery date.

Use a decision record with **accepted**, **accepted with a named exception**, **rework against the agreement**, or **new request awaiting a decision**. For each issue give the relevant source revision, actual result, expected result, evidence and severity. A note saying “make this more AAA” is too broad. A note showing the lamp reflection disappears during a specific turn, matched across two captures, tells the recipient where to investigate.

## Carry meaning through localization, recording and integration

Assign a stable identifier to each line or reusable concept. Keep translatable content independent of the identifier. Mark speaker, addressee, situation, tone, intended action, allowable timing, variables with examples, plural or agreement needs, pronunciation, platform terms, screenshot and access to the latest approved context. A short word such as “charge” may be an attack, a battery state or a financial action. Split identifiers when meanings differ.

| Field | Example for the station | What it prevents |
|---|---|---|
| Line ID | `station.brake.confirmed` | String changes breaking lookups |
| Trigger | After the confirmed stop, never on a canceled pull | Dialogue falsely reporting success |
| Speaker and audience | Ruo speaking to the supervisor over a noisy platform | Wrong register, loudness and implied listener |
| Meaning | The brake is engaged and the crew can proceed | Ambiguity between a command and a status |
| Camera and constraints | Mouth visible for part of the line, overlay shares space with the hazard | Mismatched speech, captions or covered controls |
| Branches | Normal, interrupted and already completed after reload | Duplicate or inappropriate voice playback |
| Revision links | Text version, translation version, recorded take, facial timing and build | Old audio surviving a script update |

Plan one in-context localization pass before the full word count is committed. Include a long translated command, a short status, an amount with grouping and decimal rules, a player-defined name, a plural, a spoken interruption and a right-to-left layout if supported. Test the actual shaping system, font fallback, input prompts and safe region. An expanded pseudo-language is useful for early overflow. It cannot judge politeness, grammar or meaning. Ask a fluent reviewer for context-dependent decisions when available and identify any missing review.

For voice work distinguish scratch, approved script, recorded take, edited line, imported cue, subtitle, facial performance and in-context playback. Give a pickup a reason code such as a changed meaning, technical defect, pronunciation or timing conflict. If a different language needs more time, adjust the noncritical animation hold, edit the line with a reviewer or separate speech from the gameplay event. Do not let a longer utterance accidentally delay an input window. Check mute, interruption, skipped dialogue and a rapid repeat. Use only authorized voice and performance material.

## Give QA the state that produced the defect

A complete handoff includes artifact identifier, environment, configuration, starting save or minimal setup, steps, expected result, actual result, reproduction frequency, consequence, evidence and owner. Indicate which evidence is synthetic or measured. A support report can provide a lead even without a recording. Preserve the player's description while keeping personal data out of shared work.

For the bell example, test the final pre-commit tick 17, commitment at 18, one tick before damage at 29, all three active ticks 30–32, the first safe tick 33 and the transition to idle at 54. Include a target already hit, a target entering late, a pause, an interruption, a low frame-rate presentation and muted playback. Compare the same state in the editor and in the actual candidate. Confirm visual contact and the single authoritative result independently.

**Triage example.** One report says a late entrant took damage after the ring broke. Engineering sees a hit at tick 32, which is legal. Art sees the ring vanish at displayed tick 31. QA reproduces the mismatch on the reduced effect tier. The first repair belongs to visual timing. Re-evaluate reduced effects, ordinary effects and the first safe entry at 33. A blanket reduction in damage would leave the misleading warning intact. If a later trace instead shows an additional damage event at 33, open a rule defect with its own owner.

Separate severity from scheduling priority. A reproducible lost entitlement needs immediate containment. A harmless typo can still be urgent before an expensive recording session. Assign a regression test to any repair that changes a shared rule. Give the recipient the specific branch or artifact that contains the change. Close only against the build actually retested, preserving known exceptions and their consequences.

### Work as a single contributor

A solo operator can perform these passes sequentially. Write the rule from the player's perspective, build the shortest representative action, inspect it through the camera and audio path, then attempt to break the result from an unfamiliar starting state. Record the binding decision and the remaining evidence. A user who asks for a broad result should receive one coherent deliverable. Avoid forwarding four conflicting specialist memos or asking the user to reconcile technical trade-offs someone on the team can resolve.

When a handoff fails twice, inspect the interface itself. Ask the recipient to reproduce the expected result from the supplied packet while the sender observes silently. Record the first missing assumption, update the shared example and repeat with a different unit. A working example attached to a stable rule can prevent the same defect from returning across an entire outsourced batch.

## Sources

Chandler, *The Game Production Toolbox*, chs. 10–11 (roles), 13–14 (external work and pipelines), 15–18 (UX, audio, localization and QA). Keith, *Agile Game Development*, chs. 3, 7, 15–17 and 23 on ownership, maturity, collaboration and small teams. Fullerton, *Game Design Workshop*, chs. 13–14 on teams and working documentation. The bell timeline is an original integration example.

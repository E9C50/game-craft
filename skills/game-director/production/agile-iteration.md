# Ship a playable change in one iteration

Use this when a backlog grows while the build stays the same, when feedback takes too long, or when deciding what a solo developer should do this week. Return a short ordered board, the playable test, and a decision date. Use [milestones](milestones.md) for funding decisions and [scope and risk](scope-and-risk.md) for cuts.

## Decide what kind of work this is

| Uncertainty | Work unit | Finish condition | How to schedule it |
|---|---|---|---|
| Is this fun? | An experiment with a rival explanation | A player action separates the explanations | Timebox the cheapest discriminating test |
| Can the machine or pipeline do it? | A technical spike, a small feasibility test | A measurement on representative hardware or a documented blocker | Cap the investment, keep a fallback |
| Can one unit reach the intended quality? | A thin slice across disciplines | A repeatable path from source through build to review | Reserve integration and one revision |
| How many more can we make? | A repeatable asset, encounter or translation | It passes the same acceptance check as the first | Pull work as the slowest review step frees up |
| Is the release safe? | A reproduced defect and regression check | The exact candidate passes the failure case and its neighbors | Triage by damage, isolate risky changes |

These can coexist. A locked prop pipeline can run while combat is experimental. Freeze only the interface between the two, such as the clearance needed for a dodge. A calendar milestone alone cannot make a design repeatable.

## Build the board from the player backwards

1. **Write a claim.** “After missing the parry, a first-time player identifies the late cue and chooses a different action on the next attack.” Capture build, encounter seed, device, player experience, and competing cause, such as an unreadable range indicator.
2. **Split vertically.** Put a single attack, two player responses, a visible cue, damage resolution, reset, and observation into one card. A reusable combat framework and six drawings in a folder do not answer the claim. Use throwaway shortcuts where they leave the test valid. A fixed enemy is fine for a timing test. A fixed input playback cannot stand in for human comprehension.
3. **Stop starting.** For a solo maker start with one playable card in progress. Give a blocked card an unblock action, an owner and a revisit time. Only pull parallel work if it can finish independently and still fits testing capacity. A pile of work in review is an incentive to help review.
4. **Choose evidence up front.** Name one positive signal, a failure signal and a side effect to guard. For the parry record cue recognition, attempt timing relative to contact, and whether dodge remains useful. Decide what to do if players notice the cue but cannot execute.
5. **Budget real capacity.** Subtract support, integration, testing and interruptions from available time before selecting cards. Count a card once, when accepted. Account for waiting on external approvals in wall time. If the work will not fit, remove a variant or a dependency before cutting evidence.
6. **End with the same test.** Rebuild from saved sources, play the representative path and one failure path, attach evidence, update the decision. Mark hold if inconclusive. Return unproven work to the queue with its new estimate. Keep the last playable baseline available.

### Minimal card

| Field | Example |
|---|---|
| Player outcome | Can distinguish early dodge from last-beat parry |
| Change and exclusions | Add a shoulder hold to one enemy. Keep damage and input window fixed |
| Inputs | Stable duel build, camera distance, hit event, restart shortcut |
| Owner and dependency | Combat designer owns timing. Animation needs a reference pose before cleanup |
| Evidence | At contact, log attempt offset and response type. Ask what warned the player after the encounter |
| Decision | Cue missed → change silhouette. Recognized but late → inspect timing and input. Both responses work → validate on a second enemy |
| Regression | Existing buffered attack still works. Reduced motion and muted modes retain a cue |

## A one-person week, worked example

Assume 20 available hours, a working duel, 3 h of support, 4 h of build and test, and 2 h of slack. That leaves 11 h of feature work. The numbers illustrate planning, not a delivery guarantee.

| Order | Time | Playable output | Decision |
|---|---:|---|---|
| Capture baseline | 1 h | Reproducible duel with event timestamps | If inputs are lost, isolate that bug first |
| Prototype pose | 3 h | One readable wind-up and the same contact frame | If the extra pose moves contact, correct the timeline |
| Instrument and reset | 2 h | Replayable attempts with a clean trial state | If the first attempt cannot be separated from retries, fix the log |
| Revise once | 3 h | The smallest correction supported by observations | Hold alternate variants for later |
| Package and document | 2 h | Known-good build and timing contract | Record what still needs player evidence |

Use the reserved 4 h for device checks and observation between these cards. Invited players or reviewers require an actual arrangement. If nobody is available, label the result an internal check, retain the test script, and hold claims about player perception. For human testing see [playtesting](../../game-design/references/14-playtesting.md).

## When the plan slips

- **Change request mid-iteration.** Identify the affected claim. If it invalidates the test, stop and re-plan. For a compatible urgent item, trade out work of comparable remaining cost and record the new risk. A request is a reason to revisit the plan, never permission to break a release.
- **Long edit-to-play loop.** Time opening the project, applying the change, building, loading the scene and reaching the test. Improve the largest repeat cost first. Saving 45 seconds on 40 iterations returns 30 minutes per day. A debugging shortcut must exercise the same game rules as normal entry.
- **Slow asset pipeline.** Sample accepted assets by class. Record start, blocked time, review, returns and acceptance. If art finishes eight props a week and integration accepts five, three accumulate each week. Limit intake and fix the importer before buying more art. Estimate dates from comparable accepted units, with a range.
- **Emergency.** Stabilize player impact first, preserve the failing case, choose the smallest reversible change and rerun adjacent checks. Pause ordinary rollout. Explicitly name who may authorize a live change. A retrospective should assign one prevention action with a due checkpoint.

## Close the loop

- [ ] A player can exercise the change in a build or this was explicitly a feasibility test.
- [ ] A second run from clean state works and the preceding behavior still holds.
- [ ] Every finding has an observation, interpretation and next decision. Counts of completed tasks cannot prove fun.
- [ ] The backlog reflects the result. If a claim failed, dependent content has stopped.
- [ ] The [status report](../templates/status-report.md) shows what changed, what is unverified and one action to shorten the next test.

## Match the operating method to the uncertainty

A small team can use a short fixed review cadence for player-facing experiments, pull repeatable assets through a capacity-limited queue and keep a dated release checklist for external commitments. The method follows the work. Preserve one shared view of the playable build, the next decision and the person who can make it. A solo maker may only need a short list and a replayable checkpoint.

| Stage or stream | Operating choice | Unit to accept | Control against false progress |
|---|---|---|---|
| Concept | Short divergent exploration followed by a selection | An observable player decision and a credible rival | Require two genuinely different rules, then select one to test |
| Preproduction | Timeboxed prototypes with a fixed review | A hypothesis answered under stated conditions | Archive what failed and mark disposable implementation |
| Vertical slice | Cross-discipline build-and-review cycles | One complete path through actual tools, input and target | Run a second variation and a failure path before expanding |
| Known content pipeline | Pull work as downstream capacity frees, cap simultaneous items | A fully integrated and accepted playable unit | Count reviewed work and queue age, not source-file output |
| Integration and stabilization | Defect triage, protected candidate and narrow change approval | A verified repair against the exact failure and its neighbors | A new build invalidates affected evidence and reopens checks |
| Live operation | Separate response capacity and planned changes | Restored player outcome or a bounded update with rollback | Define stop conditions, recovery ownership and monitoring before exposure |

A Scrum-style cadence can help a team protect a short goal, inspect the build and adapt priorities. A Kanban-style queue can expose waiting work and constrain how many items reach the same bottleneck. A milestone gives stakeholders a dated decision. The three can coexist. A production order for a voice session may need a deadline weeks ahead of an experiment. Keep the lines at risk out of the final booking until their dependency is settled, or prepare modular alternate wording and a pickup allowance.

### Split a large request across confidence levels

Suppose someone asks for “three enemies with perfect parries, cinematic reactions and controller support this month.” The most expensive uncertainty is whether a defender can recognize and commit to a satisfying response. A first board could be:

1. Reproduce one attack with visible commitment, two legal responses and reliable reset. Capture the accepted action and impact. Avoid polishing three separate effects before proving the timing.
2. Compare a clearer preparation against unchanged contact time. If the player sees the cue but still initiates too late, preserve the visual improvement and inspect actual input timing. If they evade perfectly but have no reason to parry, examine reward and risk.
3. Transfer the rule to a second enemy with a different silhouette. Verify a missed response, interrupted attack and recovery on the intended controller. If the second enemy needs a new implementation, revise the shared contract before ordering more content.
4. Build one finished reaction through the actual animation, effects, sound and performance pipeline. Check its reduced-motion and muted versions. Measure cost from source change to a tested build. Keep the third enemy optional until the measured range supports it.

The earlier 11-hour example funds a specific learning pass. It cannot prove a three-enemy schedule. Report what is now less uncertain and the next commitment supported by that evidence.

## Define done at more than one level

Avoid a generic “done” column when different people are making different claims. Agree on the artifact's purpose before production begins. A rough experiment can be complete even when none of its code should ship. A polished asset can still be waiting for its first integration.

| Level | Evidence needed for the claim | Still open |
|---|---|---|
| Question answered | Baseline, changed condition, observed result or documented inability to observe, and decision | Generalization, production quality and cost |
| Locally working | Reproducible input, expected result, meaningful failure and local verification | Other features, packages, supported hardware |
| Integrated | A named shared build loads the change, preserves neighboring states, and has a clear owner | Target performance, localization breadth and release approval |
| Ready for production repetition | Second independent unit completes with documented tools, data, tests and observed cost | Scale under a full content mix |
| Candidate accepted | Exact artifact passes required paths on supported targets, known exceptions are recorded and rollback works | External release decision and service conditions |
| Live outcome checked | Authorized rollout, observation window, service health, player protections and corrective action where needed | Longer effects such as novelty loss or a later content bottleneck |

Include negative evidence in the definition. A locally working parry that fires twice after a pause fails the ownership contract. A test where no participant reached the attack leaves cue recognition open. A production asset missing the agreed editable files cannot yet be repeated by the receiving team. Give each unresolved claim its own route and remove duplicate sign-offs that do not change a decision.

### Minimize work stranded between roles

Use four or five visible states such as ready, active, integrated review, accepted and blocked. Record age, owner and the next unblock action. If a board column contains both a queued review and an active repair, separate them or record the wait explicitly. Count only finished units in throughput. Track the total elapsed time from starting a unit to its acceptance, including review delays.

Consider an illustrator who can draft four icons a day, a technical artist who can import three and an interface reviewer who can accept two. With all stages active and sufficient supply, sustained throughput cannot exceed two accepted icons a day until the constraint changes. Starting four every day can add roughly two unfinished icons a day across queues. Over five steady working days this is ten extra unaccepted icons. Changing an icon rule late can force all ten through another pass. Limit starts, prepare repeatable previews and use spare time to resolve review issues or reduce the cost of the next test.

For a stable flow averaging six started but unaccepted items and two accepted items per working day, Little's law suggests roughly three working days of average flow time when the boundary and population are consistent. It is an aggregate relationship. It cannot promise the next complex boss will finish in three days. Separate families with very different workloads, include rework consistently and inspect individual old items. During a release spike or a rapidly growing backlog the simple steady-state interpretation is weak.

## Make feedback change the build

Create a small review packet. Include a way to run the last accepted build, the candidate, a fixed input path, a fresh alternative, the decision, one known trade and any missing evidence. Demonstrate failure as deliberately as success. Ask reviewers to describe the visible change and its consequence before proposing new features. A request for more impact could mean an unreadable hit, weak sound, low risk, missing consequence or simple preference.

| Observation in review | Next discriminating action | What to protect |
|---|---|---|
| First attack is missed, later attacks are consistent | Test a fresh first encounter with clearer preparation | The later mastery curve |
| Successful parry is obvious only on headphones | Replay muted with the normal camera and crowded effects | Correct timing and useful audio for those who use it |
| Timing works in the editor but fails on device | Measure input, simulation and display in the candidate | The rule until a different rule is justified |
| More dramatic reaction interrupts a follow-up | Compare gameplay state to the visual recovery and input buffer | Existing ability to act when the rule allows |
| Everyone asks for a new enemy instead of another trial | Observe if the current decision still varies | Separate content appetite from a solved mechanic |

After review, put each outcome into a decision, a task with an owner, an experiment or a deferred suggestion. A suggestion carries no delivery commitment. Give an experiment an end condition. Give a rejected idea a reconsideration trigger if it might return. Keep the [decision log](../templates/decision-log.md) compact and tied to the build.

### Recover from a failed iteration

A useful failure tells the team what to stop doing. If no controllable trial ran, distinguish a production failure from a rejected game idea. A missing controller build leaves the control hypothesis open. A stable build that consistently offers no meaningful choice challenges the rule. A positive studio playthrough with the original designer coaching every participant challenges the test itself.

1. Restore a playable baseline or isolate the broken work without losing user changes. Identify the last valid result and what changed after it. Keep a small reproduction path.
2. Compare planned time with actual focused work, waiting, rework and unexpected support. Separate an underestimated task from a blocked dependency. If a review took half a day of effort but waited three calendar days, the next plan needs an earlier handoff.
3. Choose one change to the working process. Examples include integrating a placeholder on day one, agreeing on the contact event before animation cleanup or making restart a single action. Measure the next iteration against that change.
4. Reforecast capacity with accepted units. If a second week depends on unpaid overtime or postponing every check, reduce scope now. Protect the experiment that would change the largest remaining commitment.
5. Close the loop with a concise report. State the playable result, evidence, missing verification, changed priority and next decision. A user who asked for implementation should receive the actual scoped change wherever feasible, together with its verification and limitations.

### Adapt this to one conversation

For a short request, inspect the project, choose a baseline, make one reversible change and run its checks. A formal board is unnecessary. For a broader feature, maintain a compact sequence of player actions and acceptance evidence. The same assistant can move between [design](../../game-design/SKILL.md), [art](../../game-art/SKILL.md) and [business](../../game-business/SKILL.md) without spawning agents. Preserve the user's instruction about the order of work, available tools and allowed commitments.

If the user requests a plan only, return the plan and the smallest discriminating experiment. If a prototype is authorized, build as far as the requested scope and available tools allow. If an installed engine or hardware test is missing, finish independent logic, assets, fixtures and integration notes, then identify the missing target evidence. An installation check, a script test, a model-generated walkthrough and an observed player session each support a different claim. Record each one accurately in the [status report](../templates/status-report.md).

## Sources

Clinton Keith, *Agile Game Development*, 2nd ed., chs. 2–4 (uncertainty and Scrum), 7–10 (done, planning and production), 22–23 (live work and small teams). Tracy Fullerton, *Game Design Workshop*, 5th ed., chs. 7–9 and 13–14 (prototyping, testing and production). Heather Maxwell Chandler, *The Game Production Toolbox*, chs. 6–7, 14 and 18 (feedback, tracking, builds and QA). The board, arithmetic and duel are original examples.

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

## Sources

Clinton Keith, *Agile Game Development*, 2nd ed., chs. 2–4 (uncertainty and Scrum), 7–10 (done, planning and production), 22–23 (live work and small teams). Tracy Fullerton, *Game Design Workshop*, 5th ed., chs. 7–9 and 13–14 (prototyping, testing and production). Heather Maxwell Chandler, *The Game Production Toolbox*, chs. 6–7, 14 and 18 (feedback, tracking, builds and QA). The board, arithmetic and duel are original examples.

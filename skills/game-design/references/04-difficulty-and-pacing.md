# Difficulty, learning and pacing

When people quit at a spike, locate the first breakdown from **notice → understand → choose → execute → recover**. Deliver a before/after beat chart, a ranked diagnosis and a test that can tell whether the change improved play. Raw death counts alone cannot identify the failing step.

## Three curves to keep separate

1. **Demand.** What does the encounter ask of a player? Split perception, planning, precision, concurrent tasks, resources and stakes. A wider timing window can help execution while leaving an invisible cue invisible.
2. **Capability.** What have players learned, what does their character own, and what input or sensory conditions are they using? A player with a stronger sword may clear a fight without learning its pattern. A newcomer using an unfamiliar controller can know the solution and still miss it.
3. **Interest.** What do they care about right now? A revelation, scenic reward, joke or reunion may be an interest peak and a difficulty trough. Sustained pressure can make events blur together. Rest gives attention a place to recover.

Flow is useful for asking whether perceived ability matches the task and whether goals and feedback are clear. It does not prescribe an ideal win rate. A power fantasy may intentionally undershoot ability. Horror can use temporary helplessness if players still understand what they can do. A quiet exploration game can raise curiosity without raising precision demands.

## Build the curve backwards

Write the final skill as an observable verb. Work back to prerequisites. Teach one cause in safety, give low-cost practice, vary the context, combine it with a known skill, then let the player demonstrate mastery. A demonstration that requires pressing a highlighted button measures compliance. A new situation where the player selects the response without prompting tests transfer.

| Beat | New demand | Cue lead / concurrent threats | Failure and recovery | Intended interest |
|---|---|---|---|---|
| Quay | Notice a tide mark | Static example / 0 | No loss, player controls departure | A glimpse of the flooded gate |
| Steps | Evade one surge | 1.2 s / 1 | Pushed back onto dry ground | Relief when the route opens |
| Bridge | Choose a safe side | 1.2 s / 1 | Short retry from bridge entry | Anticipate the moving gap |
| Tower | Read a previously hidden district | No timed threat | Bank progress | Discovery and rest |
| Sluice | Combine the surge with a familiar moving platform | 1.2 s / 2 | Retry at a safe platform state | A deliberate crossing under pressure |
| Optional spillway | Execute a tighter crossing | 0.9 s / 2 | Visible detour, optional reward | Show mastery without gating the story |

Times are sample authored values. Measure from the **first readable** cue to the last viable action, then subtract uninterruptible action time and end-to-end latency that has not already been counted. In one build the cue begins 900 ms before impact, evade needs 180 ms to become safe, the input path takes 70 ms and an attack can lock the player for another 300 ms. An overlapping worst case leaves 350 ms for noticing and choosing. A delayed cue can remove the window entirely. Measure actual overlap on supported hardware. Do not turn this example into a universal reaction-time target.

## Diagnose a level-two exit

### Establish a denominator and a window

For an authorized event export use the [level flow sheet](../templates/level-flow.md) and [offline analyzer](../scripts/level_flow.py). Its sample is a separate five-entry reconciliation test. This larger worked example illustrates the diagnosis.

Use distinct players in one build, difficulty setting and observation window. Keep attempts as a separate table. Track level reached, challenge seen, first action, outcome, restart, later completion and return. Deduplicate restores. A quit may be a pause, crash, completed demo or censored observation. Check time since last event and device failures before attributing intent.

**Illustrative counts, with a complete follow-up window.** Of 100 level entrants, 90 initiate the encounter. Of those 90, 36 clear on the first attempt and 54 fail. Of the 54, 42 retry and 30 of those eventually clear. Thus first-attempt success is 36/90 = 40%, retry among first failures is 42/54 ≈ 77.8%, and eventual level completion is (36 + 30)/100 = 66%. The 34 non-completers include 10 before engagement, 12 who never retry and 12 who retry without clearing. These are three distinct investigations. A restart count divided by all attempts would answer a different question.

### Choose a discriminating test

| Evidence | Alternative explanation | Small change or observation | Keep fixed |
|---|---|---|---|
| Never reaches the encounter | Landmark obscured, objective mistaken, load failure | Verify the transition, observe navigation, isolate a landmark | Enemy stats |
| No response to an attack | Cue lost in noise or player does not know a response exists | Compare uncluttered and crowded playback, then ask what action was possible | Attack timing and damage |
| Correct response starts late | Animation lock, input delay, unreadable anticipation | Log intent, acceptance and safe-state onset. Test a longer lead | Damage and resources |
| Reliable technique, insufficient resources | Optional purchases or prior damage made the checkpoint unwinnable | Reproduce the weakest legal loadout, add a recovery route | Enemy behavior |
| Immediate exit after failure | Confusing cause, long reload, unskippable replay, natural break | Offer quick retry and a clear return point. Check later resumes | Encounter challenge |
| Repeated success with no attention | Prior mastery, a dominant tactic or invisible optional depth | Add a visible optional test of a different skill | Critical-path accessibility |

If the data are absent, report hypotheses and prepare observation slots. Never fabricate a drop-off rate. Choose the cheapest test separating plausible causes. Change one dominant factor per diagnostic comparison. A bundled fix can still be appropriate for an obvious blocker, but its components cannot then be credited individually.

## Make failure informative and recoverable

- **Cost model.** With independent attempts and constant success probability p, expected failures before success are (1−p)/p. At p = 0.4 the expected overhead of a 20 s reset is 30 s, excluding play. Real learning, fatigue, quit behavior and resource loss break that assumption. Measure the distribution of time back to the decision.
- **Checkpoint contract.** A retry starts in a survivable state with enough information, basic resources, control and a safe camera. Avoid saving a projectile already intersecting the player. Test low health, depleted consumables, changed loadout, reconnect and resume. Provide a route out of an unrecoverable save.
- **Feedback.** Highlight one controllable cause and a plausible response after a failed attempt. Distinguish a deliberate risk from an input the game discarded. Keep feedback skippable. Show how a changed approach improved the result.
- **Difficulty options.** Describe effects in ordinary language. Separate timing, damage, puzzle hints and sensory presentation. Preserve narrative access and allow changes where possible. Reduced flashes, captions and remapping should stand apart from difficulty penalties.
- **Adaptive difficulty.** First offer a visible assist or a choice of route. If adapting dynamically, define a bounded range, evidence over multiple independent attempts, a cooldown to avoid oscillation, an opt-out and a fair restoration rule. Avoid changing a learned rule mid-action. Keep competitive scoring comparable and separate all adaptation from payment propensity.

## Release a correction

Record baseline build, affected segment, mechanism, old and proposed values, success criterion and guardrails. For the sluice, try restoring the 1.2 s visible lead only when the platform is obscuring the original cue. Check first response, later transfer, successful player satisfaction, retries and device performance. A higher clear rate with lower recognition on the next encounter means the change may have skipped learning. Keep a rollback setting and rerun one earlier and one later beat.

- [ ] A trigger, an input, a result and a retry can be reproduced from the weakest legal state.
- [ ] Interest and challenge have separately named peaks and recovery beats.
- [ ] The test covers intended newcomers and practiced players without blending their results.
- [ ] The intervention preserves a reason to learn, and avoids spending pressure after failure.

Use the [level chart](../templates/level-beat-chart.md), [onboarding](10-onboarding-and-ux.md), [game feel](07-game-feel.md), [readability](../../game-art/references/04-gameplay-readability.md), [playtest script](../templates/playtest-script.md) and [cohort definitions](../../game-business/references/09-analytics-and-ab-testing.md) as needed.

## Sources

Csikszentmihalyi, *Flow*, chs. 3–4 on experience, attention and challenge. Schell, *The Art of Game Design*, 3rd ed., chs. 10, 13 and 16 on mental models, balance and interest. Sylvester, *Designing Games*, ch. 3 on skill range and failure. Schreiber and Romero, *Game Balance*, ch. 11 on progression and player learning. Crawford, *The Art of Computer Game Design*, ch. 6 on learning curves. All encounter values and example observations above are synthetic.

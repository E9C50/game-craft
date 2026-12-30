# Playtesting and decisions from evidence

A playtest earns its cost when the result changes a decision. State which behavior matters, what could explain it and how each possible result would change the build. Provide a [moderator script and observation sheet](../templates/playtest-script.md), an analysis plan and a ranked fix list. Distinguish a planned session, an internal walkthrough, automated checks and actual player evidence throughout.

## Pick the method that can answer the question

| Question | Method | Evidence | Main limitation |
|---|---|---|---|
| Can a new player find and use the exit? | Observe an unassisted task with fresh participants | First action, attempts, help and recovery | A small purposive sample locates problems but cannot estimate prevalence precisely |
| Why did a player choose that tool? | Replay-assisted interview after the action | What they believed, expected and noticed | Memory and social pressure can distort explanations |
| Does a move feel responsive? | Real input on target device, timing capture and paired comparison | Event-to-screen trace, errors, preference and reason | Talking while playing changes timing |
| Which prototype has clearer rules? | Counterbalanced tasks if learning transfers little, otherwise separate groups | Independent first use, transfer and errors | Reusing the same puzzle teaches the answer |
| What happens on day seven? | Consent-based diary or longitudinal cohort | Context of return, qualifying actions and gaps | People who stop responding may differ from those who remain |
| Did a change cause more completions? | Properly randomized, sufficiently powered comparison | Predeclared metric, uncertainty and side effects | Exposure, attrition and interactions can invalidate the comparison |
| Does a save ever lose inventory? | Deterministic QA, adverse-state tests and replay | Before/after state and reproduction | Passing checks gives no direct evidence of enjoyment |

Use interviews for beliefs and meaning, observation for actions, telemetry for patterns at scale and performance traces for the machine. Disagreement is a lead. Someone who says an encounter was easy after repeated failed inputs may be describing understanding, not execution.

## Plan before recruitment

1. Write the decision, build identifier, device, target segment, primary task, intended sequence, acceptable alternatives, and a falsifying observation. Define an assisted attempt separately and set a neutral rescue point so later tasks can continue.
2. Recruit by relevant experience and context. For onboarding include people unfamiliar with this build and vary genre fluency where it matters. For advanced balance recruit practiced players. For accessibility work involve people who use the relevant access methods. A simulation is a screening tool, not a substitute for lived experience.
3. Separate internal shakeout from target-player evidence. A small first round is useful for frequent severe defects. Follow with fresh participants after a fix. For population estimates plan precision or statistical power before choosing the sample. An expected problem rate p would yield at least one sighting with probability 1−(1−p)^n under independent representative trials. With p = 0.10 and five trials this is only about 41%. A clean small test offers limited reassurance.
4. Arrange informed participation, scope of recording, access, retention and deletion. Offer a clear stop option without penalty. Avoid unnecessary identifiers and unrelated screen capture. Follow applicable safeguards for minors or vulnerable participants and obtain appropriate review before involving them. Do not contact anyone or upload recordings without authorization.
5. Pilot instructions, save slots, resets, logging and fallback on the actual build. Have a second way to record outcomes if a log fails. Decide how to mark a crash, a moderator hint, and an early voluntary stop.

## Run a neutral first-use session

- Open with “We are testing how the game communicates. You may pause or stop whenever you need.” Avoid suggesting the intended emotion or answer.
- Ask for prior experience in ordinary language. Give a goal rather than a method, such as “Get the parcel across safely.” Naming the secret lever would destroy the discovery test.
- Observe silently through time-critical play. For a planning screen, a separate think-aloud task can uncover the player's model. Ask “What are you considering?” Wait. Keep praise and corrections until the task ends.
- Record a timestamped sequence of cue, action, system response, outcome and any intervention. If a participant asks for help, ask what they expected to happen. Use the preplanned rescue only when needed, mark it and continue. Stop for distress, repeated discomfort or consent withdrawal.
- After the attempt ask “What did you expect then?”, “What changed?”, “What would you try next?” and “Was there a point when you wanted to stop?” Ask for the cause before mentioning the team's theory. Give the participant space to disagree.
- Finish with a short, optional rating for one concept at a time, anchored in words. For example, rate understanding of the warning from “no idea what it meant” to “could explain what to do next.” Keep enjoyment and difficulty separate. Collect open feedback before proposed solutions.

## Worked synthesis · invent no missing evidence

The following fictional notes demonstrate coding. They are not player findings.

| Participant and time | Observation | Possible explanations | Next discriminating check |
|---|---|---|---|
| A, 00:36 | Turns away when bell starts, stands in the wave and asks where it came from | Off-screen cue or misleading sound direction | Play muted and compare camera orientations |
| B, 00:42 | Says “dodge,” presses while locked in a swing, gets hit | Buffer absent or window too short | Compare input received, accepted and safe-state times |
| C, 00:53 | Waits after death for an automatic retry until prompted | Restart label looks like a status message | Replace with a clear action and test with a new participant |

Do not report these three cases as a single difficulty diagnosis. First reproduce the timing defect mechanically. Then test the cue and restart affordance separately. If an actual study has two unassisted clears, one helped clear and one crash, report those four outcomes explicitly. Excluding the crash may be justified for a narrow comprehension estimate, but it remains in the session and stability report.

### Turn a request into a finding

“Make the boss weaker” is a suggestion. Preserve the player's account, identify the observed failure and test a competing explanation. A good finding names the affected players and build, observable behavior, consequence, evidence quality, possible cause, low-cost change, owner and retest. Do not vote on a proposed solution by counting how often it was suggested.

| Severity | Typical evidence | Response |
|---|---|---|
| Blocking or harmful | Cannot continue, progress loss, unsafe stimulus or unintended purchase | Stop affected exposure, reproduce and fix before resuming |
| Major | Repeatedly undermines the core skill, excludes a supported group or causes substantial frustration | Assign a change and verify on the same task and a transfer task |
| Moderate | Recoverable confusion, lost time, inconsistent expectation | Batch by shared cause, test the cheapest correction |
| Minor | Cosmetic inconsistency with little observed effect | Record without displacing a core failure |

Keep severity and confidence separate. One reproducible lost save is urgent. Several opinions on palette preference are weaker evidence for changing a readable visual system. Track frequency as affected participants divided by those who had the opportunity, with repeated attempts reported separately. Preserve contradictory cases.

## Retest and close

- [ ] Capture build, device, inputs, task, cohort, help policy and exclusions. Keep personal information out of the shared report.
- [ ] Tag claims as observed, reported, measured, inferred or proposed. Never substitute imagined participants for a missing session.
- [ ] Use a comparable task with fresh first-time players for discoverability. Use returning players to check relearning or new regressions.
- [ ] Check downstream transfer, access modes and neighboring encounters. Shorter time can indicate confidence or a skipped choice.
- [ ] State what changed, whether the original failure is resolved, which competing hypothesis remains and the smallest next test.

For field tests see [analytics and experiments](../../game-business/references/09-analytics-and-ab-testing.md). For a design review without participants use [design lenses](15-design-lenses.md) and clearly label it a review.

## Sources

Drachen, Mirza-Babaei and Nacke, eds., *Games User Research*, chs. 7–8 (methods), 11 (observation), 14–15 (evaluation), 19–20 (analytics), 22 (validity) and 27–29 (special populations and context). Fullerton, *Game Design Workshop*, chs. 9–11. Hodent, *The Gamer's Brain*, chs. 11–12 and 14. The prompts, severity examples and synthetic observations are original.

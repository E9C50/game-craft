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

## Specify a study someone else could run

Convert “is the game fun?” into an experience, an opportunity to exhibit it, observable evidence and a decision. For a difficult dodge, separate noticing a warning, predicting the hazard, choosing a response, executing it and wanting to try again. A single hit can occur at any of those breaks. For each one identify the evidence you would need and a finding that would reverse your recommendation. Refuse to put all five meanings into one satisfaction score.

### Select the method by uncertainty and access

| Method | Best question | Minimum material | Keep the output within this boundary |
|---|---|---|---|
| Cognitive walkthrough | Which prerequisite might a first-time player miss? | Task path and repeated review from a novice's information state | A prediction for testing |
| Multi-reviewer heuristic pass | Where do established usability principles conflict with the design? | Independent notes, severity rules and reconciliation | Expert review, with intentional violations identified |
| Paper or clickable prototype | Can a player predict an outcome or navigate a branch? | Real choices, consequences and a fixed facilitator script | Rule or navigation comprehension |
| Silent observation | What does someone do under time pressure? | Working input, clock, task, observer sheet | Behavior in this setup |
| Concurrent explanation | What is someone comparing in a slow management decision? | Safe pause points and restrained prompts | Expressed reasoning, with altered task load |
| Retrospective replay | What did the player think the bell meant? | Agreed time markers, permitted replay and open prompts | Recollection, vulnerable to hindsight |
| Paired play | How do partners share initiative? | Two roles, handoff, recovery and alternate communication | Pair behavior, with expertise and familiarity recorded |
| Card sorting or label matching | Where would people look for a setting? | Representative labels and distractors | Grouping or vocabulary, still requiring a navigation test |
| Accessibility session | What prevents independent completion with an intended access method? | The actual device, assistive setup and participant-controlled pacing | Observed barriers and adaptations in the tested conditions |
| Diary and follow-up | What led to or prevented a voluntary return? | Low-burden prompts, contact permission and a time window | Context from respondents and explicit missingness |
| Survey | How do respondents rate one experience? | An interpretable sampling frame, tested items and response accounting | Reported attitudes among the covered population |
| Event analysis | Where and for whom does loss concentrate? | Verified event meaning, eligibility, build and observation cutoff | Distribution and associations, rarely cause on their own |
| Controlled comparison | Does a specific change affect the chosen outcome? | Assignment plan, adequate units, stable build, exposure checks and guardrails | Effect under the tested allocation, population and conditions |

Match participants to the decision. “Plays games” is a poor substitute for experience with the input device, vocabulary and genre. Recruit from the expected skill range, include people likely to encounter the barrier and avoid studying only the team or the most engaged community. Record relevant experience in broad categories. Collect only what the question requires. For specialized access modes, ask what setup and pace are comfortable. Rehearse with the same configuration and make stopping easy.

Choose the amount of evidence before promising precision. A small round can reveal a recurring confusion and guide a repair. It gives little basis for a population rate. As a thought experiment, if each independent participant has a 10% chance to expose a specific defect, five participants miss it with probability `0.9^5 = 59.05%`. Independence, exposure and the true detection probability are usually unknown. Missing a problem in a short round is weak assurance. For a quantitative effect, use [experiment planning](../../game-business/references/09-analytics-and-ab-testing.md) with a meaningful change and an appropriate unit. For a deterministic crash, reproduce and fix the defect directly.

## Run rapid repair without contaminating a comparison

Use **Rapid Iterative Test and Evaluation (RITE)** for consequential usability problems that can be diagnosed, changed and retested quickly. Reserve engineering or design time between sessions, preserve the baseline, agree who can approve a fix and keep an exact record of which participant saw which version. Avoid this workflow for estimating the causal effect of a stable treatment. The treatment keeps changing.

1. Dry-run the task and recording path. Confirm that the facilitator can reset progress, reproduce the first failure and switch builds. Have a fallback if the observation feed drops. A missing video does not erase a timestamped observation. Mark which evidence is absent.
2. Identify the failure before debating the request. A player saying “make it easier” after trying an unresponsive command could need earlier feedback, a better input window or a different control label. Reproduce the behavior without coaching and collect the relevant clock or state.
3. Classify the fix at the debrief. If cause and low-risk remedy are clear, change and retest. If cause is clear but repair is larger, schedule the owner and provide a controlled alternative. If cause is uncertain, keep the relevant build stable and design a discriminating observation.
4. Validate a changed build internally with an unchanged neighboring task. Record build identifier, exact edit and possible trade-off. Run the same opportunity with a fresh participant. For a learning claim include a new encounter using the same principle.
5. Close each finding against its own acceptance condition. A later player who never sees the retry screen offers no evidence that its label now works. A fix that accelerates retry but removes an accessibility option is incomplete.

### Example version ledger

All rows below are fictional exercises. The assignment would need actual participants and an approved study before any player claim.

| Version and opportunity | What the exercise records | Decision | Next proof |
|---|---|---|---|
| R0, defeat shown | One person waits 12 seconds for automatic recovery, then asks for help | Reproduce inactive-looking retry control with controller focus | Separate focus defect from wording |
| R1, focus repaired | An independent user reaches the control and expects it to spend currency | Keep focus repair and inspect wording, cost and icon | State the actual no-cost behavior and preserve the back action |
| R2, no defeat reached | Person clears the wave on the first attempt | No observation of retry | Provide an explicit, separate recovery task after first use |
| R2, retry reached | Button is selected without help, player loses a preferred setting | Control appears usable in this case, record a separate persistence defect | Restart with an altered setting, then retest another input device |

Do not pool R0, R1 and R2 into a single “after” rate. Show the sequence and which failure persisted. A later fixed-build comparison can estimate the size of a change if it is worth knowing. If two fixes ship together, avoid assigning one an unsupported individual effect.

## Write questions people can answer

State one concrete reference period, event and construct. Ask for the player's interpretation before presenting your own. Use a neutral opening, then a focused probe. Where answers are ordered, label both ends and keep direction consistent. A “did not see this” option is different from a neutral belief. Permit omission. Randomize unordered alternatives when order could be influential, respecting logical groups and access needs. Pilot the translated wording with actual readers before comparing languages.

| Leading or ambiguous | Improved prompt | Complementary check |
|---|---|---|
| “Did the helpful bell make dodging easier?” | “What, if anything, did that sound tell you?” | Did the player change direction before impact? |
| “Was the fight fair and exciting?” | “How predictable was the next hit?” Then separately ask about excitement | Record warning exposure, input and failure cost |
| “Would you play every day?” | “What would you choose to do next if this session ended here?” | Offer a genuine choice to stop, with compensation unaffected |
| “How hard was everything?” | “During the second wave, how difficult was it to choose a safe direction?” | Compare decision time and motor execution separately |
| “Rate this control from one to five” | “How confident are you that you could repeat that move?” Give labeled choices from no confidence to complete confidence | Try a new situation requiring the same move |

Never infer that a home-grown item is a validated scale. For a named instrument verify permission, target language, population, scoring, missing-item policy and comparability before administering it. Avoid silently altering a standardized instrument then reporting its norms. For a small custom rating show counts by response category, eligible respondents and missing answers. Numeric labels on ordered responses alone do not establish equal distances. A high average can conceal opposite reactions to an accessibility compromise.

### Convert an observation into a release decision

Use distinct identifiers for task opportunity, attempt and participant. One person can produce many attempts and sentences. If 12 people entered a study, nine reached the second wave, six were exposed to the warning under comparable conditions, and three of those six missed it, the directly observed miss fraction among exposed people is 3/6. The three who never reached the wave and the three in the wave without comparable exposure belong in a separate explanation. Reporting 3/12 as a warning-recognition rate would obscure both eligibility problems. A failure to expose people to the warning may itself be the most important defect.

An issue card should fit on one screen.

| Field | Example of useful detail |
|---|---|
| Decision and owner | Keep the bell timing or change the off-screen cue. Encounter designer owns the replay |
| Behavior and scope | First impact, speaker output muted, camera facing away, no supported alternative visible |
| Count and opportunity | Affected participants over relevant opportunities, repeated attempts separate, assistance labeled |
| Severity and confidence | Blocks an intended access path. Reproduction confirmed internally, prevalence unknown |
| Candidate cause and alternative | Warning drawn outside the viewport. Competing explanation involves a small or occluded effect |
| Change and cost | Add a directional shape in the safe area, maintain a clear central view and existing audio |
| Retest and guardrail | Repeat with a different camera, input and hazard direction. Verify warning timing, clutter and false alarms |
| Remaining uncertainty | Whether new players interpret the shape and transfer it without training |

Prioritize irreversible loss, avoidable harm and inability to use an intended access path ahead of aggregate preference. For remaining items balance impact on the promised experience, breadth of exposure, strength of evidence, reversibility, cost and dependencies. A critical but uncertain issue may warrant a fast reproduction task before expensive rework. A minor but widespread wording issue may be a cheap batch fix. Do not multiply arbitrary ordinal scores into a false precision ranking.

Return at least one behavior worth preserving. If players consistently waited to hear a second bell before committing, a longer warning may erase a successful listening decision. Retain that interval while improving off-screen direction. Attach a short version ledger, opportunity counts, contradictory evidence and unresolved questions. Keep identifiable session material out of general production documents. When no participant data exists, deliver the moderator packet, proposed comparisons, acceptance observations and any verified machine results with clear boundaries.

## Sources

Drachen, Mirza-Babaei and Nacke, eds., *Games User Research*, chs. 7–8 (methods), 9 (surveys), 11 (observation), [13 (RITE)](https://academic.oup.com/book/26677/chapter-abstract/195457486), 14–15 (evaluation), 19–20 (analytics), 22 (validity) and 27–29 (special populations and context). Fullerton, *Game Design Workshop*, chs. 9–11. Hodent, *The Gamer's Brain*, chs. 11–12 and 14. The prompts, severity examples and synthetic observations are original.

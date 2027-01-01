# From an idea to a playable test

Pick the cheapest artifact that preserves the uncertain part of the design. Deliver the artifact appropriate to the request, the rules needed to run it, a decision criterion and a record of what remains untested. A concept brief, a test of timing and a production-quality sample answer different questions.

## Choose the next question

1. Translate “a cozy mystery with strategy” into an observable experience. Example: a player explains two plausible suspects, trades one opportunity to check a clue and feels responsible for naming a suspect.
2. List assumptions under desirability, comprehension, feasibility, production cost and sustainability. Rank by how much work a false assumption would invalidate and how cheaply it can be tested. When hardware viability is genuinely uncertain, do a small technical test before paying for content.
3. Choose two or three alternatives that differ on a causal rule. For a deduction game, try limited visits versus limited questions, keeping clues constant. Pick the comparison that would change the decision. Reject ideas that only add volume to an untested verb.
4. Write an explicit failure interpretation. If players never notice a clue, a verdict on deduction quality is premature. If they see every clue and the answer is obvious, the information structure needs work. Decide when to revise, narrow or drop a premise.

## Choose fidelity by risk

| Question | Minimum useful prototype | Preserve | Cannot demonstrate |
|---|---|---|---|
| Is the trade interesting? | Cards, tokens, one-page rules | Information timing, opportunity cost, end state | Real-time feel or polished onboarding |
| Can players understand the sequence? | Clickable screens or paper frames | Wording, spatial hierarchy and recovery | Text legibility on every device without target checks |
| Is the move satisfying? | One digital controller in a test room | Input, motion, camera, collision, audio timing | A full campaign's pacing |
| Does the economy stall? | Ledger, spreadsheet or simulation | Action policies, timing, caps, unlucky tails | Human preference or actual willingness to pay |
| Can the art communicate? | One representative view at target size, then a moving stress case | Camera, contrast, overlap, UI and worst effects | Full asset production speed |
| Is the style affordable? | One final-quality slice through the real pipeline | Toolchain, rework, import and measured device cost | Broad demand or all content costs |
| Does a group cooperate? | Two participants on asymmetric information | Communication, waiting, failure and responsibility | Public matchmaking scale or long-term community health |

A hand-run facilitator can stand in for costly automation. Give them written rules and record every intervention. A facilitator who quietly rescues a player can manufacture a successful test. If the selling point is immediacy or physical precision, move to a digital prototype early.

## Build a paper prototype someone else can run

**Question.** Does choosing when to investigate beat simply visiting every stall? The following miniature is a reusable design exercise, not a validated game.

**Components.** Three suspect cards for a baker, a courier and a gardener. A hidden incident card. Two time tokens. Four labeled clue locations. On a small sheet write the public facts in the table.

| Suspect | Mud on boots | Knows the bell code | Has a cart | Uses blue twine |
|---|---|---|---|---|
| Baker | No | Yes | Yes | No |
| Courier | Yes | Yes | No | Yes |
| Gardener | Yes | No | Yes | No |

**Setup.** A facilitator selects one suspect using a shuffled card, keeps it hidden and puts the other two aside face down. The four clue locations reveal one property each for the selected suspect. The player knows the table and gets two tokens. Each visit costs one token. The player can name a suspect after either visit. Name the correct suspect to solve the case. A wrong answer ends the round. Reveal the hidden card and let the player explain the deduction.

**Manual trace.** Mud is present, ruling out the baker. A missing code points to the gardener. A second question about cart ownership would also distinguish gardener and courier. Asking about cart and then twine can be redundant because they partition the suspects the same way. This may teach information value once, but repeated identical cards become a lookup puzzle.

**Revision options.** Change the property matrix between cases, or give one location a public consequence such as losing a chance to protect a witness. Preserve a solvable path and check it by enumerating each hidden suspect. Compare fresh cases with the same number of steps. Do not increase the number of suspects until the existing second choice produces an explanation. If the goal is social negotiation, a deterministic deduction sheet is insufficient. Add distinct player knowledge and run a paired test.

## Move from prototype to production deliberately

- **Prototype exit.** The player can reach the decision, fail, recover and try an alternative. The test answers a specific question with known limitations. Archive the build, data, rules and findings. Mark throwaway shortcuts explicitly.
- **Production probe.** Keep one representative difficult case and integrate the real control, save, input, art, accessibility and build paths. Measure time to create a second comparable unit. A handcrafted showcase may conceal an unaffordable production process.
- **Design document.** Start with a [one-page design](../templates/one-page-design.md). Expand the [GDD](../templates/gdd.md) only where another person or future change depends on a rule. Link to the maintained data or scene instead of duplicating tables that will drift. Identify assumptions, open choices and out-of-scope ideas.
- **Iteration.** For each change, state observation → hypothesis → smallest change → evidence → keep, revise or revert. Preserve the last functioning baseline. Confirm changed data appears in the build. Time a complete change-and-retry loop before optimizing a subsystem.
- **Scope.** Separate what proves the idea from what customers can fairly buy. See [production gates](../../game-director/production/milestones.md) and [scope and risk](../../game-director/production/scope-and-risk.md). If actual implementation is requested, use the [engine protocol](../../game-director/engine/engine-protocol.md) for the project's current version.

## Common false positives

| Failure in the test | How to detect it | Correction |
|---|---|---|
| A developer explains the intended answer | Every success follows an intervention | Reset, remove the prompt and try a fresh participant |
| A polished image carries weak interaction | Admiration stops as soon as choices repeat | Test a changed state without additional art |
| Two variants change presentation and rules together | The result cannot identify which change helped | Isolate the lever or label the result a package comparison |
| A chosen seed is unusually friendly | Random starts often strand players | Enumerate extremes and record the seed with each result |
| A simulator proves the designer's assumed policy | Real players use a different path | Add plausible policies and compare observations |
| The prototype has no ending | Players ask whether they have finished | Provide completion, failure, restart and a stopping point before measuring interest |

## Done for this pass

- [ ] The intended player, risk, comparison, resource cap and decision rule are written down.
- [ ] Setup and reset are repeatable. Every component and permitted action is present.
- [ ] The evidence answers the question at an appropriate fidelity. Other claims remain open.
- [ ] A [playtest](14-playtesting.md) or deterministic verification covers the key failure path.
- [ ] The next step retires a specific risk, and unneeded content work has been removed from the queue.

## Run seven stages as decisions

This is a working adaptation of Fullerton's player-centered process. A stage earns its place by changing the next commitment. Return to an earlier question whenever the evidence changes. A mechanic fix in an existing game rarely needs all seven stages. If the user asks for a proposal before implementation, honor that boundary. For a requested implementation inside an approved project, working software and verification belong in the answer.

| Stage | Work at risk | Smallest useful output | Advance when | Return when |
|---|---|---|---|---|
| 1. Frame and explore | Team builds different fantasies | Experience sentence, three competing verbs, one-page concept | Another person can describe the decision and stakes | Everyone describes only setting or art |
| 2. Physical model | Core rules supply no decision | Cards, tokens, facilitator instructions, failure trace | A second operator can run an unfamiliar case | The facilitator supplies the missing choice |
| 3. Optional presentation | A costly direction lacks agreement | Treatment, original image brief, interaction strip, cost envelope | People responsible for the commitment understand scope and risks | A feature is being promised without a feasible proof |
| 4. Digital experiments | Timing, usability or technology might invalidate the idea | Focused runnable tests with versioned settings and controls | Real inputs, failures and recovery expose the intended effect | Automation or placeholder feedback changes the decision |
| 5. Living design record | The next person will implement another rule | State table, data ownership, example, exception and acceptance | A collaborator can reproduce one complete case | Multiple documents disagree with the executable rule |
| 6. Production | A good case cannot be repeated at cost | Second unit with production tools, import, save, review and budget | The team can produce representative work and estimate rework | A one-off solution is needed for every instance |
| 7. Finishing and QA | Integration, accessibility or migration failures ruin the experience | Reproducible build, fresh first use, regression cases and release decision | The approved experience and critical recovery paths work on target | A blocker reopens a design assumption or destroys progress |

A paper model is optional when physical timing is the uncertain variable. A sprint can include stages two, four and five for one mechanic while a different team validates stage six on a mature system. Track maturity **per decision**. A puzzle can be logically complete while camera control, voice delivery and localization remain unproven.

### Find alternatives that change the experience

Start with a constraint the team can test, such as “the player can ask two questions and must leave one relationship intact.” Generate alternatives around what gets spent, who knows what and when commitment becomes irreversible. Change a single constraint enough to create a different decision. Keep a separate evaluation pass so the first attractive pitch cannot silently become the only candidate.

| Alternative | Action to observe | Likely confound | Cheap rejection test |
|---|---|---|---|
| Spend time at stalls | Player sacrifices one lead to reach another | Route length dominates information value | Equalize walking time on paper and compare choices |
| Spend trust with witnesses | Player protects a relationship while pursuing a lead | Consequences appear too late to anticipate | Put the possible reaction beside the action |
| Spend one public accusation | Player weighs certainty against the risk of a missed opportunity | Memorized role rather than deduction | Use an unfamiliar matrix and ask for remaining possibilities |

Filter by player promise, novelty of the decision, production burden, key dependency, possible harm and time to disprove. A beautiful but unaffordable route is a candidate for a smaller proof. A perfectly feasible route with no remaining decision needs a different verb. Choose one experiment and retain the strongest rejected alternative with a reason it might come back.

## Stress the paper game before adding content

The three-suspect sheet above has more structure than its four locations suggest. Label the suspects B, C and G. Before a visit the uncertainty set is {B,C,G}. A mud query splits it into {B} and {C,G}. The code query isolates G. Cart and twine both isolate C, with opposite answer labels. Identical partitions have the same information value even if the fiction feels different.

With a uniform hidden suspect and a player who stops at certainty, a useful first question resolves one case in three. The other two need one more informative question. With proper follow-up, the expected visits are `1/3 × 1 + 2/3 × 2 = 5/3`. A policy committed to cart then twine cannot distinguish B from G if a cart is present. A forced guess in that branch succeeds half the time under the uniform prior. Overall success is then `1/3 + 2/3 × 1/2 = 2/3`. A player who knows one suspect is more common has a different prior. Write down that assumption before comparing.

Now ask which decision is actually interesting. If one question immediately proves guilt, players can optimize the first visit without engaging the story. Replace a redundant location with a limited chance to protect someone, add a public consequence, or let an answer constrain future availability. Check for an accidental unwinnable case **after** the revision. Retaining an always-correct path may matter for a deduction puzzle. A drama can allow uncertainty if responsibility and consequences are readable.

### Make a runnable case envelope

1. Give the facilitator a sealed answer, public sheet, turn costs, exact replies and rule for an ambiguous question. Give the player only the information the eventual interface can provide. Use cards with distinct silhouettes or labels so the exercise also works without hue recognition.
2. Enumerate each hidden answer and legal first action. Mark which answer sets remain after each result. For each nonsingleton set list at least one legal follow-up, or document the intentional uncertainty. Include an illegal repeat, an early accusation, an interruption and a failed reveal.
3. Record the state before each action, the player's intended result where appropriate, the action, disclosed information, cost and remaining choices. If the facilitator improvises, mark the trial and write down exactly which missing rule prompted the intervention.
4. Trade the packet with another operator. Ask them to run one unseen combination without designer help. An unresolved rule goes back into the packet. A misunderstood clue that was correctly delivered goes into the comprehension investigation.
5. Run the revised packet with an unfamiliar answer matrix. Preserve an unchanged control case so a better result can be separated from learning. Keep solutions separate from the page players see. Avoid a celebratory reveal that accidentally rewards an unsupported guess as skill.

## Split software experiments by the part that has to be real

| Track | Preserve faithfully | Substitute temporarily | Acceptance trace |
|---|---|---|---|
| Rules and systems | State transitions, costs, rounding, save boundary, seed and terminal cases | Art, geography and animation | Same decision and state produce the specified result after reload |
| Control and feel | Input device, frame cadence, camera, contact, cancellation and feedback | Final scene detail, breadth of enemies | Action, visible cue and result on a shared clock under representative load |
| Interface and understanding | Actual text lengths, navigation, information order, focus and error recovery | Production artwork, optional pages | New user completes an unfamiliar case without facilitator rescue |
| Technical and production | Expensive interaction, target device, real import and update process | Irrelevant content quantity | Two distinct assets or levels survive a change, reimport and replay |

An early digital test can still use a human to select the next event behind a screen. Make the facilitator's vocabulary and response delay explicit. If the final system cannot remember every player's improvisation or respond instantly, the operator must not do so either. Separately test whether the promised automation can supply the necessary variety. A human-run prototype may establish that responsive dialogue has value. It provides no cost or reliability evidence for a deployed dialogue system.

Connect experiments with one shared event. The mystery prototype might call the event “clue disclosed.” Record case, step, chosen location, cost, remaining candidate count and whether an answer was already public. A UI trial needs the moment the answer actually becomes visible. The rules simulation may end when the answer is selected. The save test needs a durable commitment. Distinguish those instants. If a quit between selection and visibility spends time without preserving the answer, fix the transaction and replay the same trace.

## Choose a document by the next reader's decision

- **One-sentence promise and concept page.** A collaborator should be able to identify the player, action, consequence and reason to return. Put the cut line and untested dependency next to the attraction. Use the [one-page template](../templates/one-page-design.md).
- **Interaction sequence or storyboard.** Show the frame before a choice, information available, input, immediate response and changed state. Include a refusal or error, an interrupted action and a later consequence. Distinguish authored imagery from captured play.
- **Rule page and decision table.** State legal preconditions, rejected cases, precedence, terminal behavior and owner. Give one valid numerical example and a near miss. Link the table, formula or executable fixture considered authoritative. Remove the duplicate from the pitch.
- **Flow diagram and wireframe.** Label transitions by cause, focus and saved state. Give every modal a safe exit. Include the return after a device change or reload. Check a translated long label before signing off fixed geometry.
- **Content map.** Each row identifies the lesson, dependency, first use, escalation, recovery, optional discovery and reuse. Count unique production requirements separately from new combinations of old ones. Use the [beat chart](../templates/level-beat-chart.md) for spatial work.
- **Decision history.** Keep alternatives, decisive evidence, responsible owner and review condition beside the current choice. Archive superseded rules with the build they describe. The [director log](../../game-director/templates/decision-log.md) helps when several disciplines depend on a result.

### Three exercises with a stopping rule

**Remove a verb.** Run the clue game without accusation until the end. Observe whether either visit changes. If certainty and choices are identical, early accusation is decoration unless saved time has value. Either give the saved opportunity a consequence or remove a prompt.

**Invert information.** Give two players different columns and one shared time budget. Forbid a facilitator from summarizing both sheets. Track who initiates the second visit and whether either person could solve the case alone. If the interaction reduces to reading a checklist aloud, redesign the dependency before adding a lobby.

**Measure a second unit.** Give another author the rule page and ask for a new case using existing tools. Record authoring, checking, import, implementation and review separately. If the second case needs a custom rule to be interesting, revise the content system or reduce the promised case count. Carry the observed range into [scope and risk](../../game-director/production/scope-and-risk.md). A first sample is evidence about one unit. A repeated process is the start of a production forecast.

## Sources

Fullerton, *Game Design Workshop*, 5th ed., chs. 1, 3, 6–10 and 13–14 on iterative design, prototypes, evaluation and documentation. Sylvester, *Designing Games*, chs. 11–14 on assumptions, dependencies and iteration. Keith, *Agile Game Development*, chs. 2, 7 and 10 on maturity and repeatability. The clue exercise and trace are original.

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

## Sources

Fullerton, *Game Design Workshop*, 5th ed., chs. 1, 3, 6–10 and 13–14 on iterative design, prototypes, evaluation and documentation. Sylvester, *Designing Games*, chs. 11–14 on assumptions, dependencies and iteration. Keith, *Agile Game Development*, chs. 2, 7 and 10 on maturity and repeatability. The clue exercise and trace are original.

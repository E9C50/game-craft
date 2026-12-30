# Logic puzzles and match games

Decide whether the intended pleasure is a single insight, sustained reasoning, spatial fluency or opportunistic cascades. Deliver a rule, an example state, a solution or valid path, a hint ladder and a test for unintended dead states.

## Author an insight

Write the specific misconception the puzzle should overturn. Introduce the relevant operation without decoys. Follow with a variation where rote copying fails, then combine the operation with one known rule. Distinguish the visual search for a control from reasoning about its effect. A missing affordance should not be counted as puzzle depth.

**Example.** Three lamps begin off. The left handle toggles lamps 1 and 2. The right handle toggles lamps 2 and 3. The intended discovery is that using both toggles the middle twice. The reachable on-sets are empty, {1,2}, {2,3} and {1,3}. A goal of all three is unreachable, because each move preserves parity of the lit count. Add a single-lamp switch only if breaking that invariant is the intended next lesson. After a solve, change the starting state and ask for a prediction.

## Check the state space

Represent state with enough information to determine legal actions and the outcome. For small deterministic puzzles enumerate reachable states from the start and record a predecessor for each first visit. Breadth-first search finds a shortest solution for equal-cost moves. For weighted actions compare total cost. Mark irreversible dead states and give undo, reset or a useful warning. For uniqueness, check distinct solutions under the intended equivalences. Swapping two independent operations may produce the same insight. A shortest path says little about how visible that insight is.

For a match board define adjacency, shape rules, gravity, refill, blockers, cascade order and whether a move must produce a match. Start with at least one valid move and avoid pre-solved goals. After an automatic cascade, verify legal continuation or a fair reshuffle. Test that reshuffling preserves collected objectives, rare pieces and remaining moves where promised. For variable boards, evaluate many seeded starts under several plausible player policies. Report the tail of poor starts and how often the board needed rescue. A solver with access to future random refills overestimates human chances.

## Tune help without taking away discovery

Give a first hint about **where to inspect**, a second about **which relationship matters**, and a final optional demonstration of a step. For the lamps, point to the middle, then ask which lamp both handles affect, then show one handle and invite a prediction. Preserve undo and let players control reveal. Record time to first hypothesis, repeated unproductive moves, voluntary hints, explanation after solving and unprompted transfer. High completion with no transfer may mean the hint supplied the answer.

**Return and model.** A finite, curated insight sequence fits premium. Recurring challenges should allow flexible return and archived puzzles. F2P can use optional themes or additional packs. Never engineer an unwinnable board, secretly alter refills after spending, or require a paid hint to repair unclear rules.

## Working references

Use [learning and pacing](../references/04-difficulty-and-pacing.md), [onboarding](../references/10-onboarding-and-ux.md) and [playtesting](../references/14-playtesting.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

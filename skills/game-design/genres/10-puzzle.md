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

## Track the insight separately from the answer

Write the intended discovery as a relationship the player could demonstrate on a changed board. In the lamp example, toggling the middle twice restores its starting state. A player may also learn that each move changes the total count of lit lamps by an even amount. Those are different insights. One solves a particular target. The other explains why an entire family of targets cannot be reached. Choose which idea the next room is meant to test.

For the target {1,3}, at least two moves are needed from the empty board because neither single handle produces it. Left then right and right then left both work. The two solution strings lead to the same state. A solver counting strings can report two solutions while a designer intends a unique **idea**. Define whether order, final state, minimal length or explanation is the relevant notion of uniqueness before rejecting a level.

### Build a small state graph

Use a row for the current set of lit lamps, legal actions, resulting sets, distance from the start and which clue the action demonstrates. Mark revisits. A breadth-first search on this finite puzzle with equal action costs finds the shortest number of moves. If inspecting a clue costs time, undo costs a resource or a handle is usable only once, include those conditions in the state and use a cost model appropriate to the question. Two matching lamp arrangements can have different remaining actions.

Try a fourth lamp and a third handle that toggles lamps three and four. Ask for the two outside lamps lit. Activating each handle once makes the interior lamps toggle twice. Three actions are necessary because the two outside lamps require their adjacent handles and both central lamps need the middle correction. An unfamiliar player who carries the relationship into the new layout supplies stronger evidence of learning than someone who repeats the original clicks.

### Calibrate aid and return

Offer help in layers. First restate the goal and show which lamp changed. Next invite the player to compare what happens to the middle lamp after two different moves. Only then show a possible next move or a complete explanation on request. Test undo without charge, reset, a hint when nearly solved and order changes after returning from a break. Record voluntary hint use, time before the first informative action, repeated identical mistakes and transfer to the next layout. A fast solve following an explicit hint does not establish independent discovery.

For premium, use a finite sequence in which a rule returns with a new constraint. For F2P, keep prior puzzles and explanations accessible, with clear optional packs or themes. Changing the answer because a player declines to pay undermines the reasoning contract. If the design instead relies on continuing refills, cascades and limited storage, switch to [match and merge](24-match-and-merge.md) and measure board opportunity, reshuffle behavior and the worst affordable recovery.

## Working references

Use [learning and pacing](../references/04-difficulty-and-pacing.md), [onboarding](../references/10-onboarding-and-ux.md) and [playtesting](../references/14-playtesting.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

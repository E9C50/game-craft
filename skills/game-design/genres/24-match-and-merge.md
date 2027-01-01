# Match-three and merge puzzles

Use when the repeated decision is a local exchange, a planned cascade, or sacrificing space to grow valuable pieces. A match board rewards anticipating how removal changes the next position. A merge board rewards choosing what to keep while future inputs compete for space. Pick one primary decision and a persistent reason to care about the result. For deterministic deduction independent of replenishment use [logic puzzles](10-puzzle.md).

## Make a match board someone can replay

Specify coordinates, adjacency, forbidden cells, valid exchanges, how many cells make a match, whether a move is charged, gravity direction, simultaneous clears, refill order, special pieces, objective order and end condition. Use a small board with a recorded input sequence before turning on free random generation. Keep the presentation trace separate from the rule trace.

Here is a five-by-five test. Rows run top to bottom and columns left to right, both starting at one. Letters are piece types. A legal orthogonal swap creates a horizontal or vertical line of at least three. No obstacles, diagonals, special pieces or initial clears apply. Invalid moves return the board without costing a move.

```text
ABACA
BCBED
DAECC
BCCDE
CDEAB
```

There are 20 horizontal and 20 vertical adjacent pairs, hence 40 candidates. Exactly four swaps create a line before gravity. Compare the entire set with the implementation.

| Swap (row,column) | Cells cleared before falling | Value if the goal is removing C pieces |
|---|---|---|
| (1,2) with (2,2) | Row 2, columns 1–3, B | No immediate C |
| (3,3) with (4,3) | Row 3, columns 3–5, C | Three C near the right |
| (3,4) with (4,4) | Row 4, columns 2–4, C | Three C across the center |
| (4,1) with (5,1) | Row 4, columns 1–3, C | Three C near the left |

Give the center tile at (4,3) an underlying objective layer. Now two of the C clears hit it directly. Put a second underlying target at (4,4) and one of these clears reaches both. This variation changes what a player should choose without altering initial legal swaps. If a blocker actually prevents movement or matching, enumerate again because the valid set can change. Treat “underlying objective” and “blocking piece” as different states.

After the first choice, mark all matched cells from the same settled snapshot. Resolve intersections once, create any special under a published precedence rule, move surviving cells in a stable order, refill from a recorded stream and repeat until stable. Set a diagnostic limit on cascades and retain a failing seed for investigation. A limit catching an endless refill is an implementation warning. Do not silently convert an unresolved cascade into a player loss.

### Balance decisions separately from luck

Make a board ensemble with known seeds and at least three policies. One picks a legal move uniformly, one maximizes immediate objective progress and one considers an additional move under the available information. A policy given the hidden future refill has an information advantage. Label it an upper diagnostic, never the expected novice. Compare wins within the same move budget, unrecoverable starts, useful choices on the first turn, turn of first progress, reshuffles, objective distance on failure and the distribution across seeds. Keep repetitions of one seed separate from distinct generated starting boards.

A generator that rejects automatic matches can still produce a dead board. Validate at least one legal move and an objective-relevant possibility. Check disconnected chambers, one-way conveyors, inaccessible corners and restricted refill colors. A reshuffle should preserve already earned progress, resolve with a playable state and explain what moved. Settle the final legal move and its cascade before deciding whether the objective was met. Test quit and resume during a large chain.

## Make merge pressure legible

For two identical pieces becoming one next-tier piece, with no bonuses or losses, a tier-five piece requires 16 tier-one inputs. More generally tier n costs `2^(n-1)` base units. A board with a tier-three piece, a tier-two piece and two tier-one pieces stores 4 + 2 + 2 = 8 units. That is enough for one tier-four piece if all necessary merges are legal. Separate mass, occupied cells, locked space and ability to move. Sufficient mass in isolated pockets can still be unusable.

At one deterministic base input every 20 seconds, starting empty with the first input after 20 seconds, a tier-five order takes at least 320 seconds of production. This excludes placement, energy limits, refusal, competing orders and storage. If one base piece is already available at time zero, the remaining 15 arrivals take 300 seconds. A third-tier diversion for a second order costs four base units, adding 80 seconds under the first assumptions. Show the opportunity cost before a player consumes a scarce ingredient.

Test a nearly full board with no identical pair, two incompatible generators, an incoming reward and a mandatory quest item. Provide a clear recovery such as reversible storage, previewed exchange, undo before commitment or a free productive action. Protect unique quest objects. A sale of space cannot be the only escape from an ordinary legal position. A three-to-one system, multiple outputs, automatic chain bonuses and alternate recipes require a different ledger.

## Keep a reason to return

Use a visible restoration project, a short family of boards teaching one new interaction and a predictable place to resume a merge plan. Make one board interesting without the meta layer. Then compare an alternate goal on the same geometry and a new geometry with the same goal. If both play identically, another thousand levels may simply multiply cost.

For **premium**, curate a finite sequence, optional challenge solutions and reusable practice without waiting. For **F2P**, preserve a complete free path, transparent optional cosmetics or fixed content, fair retries and a clear stopping point. Inspect moves remaining, manual exits, reshuffles, blocked boards and voluntary returns together. Never engineer an unwinnable last turn or secretly change refill odds in response to payment behavior. Use [player protection](../../game-business/references/10-ethics-and-compliance.md) for any offer.

## Working references

Use [economy accounting](../references/06-economy-design.md), [difficulty](../references/04-difficulty-and-pacing.md), [testing](../references/14-playtesting.md) and [measurement](../../game-business/references/09-analytics-and-ab-testing.md). The grid, policies, recipes and thresholds are original exercises. [All genres](_index.md).

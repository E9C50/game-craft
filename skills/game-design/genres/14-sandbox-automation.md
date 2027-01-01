# Sandbox building, automation and factory games

Let a player form a theory about a system and see it work. A successful build becomes a tool for the next problem or an object of pride. Deliver a construction grammar, throughput example, debugging overlay, recovery and permission rules, and a design for both an improvised first build and an optimized one.

## Teach through visible transformation

1. Begin with a source, a transport rule, a converter and a destination close enough to inspect together. Show units entering and leaving, active recipe, work remaining, storage capacity and a specific idle reason. Allow pause or stepping when timing is hard to inspect.
2. Give the first build a useful result before asking for ratios. Then add a second output or route that competes for a shared input. Show where a queue forms and where it starves. Introduce filters, priorities or scheduling only when the player can see the problem they solve.
3. Support construction directly. Document grid, snaps, pivot, rotation, invalid placement, collision, foundation, preview, refund and undo. For freeform building also test camera access to interiors, distance scaling, selection through walls and safe deletion of a supporting part.

## Worked factory

A mine produces 90 ore per minute. One smelter turns 3 ore into 2 plates every 6 seconds. Each consumes 30 ore/min and yields 20 plates/min. Three smelters match the source for 60 plates/min. An output belt moving 45 plates/min caps sustained delivery at 45. Adding another mine increases inventory or idle time. Upgrading the belt to 60 unlocks the line only if receivers, power, routing and buffers can accept it. With shared power interruptions, measure actual uptime and the time to recover after restart.

For a loop returning by-products, trace free capacity during initialization and shutdown. Two converters can deadlock when each must deposit into a full buffer before either can consume. Consider a dedicated return lane, reserved space, explicit priority or a safe overflow outlet. Inspect the trace before adding storage. Infinite storage hides the flow problem and may create new performance costs.

## Reward mastery and protect creation

Offer additional constraints such as footprint, elegance, low waste or reliability instead of requiring only higher production. Give a reason to revisit an existing area and improve it. Preserve the first working solution through blueprint, copy or undo with clear costs. For shared worlds declare edit rights, ownership, consent to publish, rollback and protection against accidental demolition. A copied blueprint should not duplicate paid items or consume somebody else's materials without a clear rule.

Test undo after production starts, deleting occupied storage, a power blackout, a construction loop spanning a chunk boundary, maximum machine density, changed time scale, save/load under pressure and late join. Measure simulation cost separately from visible frame rate. Watch whether a player can identify the bottleneck without inspecting every machine.

**Commercial fit.** Premium supports a strong toolset, a campaign of increasing constraints and substantial expansions. F2P or shared hosting needs reliable persistence and support. Preserve access to owned creations and essential editing tools. Avoid making recovery, export or repair of an accidental change a payment trap.

## Follow buffers through startup, blockage and recovery

With the three smelters at full input, upstream output is 60 plates per minute while the belt removes 45. A 30-plate buffer initially empty fills in two minutes under the continuous approximation. After that the system needs a rule for backpressure. If machines stop on a full output, the belt can sustain only 45 plates per minute. At the stated recipe ratio, steady use of ore is then 67.5 per minute on average if all partial cycles resolve correctly. The remaining 22.5 units per minute accumulate upstream or the mine pauses. Show the blocking stage as well as the moving items.

Simulate the discrete test with all three smelters starting together. Every six seconds they produce a burst of six plates. A belt with 45-per-minute capacity averages 4.5 plates over six seconds, but a real discrete system cannot move half a plate. Choose its item interval and phase. Resolve a departure and production at the same timestamp in a declared order. Compare a staggered set starting two seconds apart. Long-run throughput can agree while required peak buffer capacity changes. Preserve that scheduling phase through save and load.

### Teach diagnosis through a single controlled edit

Offer three interventions. Increase belt capacity to 75, add a fourth smelter, or move a branch to serve a different workstation. The first removes the stated belt constraint, leaving 60 plates per minute if the destination accepts them. A fourth smelter adds no sustained output with only 90 ore per minute. A branch can improve the timely delivery of one product even when the total does not change. Ask the player to predict which indicator will change before buying. Then show the observed values and a way to undo.

Build a feedback loop where a machine needs the product that it helps create. A generator might require a starter cell that itself comes from a powered assembler. Provide an explicit starting stock, a manual bypass or a lower-power route. Remove every stored cell and test recovery from a complete interruption. A functioning factory in steady state can still be impossible to start again.

### Help creative work survive revision

Save a small blueprint with an external input, rotated output and a user-defined label. Place it beside a wall, rotate it, undo, place a second copy and reconnect it. Verify that inputs bind to intended neighbors, partial batches remain accounted for and the cost preview agrees with the final invoice. Repeat with a missing recipe revision or unavailable decorative item. Preserve an editable copy and report incompatibility before committing a destructive conversion.

Offer premium challenges with a different bottleneck, power limit or footprint while retaining a free-form space. In a shared F2P service keep ownership, basic editing, recovery and export terms clear. Compare successful independent diagnosis, time to restore flow and voluntary redesign after meeting the output goal. A player rebuilding a broken save should never be counted as an enthusiastic creator.

## Working references

Use [economy](../references/06-economy-design.md), [prototyping](../references/13-design-process-and-prototyping.md) and [architectural patterns](../../game-director/architecture/game-programming-patterns.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

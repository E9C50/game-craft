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

## Working references

Use [economy](../references/06-economy-design.md), [prototyping](../references/13-design-process-and-prototyping.md) and [architectural patterns](../../game-director/architecture/game-programming-patterns.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

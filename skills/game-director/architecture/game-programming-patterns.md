# Game programming patterns (engine-agnostic)

[Pattern chooser](#pattern-chooser) · [Pattern details](#key-rules-per-pattern) · [Warning signs](#common-architecture-smells) · [Further reading](#beyond-this-file)

Use this file when designing gameplay code structure, before looking up engine
specifics. Most engines already implement several of these patterns. Find the
engine's native version in the current official docs (see
[../engine/engine-protocol.md](../engine/engine-protocol.md)) instead of building your own.

Primary source: Nystrom, *Game Programming Patterns* (free web edition). Cite chapter
names when explaining a choice.

## Architecture stance

- **Balance three speeds:** how fast you can change the code later, how fast it runs,
  and how fast you can ship today's feature. Decoupling helps the first, optimization
  helps the second, hacks help the third. Every choice trades one against another.
- **Good architecture minimizes what you must understand to change something safely.**
  Two modules are coupled if editing one forces you to understand the other.
- **Don't build speculative abstraction.** Add flexibility when a real change demands it,
  and delete scaffolding that never paid off.
- **Prototype code must be disposable.** If it might ship, write it properly or isolate it.
- **Make the game fun first, then fast.** Lock hot paths into optimized, assumption-heavy
  code late, after profiling.
- **Data before control flow:** pick data structures first; a long `if` chain usually
  signals a missing table or type object.

## Pattern chooser

| Problem in the game | Pattern | Engine-native equivalent to look for |
|---|---|---|
| Inputs must be remappable; AI and player drive the same actors; undo/replay/network input | **Command** | Input action maps, editor undo stacks, replay recorders |
| Thousands of similar objects (trees, tiles, bullets) waste memory | **Flyweight** (shared immutable data + per-instance data) | Shared mesh/material assets, GPU instancing, tile sets |
| Achievements, audio or UI must react to gameplay without gameplay knowing about them | **Observer** | Signals, events, delegates |
| Reaction must happen later, be batched, or cross threads (audio requests, deferred events) | **Event Queue** | Deferred calls, message/job queues |
| Entity behavior depends on mode (idle, run, jump, attack); boolean flags conflict | **State machine** (enum first, state objects when states hold data; hierarchical or stack-based when needed) | Animation state machines, FSM/behavior-tree tools |
| Complex AI with many goals | Escalate from FSM to **behavior trees, utility AI or planning** | Engine AI/behavior-tree systems |
| Simulation must be stable regardless of frame rate | **Game loop** with fixed update step + variable render + interpolation | Fixed/physics tick vs. render/process tick |
| Many independent live objects | **Update method** on components | Per-node/actor tick callbacks |
| Entity classes become huge or traits must mix (renders, collides, takes input) | **Component** composition | Node/actor-component trees, ECS |
| Designers need to add monster/item types without code changes | **Type Object** (data-defined types, single inheritance with copy-down at load) | Data assets, resources, scriptable objects, data tables |
| Content records repeat the same base values | **Prototype** delegation in data ("inherits from goblin_grunt") | Prefab/template inheritance with overrides |
| Many ability or quest subclasses need a curated toolbox and shared rules | **Subclass Sandbox** (base class exposes safe helper verbs) | Ability base classes, gameplay ability systems |
| Designers or modders need safe, hot-reloadable logic | **Bytecode / scripting VM**, or visual scripting compiled to data | Built-in scripting languages, visual scripting |
| Global access to audio/log/platform services | **Service Locator** with a null-object fallback; avoid singletons | Autoloads/subsystems/DI containers |
| Frequent spawn/despawn (particles, projectiles, voices) causes hitches or GC spikes | **Object Pool** with explicit full reset and an overflow policy | Built-in pooling utilities |
| Proximity queries are O(n²) (collision, targeting, audio range) | **Spatial partition** (grid, quadtree/octree, BVH) | Physics broadphase, navigation and query APIs |
| Derived data (world transforms, layout, save deltas) recomputed too often | **Dirty flag** | Transform caching, layout invalidation |
| Profiled cache misses in hot loops | **Data locality** (contiguous arrays, packed active lists, hot/cold split) | ECS/data-oriented modules |
| Readers must never see half-updated state | **Double buffer** | Swap chains, double-buffered simulation state |

## Key rules per pattern

**Command**
- Store the minimal change needed for undo, not full snapshots.
- When a new command executes, discard any redo history beyond the current point.
- Use a no-op command instead of null bindings.

**Observer / Event Queue**
- Use observers across unrelated systems, and direct calls inside one feature (easier to debug).
- Always unsubscribe on teardown. Forgotten listeners keep dead objects alive ("lapsed listener").
- Queued events should carry snapshot data, because the sender may be gone by the time the event is handled.
- Never emit new events from inside a handler of the same queue. This creates hidden feedback cycles.
- Avoid one global "everything" event bus.

**State machines**
- Replace sets of booleans (`isJumping`, `isDucking`) with one state variable.
- Put entry and exit side effects (animation, sound) in enter/exit hooks.
- Use parallel state machines for independent concerns (movement vs. weapon). Their state count grows as n + m instead of n × m.
- Use a stack of states for interruptions that must resume (pause menu, stun).

**Game loop**
- Default to a fixed simulation step, variable rendering, and interpolation between the last two states.
- Cap catch-up steps per frame, so a slow machine does not spiral into freezing.
- On mobile and laptops, cap the frame rate to save battery and heat.

**Update method**
- Objects spawned this frame should start updating next frame.
- Remove dead objects after the update pass (tombstone and sweep), never mid-iteration.
- Keep sleeping objects out of the active list.

**Component**
- The container keeps only truly shared data (position, etc.).
- Components communicate by shared container fields (simple), direct references (fast, coupled), or messages (decoupled). Choose per pair.
- Lock the component update order.

**Type Object / data-driven design**
- All balance numbers live in data files or tables that designers edit without recompiling (see game-design's balance module).
- Resolve inheritance at load time so runtime lookups stay flat.

**Object Pool**
- Reset every field on reuse, and clear references so garbage collection works.
- Choose an overflow policy per pool: never overflow (size it for the worst case), drop the new object (particles), steal the least important one (audio voices), or grow.

**Spatial partition**
- For grids, make cells at least as large as the largest interaction radius. In 2D, check the own cell plus half the neighbors (4 of 8) so each pair is tested once.
- Use static structures (BVH) for level geometry and dynamic ones (grid, quadtree) for actors.

**Service Locator vs. Singleton**
- Prefer, in order: pass a parameter, then a base-class helper, then a root game/world context, and only then a service locator.
- Provide a null service that logs warnings, so missing services don't crash development builds.

## Common architecture smells

- A `*Manager` class for everything, or lazy-initialized globals that hitch mid-gameplay.
- Variable delta time used directly in physics, causing tunneling and non-determinism.
- Modifying a list while iterating it.
- Shared (flyweight) data mutated by one user, which corrupts it for everyone.
- Hard-coded tuning numbers in gameplay code.
- Deep inheritance trees for game entities.
- Optimizing before profiling.

## Beyond this file

Not covered here; consult current engine docs and specialized sources when needed:
full ECS internals, job systems and multithreading, behavior trees and navigation,
networking (prediction, rollback, lag compensation), streaming and hot reload,
automated testing, and save-data migration.

## Sources

- Robert Nystrom, *Game Programming Patterns* (free web edition, gameprogrammingpatterns.com): chapters on Architecture, Command, Flyweight, Observer, Prototype, Singleton, State, Double Buffer, Game Loop, Update Method, Bytecode, Subclass Sandbox, Type Object, Component, Event Queue, Service Locator, Data Locality, Dirty Flag, Object Pool, Spatial Partition.

# Platformers and ability-gated exploration

For movement-led platformers and connected exploration games, earn trust by making the intended landing visible and the control envelope predictable. Deliver a movement sheet, representative obstacle sequence, retry plan and a map of ability dependencies.

## Build the movement envelope

Separate acceleration, braking, reversal, takeoff, upward gravity, release behavior, apex, fall speed, air control and landing. Test standing, running and late inputs. Define grace after leaving an edge and the time a jump pressed just before landing remains buffered. Start from a quick test and expose these as independent parameters. Never make collision depend on decorative sprite overhang.

**Example under constant gravity.** Desired apex height is 2 world units at 0.4 s with zero vertical speed at apex. Gravity magnitude is 2h/t² = 25 units/s² and launch speed is 2h/t = 10 units/s. At constant horizontal speed 6 units/s, an equal-height flight lasts 0.8 s and travels 4.8 units. This is a continuous, point-center model. Discrete ticks, collision shape, takeoff speed, ceiling, early release and faster descent alter the usable range. A 3.2-unit practice gap leaves generous theoretical room. Verify from the intended takeoff marker to a stable landing with the real controller.

For a platform at height y relative to takeoff, solve y = v t − g t²/2 and use the descending root (v + √(v²−2gy))/g for landing. A negative discriminant means the platform is too high under the assumed model. A moving platform also contributes its own position and any inherited velocity. Measure the safe interval of starting positions instead of showing only the best run.

## Teach, vary and reconnect

1. Let players learn the jump on forgiving terrain with a visible destination and a return path. Add one fresh constraint, such as a raised landing, before adding a moving platform. Separate precision demands from camera surprises.
2. Offer optional pickups along harder lines that communicate a possible trajectory. Check whether following the reward actually leads to a valid landing. For speed routes give an expert a faster alternative while a novice can stop and inspect.
3. For a [Metroidvania](23-metroidvania.md), label each edge with ability, direction, prerequisite state and return path. Simulate reachable regions from each ability set including save reload, shortcuts and one-way falls. An early secret route is acceptable if it preserves recovery and does not destroy critical state.
4. Return through a known room after a new ability. Use a remembered obstacle to demonstrate progress. Limit backtracking that requires no new decision. Give a recognizable landmark on both sides of the gate.

## Stress cases and return

Test corner catches, adjacent tile seams, a held button across respawn, moving platform edges, low ceilings, camera reversal, a high-speed fall and the lowest supported display rate. Record approach speed and takeoff position for misses. If failures cluster before the edge, inspect sightline or anticipation. If they occur on an apparent landing, inspect collision and the actual contact frame. Offer checkpoints and optional precision routes for sustained mastery.

**Commercial fit.** Premium fits authored routes, tightly tuned controls and bounded worlds. F2P can support a recurring time-trial service with fair conditions and optional expression. Avoid charging for retries, mobility precision or a competitive route advantage.

## Working references

Use [game feel](../references/07-game-feel.md), [level design](../references/08-level-design.md) and the [beat chart](../templates/level-beat-chart.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

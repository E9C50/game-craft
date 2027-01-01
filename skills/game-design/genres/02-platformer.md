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

## Convert a maximum jump into a usable landing

Take the same gravity and speed with a destination 1.5 units above takeoff. The descending root is `(10 + sqrt(100 - 75)) / 25 = 0.6 s`. Horizontal travel at full speed is 3.6 units. The ascending crossing at 0.2 seconds and 1.2 units can collide with an overhang or the underside of a solid platform. Check whether the destination is one-way, a ledge that supports grabbing or a solid block. A valid mathematical apex alone is insufficient.

Imagine the allowed horizontal positions of the player's reference point on landing form the interval from 4.0 to 4.8 units. These endpoints already account for body size and the desired support margin. With the 3.6-unit travel above, legal launch positions are 0.4 to 1.2 units before applying takeoff constraints. If the departure platform ends at 0.9, the actual launch interval is only 0.5 units wide. At 6 units per second this is about 83 ms or five simulation intervals at 60 Hz. Discrete endpoints and the controller's exact order of operations can change the count. Compare this usable launch window with a practice jump and the player's ability to see the destination.

### Repair the right boundary

- A player presses shortly before landing and never jumps. Record requested, buffered, grounded and accepted times. A short buffer can retain intent, but must expire and be consumed once. Holding through a menu or a bounce should follow a defined policy.
- A player presses just after the edge. Test a short departure grace interval with a descending platform, a deliberate drop and a wall contact. Extra grace changes the reachable envelope. Recheck previously protected gates, upward shortcuts and moving supports.
- A player consistently misses at the same rise on low frame rate. Compare fixed-step integration, presentation, input sampling and camera lag. A larger jump can accidentally bypass an entire route when the cause is input delivery.

Build a return path that reuses the same landing with a new capability or a voluntary time challenge. Keep the ordinary completion route clear and practice available. For premium, use a hand-authored shortcut as a mastery reward. For F2P time trials, separate changed rules, movement aids and course revisions where they affect comparison. A purchased trail must not obscure the departure ledge or change collision. Monitor time from fall to regained control and the next intentional approach. A high retry count can mean eagerness, a frustrating delay or a checkpoint that leaves no alternative.

For linked regions use the [ability-route audit](23-metroidvania.md) to check the map after changing a movement allowance. A reachable jump does not establish a recoverable route.

## Working references

Use [game feel](../references/07-game-feel.md), [level design](../references/08-level-design.md) and the [beat chart](../templates/level-beat-chart.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

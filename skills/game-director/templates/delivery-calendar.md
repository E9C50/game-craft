# Turn a scope estimate into a handoff calendar

If the team asks “can two people deliver four stops next week?”, give a recommended commitment, the first missed handoff, a smaller playable option and the condition for restoring a cut. Reuse the team's real calendar when available. A capacity sum cannot promise a delivery date.

## Start with the player-facing result

**Promise** — [what the player can finish and how the team verifies it]. **Deadline and clock** — [the usable handoff time in one shared time basis]. **Evidence** — [accepted sample, actual hours, estimate range, unavailable periods and approval owner]. **Fallback** — [what still proves the promise with less content].

Separate each person's focused time from support, review, integration, external approval and uncertainty. Give a specialist's work its actual owner. If one person fills two roles, use **one** calendar. Assign tasks to other people only when the skill transfer is agreed and costed. Put acceptance and rework in the plan instead of assuming that the last asset delivery completes the build.

## A station delivery with a hidden last hour

From the game-director directory, run [schedule.py](../scripts/schedule.py) on the [two-person calendar](../examples/stations.json). Python 3.10+ and the standard library suffice.

```sh
python scripts/schedule.py examples/stations.json
```

The example gives each of two owners six five-hour shifts. The final hour of each shift is already reserved, leaving **24 usable hours each**. The art kit takes 8 hours, followed by 4–7 hours per stop. The code kit takes 12 hours. Each stop needs 2 hours of wiring that can proceed in parallel with art, plus 1 hour of acceptance only after both pieces exist. This yields the following estimates.

| Scope | Art hours | Code hours | Faster case | Slower case |
|---|---:|---:|---|---|
| Four stops | 24–36 | 24 | Final check lacks one hour | Art lacks 12 hours before handoff checks |
| Three stops | 20–29 | 21 | Finishes at 10:00 on the last day | Art lacks five hours |
| Two stops | 16–22 | 18 | Finishes at 11:00 on the preceding workday | Finishes at 12:00 on the last day |

For four stops the optimistic sum consumes both owners' full capacity. The final asset arrives at 13:00 on the last day, just as reserved work starts. One idle programming hour earlier in the schedule cannot verify an asset that has yet to arrive. Even a different station order has the same last-asset problem under these assumptions. Moving a reservation or changing the acceptance process requires actual agreement and a rerun.

Recommend **two complete stops** that show a meaningful change in the player's decision. Use the first accepted stop to update observed art hours. Keep the third as a separate option. With identical shifts and a final one-hour check, the last art handoff must occur by noon. That leaves at most 23 art hours, so the three stops together must fit in 15 hours after the kit. An average of 5 hours is a necessary bound here, not a guarantee. Recheck dependency order, review load and the remaining calendar. Do not restore a stop by silently taking time from support or accessibility review.

## Map a project onto the example

| Field | Contract |
|---|---|
| `calendars` | Map each owner ID to explicit shifts. Each row is `[start, end, reserved_hours]`. A reservation occupies the tail of that shift. Split a shift to put a meeting in the middle. Leave holidays and unavailable time out |
| `tasks` | Unique `id`, one `owner`, `hours` as [fast, slow] and `after` as a list of predecessor IDs. The optional `ready` timestamp represents external availability, even when there is no predecessor |
| `options` | Each alternative names an `id`, a `deadline` and terminal task IDs in `deliver`. All transitive dependencies are included once. Alternatives are evaluated independently. Include all promised work in a single option when it must ship together |
| Clock | Use `YYYY-MM-DDTHH:MM` in one declared clock, on :00 or :30 boundaries. Normalize zones and daylight changes before import. A slot ending at the deadline counts. A slot beginning then does not |
| IDs | Use letters or digits first, then letters, digits, dots, underscores or hyphens. Use anonymized roles for example exports. Up to 80 characters |

The reader splits work into half-hour units. It follows dependencies, giving earlier task rows priority among available choices in the topological ordering. For each task it takes the owner's earliest free slots after release and all required completions. Later tasks may fill unused early gaps. Work can pause across meals, shifts and other bookings. It assumes instantaneous handoffs with no restart penalty. Add explicit review, transfer and rework tasks where needed. Noninterruptible sessions and simultaneous multi-person meetings require a separate placement check or a reserved window on each calendar.

Read `owners_below_required_hours` as definite shortages **for this assignment and calendar**. Read `unfinished_tasks` with `blocked_by`, `earliest_after_dependencies`, `blocks` and `idle_hours` to find coordination problems. A completed timetable demonstrates a possible schedule under the assumptions. A failed list ordering alone cannot prove that no other ordering fits. Try moving a high-impact dependency ahead of unrelated work, then rerun both estimates. The two endpoints are scenarios. They carry no statistical confidence level.

Up to 64 people, 1,000 shifts per person, 200,000 combined slots, 500 tasks, 16 alternatives and a 4 MiB JSON input are supported. Shifts cannot overlap for a person. Each is at most 24 hours. Task effort ranges from 0.5 to 10,000 hours. Exit 0 means a completed forecast, even if no option fits. Exit 2 means invalid input. Inspect `scheduled_by_deadline` inside each result.

## Hand back the plan

| Option | Decision it proves | First constrained owner and time | Margin after dependency checks | Cut or reassignment | Reforecast at |
|---|---|---|---|---|---|
| | | | | | |

Record remaining work from the latest accepted version. Recalculate after the first real unit, a new outage, a revision or a change in owner. Tie the delivery to the [milestone plan](milestone-plan.md), [scope and risk](../production/scope-and-risk.md) and [acceptance checks](../protocol/acceptance.md). For a release date, check certification, localization and external cutoffs individually. Never infer a public date commitment from a forecast.

# Did players come back to play?

Start with the decision the result could change. Distinguish a fresh session, a return to the game’s meaningful action, a reward claim, a forced retry and a technical interruption. One may point toward a better ending, another toward fixing a crash. None alone proves motivation.

**Entry** — [one eligible first experience, exact population and build]. **Qualifying play** — [one observable player action chosen before analysis]. **Guardrails** — [technical failure, opt-out, pressure, ability to stop]. **Window** — [elapsed or calendar, cutoff and expected ingestion delay]. **Decision** — [smallest change and evidence needed to keep it].

## Inspect the supplied history

Use only authorized exports with opaque IDs, stable assignment and a documented session boundary. Exclude contact details, device identifiers, chat and free text. Map events in a separate working copy. Keep only the columns in the [synthetic CSV](../examples/returns.csv). Use the [local reader](../scripts/cohort_audit.py) from game-business with Python 3.10 or newer.

```sh
python scripts/cohort_audit.py examples/returns.csv --as-of 2026-01-10T12:00:00Z --lag-hours 2
python scripts/cohort_audit.py examples/returns.csv --as-of 2026-01-10T12:00:00Z --lag-hours 2 --clock utc
python scripts/cohort_audit.py examples/returns.csv --as-of 2026-01-10T14:00:00Z --lag-hours 2 --days 1 7
```

| Column | Meaning and validation |
|---|---|
| `event_id` | Globally unique stable event token. Identical payloads with this token collapse to the first receipt known by the snapshot. A conflicting payload stops the report |
| `unit` | One eligible participant, account or other prespecified unit. Use the same assignment and counting unit throughout |
| `arm` | Stable group, such as A or B. Use one constant label for a single cohort. Check assignment, exposure and exclusions separately |
| `session` | Stable within one unit. Do not mint a new session for a level retry, midnight or a background heartbeat |
| `event` | `enter` starts the initial session exactly once. `open` starts each new session once. `play` records a prespecified qualifying action. Other events are `claim`, `retry`, `crash` and `opt_out` |
| `utc` and `received_utc` | Event occurrence and first known arrival for each receipt. Use UTC with seconds, up to six fractional digits and final `Z`. Resolve clock errors before analysis |

For a ferry game, a qualifying action might be selecting and beginning a new route after viewing the alternatives. A forced restart, collecting yesterday's credit or staying on a menu does not satisfy that definition. Define `opt_out` precisely, for example declining a reminder. Never require players to accept reminders, or penalize a missed day. A player who enjoyed a finite ending can be a success without another session.

## Choose a day definition before comparing

The default is **exact elapsed day**. Given entry at time t, D1 covers `[t + 24 h, t + 48 h)` and D7 covers `[t + 168 h, t + 192 h)`. With `--clock utc`, anchor both windows to 00:00 UTC of the entry date. A D7 return does not require D1, and a D8 return cannot repair D7. A return on or after day seven, a rolling active-user count and local calendar days answer different questions.

Only events received at or before `--as-of` enter the reconstruction. The maturity cutoff is that snapshot minus `--lag-hours`. Count a unit only when the **entire** window has ended by the cutoff, even for an early positive observation. A pending unit contributes to neither numerator nor denominator. With zero mature entries the rate is null. With mature entries and no qualifying plays it is zero. A missing start, changing arm or conflicting event is a data problem. Reconcile it before drawing a conclusion.

For the primary metric a **new session must start in the window and the qualifying action must occur in that same session within the window**. A session that began earlier and crossed the boundary is reported separately as `play_from_earlier_session` when it includes play in the window. A second opening unrelated to that earlier action cannot make it qualify. This strict rule excludes work started just before the boundary. Compare a separately defined event-day measure when long sessions make that loss material. A vendor dashboard can use different time bucketing, identity rules and return definitions. See [Amplitude's distinction between exact and later returns](https://www.amplitude.com/docs/analytics/charts/retention-analysis/retention-analysis-calculation) and reconcile definitions before comparing totals.

- `opened` and `played` count units once per day. `opened_sessions` and `playing_sessions` count qualifying sessions. The main rates divide by mature units. `played_per_opened` is a conditional diagnostic with a different denominator.
- `opened_without_play` counts openers with no qualifying return. `claim_without_play` and `retry_without_play` may overlap and need not sum to that total. Crash and opt-out flags count any occurrence in the window, including carryover sessions, at most once per unit each.
- `receipts_after_snapshot` counts ignored receipt rows. `arrivals_beyond_lag` counts visible deduplicated events with a delay longer than the allowance. A lag allowance is a planning assumption. It cannot reveal events that never arrived. Compare later snapshots and inspect missing or uneven coverage before interpreting a change.

## Reproduce the eight-unit example

At noon UTC on January 10 with a two-hour allowance, each arm has four entries, three mature and one pending on both days. One event is a duplicate. One delayed receipt lies beyond the snapshot.

| Arm and day | Opened / mature | Played / mature | Additional evidence |
|---|---|---|---|
| A, D1 | 2/3 | 1/3 | Three new sessions, two with play from the same person. One other person claims and declines a reminder |
| B, D1 | 2/3 | 2/3 | Both openers play |
| A, D7 | 1/3 | 1/3 | One qualifying return |
| B, D7 | 2/3 | 0/3 | A retry ends in a crash. Another session has no qualifying action known at noon |

At 14:00 UTC a delayed event changes B's D7 play count to **1/3**. A late arrival can revise even a previously mature result. Under the UTC calendar option the opening session at 23:59 in A crosses midnight with play at 00:05. It still does not constitute a new session. Check that observation against the original rows.

Equal D1 opens mask a difference of one actual player. Three mature units in each arm provide little precision. Do not roll out B on this evidence. First reconcile the delayed stream and reproduce the retry crash. Then check whether the original session left a clear, voluntary next goal, and ask returning and non-returning participants about that transition in an authorized study. Use [the return plan](../../game-design/templates/retention-plan.md), [KPI dashboard](kpi-dashboard.md) and [experiment guide](../references/09-analytics-and-ab-testing.md) for the next decision.

The tool prints aggregate results only. Use the exact headers, in any order, with short alphanumeric IDs permitting dots, hyphens and underscores after the first character. Supply up to 500,000 rows, 1,000 arms and 32 distinct days from 1 through 3,650. Split larger inputs by complete unit histories after reconciling duplicate events. Combine eligible counts before dividing. Exit 0 indicates a computed report. Exit 2 signals missing or inconsistent inputs. No service is contacted and no assignments or player records are changed.

# Level exit and recovery analysis

**Question** — [which build, level, audience, difficulty and change]. **Data origin** — [approved export, eligibility rule, coverage and known gaps]. **Decision** — [which observation would change the plan]. Use [difficulty](../references/04-difficulty-and-pacing.md) to choose the investigation and [analytics](../../game-business/references/09-analytics-and-ab-testing.md) for a comparison plan.

## Reproduce the example

From the game-design folder with Python 3.10+ run the [local helper](../scripts/level_flow.py) on the [synthetic trace](../examples/level-flow.csv).

```sh
python scripts/level_flow.py examples/level-flow.csv --as-of 2026-01-03T00:00:00Z --hours 24
```

The example has five entrants. In arm A one of two players clears on time, after a failure. The repeated clear counts once. A second player clears after 26 hours. In B one of two mature players clears without a recorded cue and one crashes. The fifth player has only eight hours of follow-up and is pending. Both arms therefore show 50% completion. These few invented observations test accounting. Investigate missing cues and crashes before interpreting a difference or making a difficulty change.

## Input contract

Work on a copy. Use only an authorized, minimized export for **one level, build and eligibility rule**. No names, contact details, payment identifiers or raw device identifiers. Supply exactly the five UTF-8 CSV headers below in any order. The helper runs offline and emits aggregate JSON. Mask small groups before sharing externally.

| Field | Meaning |
|---|---|
| event_id | Stable unique ID for each event. Replayed copies of the same record collapse. Conflicting IDs stop the run |
| unit | Pseudonymous eligible unit. One initial playable entry per unit. Treat resumes and retries as new starts within the same entry |
| arm | One stable group per unit. For a descriptive single group use all. IDs and group labels begin with an ASCII letter or digit and can contain letters, digits, dots, underscores and hyphens, up to 80 characters |
| event | Exactly one initial `enter`, then zero or more `start` events. Within each attempt allow `cue`, followed by one of `fail`, `exit`, `crash` or `clear`. The first clear ends analysis of this level for the unit |
| utc | UTC event time like `2026-01-01T10:03:15.250Z`. Up to six fractional digits. File order resolves equal timestamps. Keep the original sequence when times tie |

Use stable assignment at playable entry. If assignment predates entry, this file omits assigned non-entrants and cannot support the primary intention-to-treat estimate. Use the complete assignment table for that analysis. This tool does not infer inclusion from telemetry consent or apply a causal correction.

## Interpret the result

- `entered` includes entries through the snapshot. The eligible outcome interval includes entry and excludes the instant exactly `--hours` later. Only units whose entire interval ends by the snapshot minus `--lag-hours` count as mature. A known ingestion delay needs an explicit allowance. Both options are whole hours, defaulting to 24 and 0. The maximum for either is 87,600.
- `first_clear_per_starter` uses unique starters. `retry_per_first_failure` counts a later attempt only after an explicit first defeat. `completion_per_mature_entry` includes mature entrants who never started. Undefined rates are null. Rates are fractions. A missing clear means no recorded completion, never proof of intent.
- `attempts` counts starts through the first clear. `incomplete_attempts` counts attempts left open by another start or the window end. `first_unresolved` counts missing first outcomes among starters. `crashed` and `saw_cue` count distinct mature units before or at completion. `clear_without_cue` flags a completion with no cue anywhere in the measured path. A cue is an optional diagnostic, not an eligibility gate.
- A pending window contributes no outcome. Later entries, duplicate rows and pending counts are reported separately. Validate feed completeness and clocks independently. A legitimate outcome without a start requires fixing the mapping or instrumentation before a rerun.

| Observation with denominator | Rival explanation | Proposed change | What stays fixed | Retest and stop condition |
|---|---|---|---|---|
| [first break] | [alternative] | [single reversible edit] | [baseline] | [primary outcome and harm check] |

Attach the revised [beat chart](level-beat-chart.md), [playtest script](playtest-script.md) or [measurement plan](../../game-business/templates/kpi-dashboard.md) only when it answers the actual question.

# Analytics and A/B testing for a decision

Start with the decision and the smallest amount of information needed to make it. Deliver a measurement contract, an event dictionary, a data-quality check, a comparison plan, a decision rule and a rollback condition. For a small audience, prioritize direct observation and reversible changes when a credible quantitative test would take too long.

## From a complaint to a measurable outcome

**Complaint.** Players quit at the sluice. **Decision.** Should the project replace a prompt with an earlier, directional cue? **Mechanism.** A clearer direction helps players move before the wave. **Rival causes.** Late input acceptance, long reload, technical failure, or the end of available content. Instrument the few events that distinguish these stories, then watch an actual attempt if possible.

| Event and unique occurrence | Trigger | Minimum useful properties | Quality check |
|---|---|---|---|
| experiment_assigned | Eligible unit allocated, before the changed experience | Experiment and version, assigned arm, unit key, assignment time | Exactly one stable arm per unit and version |
| level_entered | Playable control granted, including a distinct entry ID | Level, build, entry ID, difficulty, first or resume | Separate a load failure from playable entry |
| warning_shown | First visible warning for an attempt | Attempt ID, cue variant, monotonic time offset | A queued event is distinct from a rendered cue |
| response_accepted | Simulation accepts a relevant response | Attempt ID, action category, offset on the same clock | A failed input can be diagnosed in a separate approved local trace |
| attempt_ended | Clear, defeat, exit or known technical error | Attempt ID, end category, duration | One terminal result. Missing end is unresolved, never silently counted as defeat |
| checkpoint_resumed | Control restored after retry or a later session | Previous attempt, new attempt, elapsed interval | An app reopen alone does not count as resumed play |

Use a common envelope only where necessary: event identifier, schema version, consent-compatible pseudonymous unit, build, event time in UTC and receipt time. Keep a precise local monotonic clock for timing differences. Do not subtract clocks from different devices without a synchronization model. Minimize linkability, do not log full chat, payment details or raw personal information, and state access, retention, lawful basis and deletion handling. Provide an offline QA alternative. See [ethics](10-ethics-and-compliance.md) before collecting anything.

## Define the metric before querying

Write the **unit, eligibility, numerator, denominator, clock, horizon, exclusions and missing-data policy**. For example, among unique eligible first-time players assigned at playable level entry, count whether each clears at least once in the following 24 hours. Keep the assignment denominator for the primary intention-to-treat comparison, including assigned players who never reach the warning. Report exposure and its failure separately. A secondary comparison among only those exposed may be biased if the change affects exposure.

- Use nested ordered steps for a funnel. A player must meet the preceding condition within the same allowed sequence. If visits can start mid-level, decide in advance whether they belong in a separate resumed path. State if multiple attempts can contribute to the same person's completion.
- For exact-day retention use a declared day boundary or elapsed interval such as [24 h,48 h). For week-one completion use a defined seven-day period. Include only cohorts whose full horizon has elapsed plus a known ingestion delay. A partial day is pending, not a zero.
- Use a left join from eligible units to outcomes. Deduplicate logical events before joining and aggregate to one row per assignment. A many-to-many join between every attempt and every purchase inflates both. Reconcile purchase and reversal counts to the authorized ledger separately.
- Report sample counts and definitions beside percentages. Segment by build, device and prior experience when planned. Avoid interpreting post-treatment states, such as having paid during a test, as if they were independent baseline groups.

### Reconciliation trace with synthetic data

Reproduce the counts with the [synthetic CSV](../../game-design/examples/level-flow.csv) and [analysis procedure](../../game-design/templates/level-flow.md). This example begins assignment at playable entry. For earlier assignment the primary denominator needs a separate complete assignment log.

| Unit | Arm | Sequence in the observation window | Contribution |
|---|---|---|---|
| P1 | A | Enter, defeat, retry, clear, duplicate copy of same clear | One eligible, one completion |
| P2 | A | Enter, leave, clear after 26 hours | One eligible, zero timely completions |
| P3 | B | Enter, no warning recorded, valid clear at 6 hours | One eligible, one completion, investigate cue logging |
| P4 | B | Enter, known crash, no later clear | One eligible, zero completions, one crash |
| P5 | B | Entered 8 hours before snapshot | Pending, exclude from the mature comparison until follow-up finishes |

The mature groups are both 1/2. Removing the crash from B or the missing cue from B would reverse the result in different directions. With a broken outcome feed, even a left join can turn missing data into false failures. Check event delivery independently, report a sensitivity range or pause interpretation until repaired. Such a tiny table is an instrumentation test only.

## Design a credible comparison

1. **Intervention and minimum useful effect.** Define A, B, why a change should help, the smallest difference worth acting on, one primary metric and guardrails such as crash rate, accessibility, refunds and downstream learning. Set explicit stop conditions for harm. Avoid exposing anyone to a knowingly deceptive or unsafe variant.
2. **Assignment unit.** Assign concurrently and persistently before the relevant choice. Balance important baseline factors if necessary. For a shared market, guild or match, one person's treatment can affect controls. Randomize independent groups or use a suitable cluster design with cluster-aware analysis. Repeated attempts by one person are not independent users.
3. **Plan counts and calendar.** Specify baseline, detectable difference, significance level, power, allocation, follow-up and maximum recruitment time. Use comparable prior data. Cover relevant weekday, time-zone and event cycles. A sample target reached in one promotional burst can be unrepresentative. If the deadline arrives before the plan is met, report uncertainty rather than declare a winner.
4. **Verify instrumentation.** Test balanced mock assignments and an A/A run where feasible. Exercise offline retries, late arrival, reinstall, version change, opt-out, a duplicated transaction and two competing terminal outcomes. Compare assignment counts with the planned allocation using an appropriate sample-ratio test. Investigate an implausible imbalance, exposure drops, unequal missingness or schema drift before interpreting effects. Do not discard inconvenient units to force a split.
5. **Respect the stopping rule.** Fixed-horizon tests require the planned sample and mature windows before a benefit decision. Monitoring harm is appropriate throughout. For repeated benefit looks, use a preplanned sequential design and adjusted inference. Label unplanned subgroup findings exploratory, manage multiple comparisons and retest a new hypothesis on fresh data.
6. **Report magnitude, uncertainty and cost.** Show raw counts, absolute percentage-point difference, relative change where defined, interval and guardrails. Interpret them against the business decision. A result consistent with both harm and benefit is inconclusive. An interval containing zero does not prove equivalence. An observed increase does not justify rollout if the player experience is worse.

## Reproducible numbers

Run the [decision calculator](../scripts/decision_math.py) from the game-business directory with Python 3.10+. It uses only the standard library and never contacts a platform.

```sh
python scripts/decision_math.py plan 0.40 0.45 --power 0.8
python scripts/decision_math.py compare 640 1600 720 1600
```

**Plan.** For two independent equally allocated proportions, a fixed horizon, two-sided α = 0.05, baseline a, alternative b and m = (a+b)/2, approximate each group size by rounding up the square of [z(0.975) √(2m(1−m)) + z(power) √(a(1−a)+b(1−b))] / |b−a|. z is the standard normal quantile. The example gives about 1,534 per group before loss. Power is the probability of detecting the assumed effect under this design. A minimum detectable effect is a planning input, not automatically the minimum acceptable benefit. Do not apply this formula to dependent samples, rare outcomes with sparse expected counts, repeated looks or revenue averages.

**Interpret.** In an illustrative completed test at 1,600 per group, 640/1,600 versus 720/1,600 means 40% versus 45%, +5 percentage points, +12.5% relative. The approximate two-sided 95% Newcombe interval for B−A is +1.57 to +8.41 points. If a decision requires evidence of at least +3 points, the lower endpoint does not clear it. Examine predeclared guardrails before recommending a staged rollout. The helper combines Wilson score limits for independent groups, flags small cells, and returns an undefined relative lift as null when baseline is zero. It cannot certify randomization, missingness or practical value.

For money use net contribution over a fixed horizon per assigned unit, including zero payers. Keep refunds, fees and variable cost aligned. Heavy tails need an appropriate distributional method, such as resampling independent assignment units with a prespecified procedure when justified. Report concentration and sensitivity. Do not trim rare spenders after seeing results to recover significance.

## Delivery and failure modes

Use the [dashboard](../templates/kpi-dashboard.md) and [KPI definitions](05-kpis-and-metrics.md). Include a data owner, metric version, last complete cohort, guardrail status, uncertainty, exposure problems, known exclusions, next decision date and rollback plan. A release comparison without random assignment is descriptive unless a credible causal design and assumptions justify more. For low traffic choose a [playtest](../../game-design/references/14-playtesting.md) that distinguishes mechanisms without overstating prevalence.

## Sources

Seif El-Nasr, Drachen and Canossa, eds., *Game Analytics*, chs. 4–5, 10, 16 and 30. Drachen, Mirza-Babaei and Nacke, eds., *Games User Research*, chs. 7, 19–20 and 22. Seufert, *Freemium Economics*, chs. 3–4 and 8. Croll and Yoskovitz, *Lean Analytics*, chs. 2 and 6. Additional methods: Newcombe, [interval estimation for independent proportions](https://pubmed.ncbi.nlm.nih.gov/9595617/), method 10, and Fabijan et al., [sample ratio mismatch](https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/). Values and event examples are synthetic.

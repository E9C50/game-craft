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

## Build an event taxonomy around decisions

Distinguish **player behavior**, **technical performance** and **production process**. They can explain the same symptom through different paths. A level may lose players because a cue is misunderstood, because a device presents it too late, or because the wrong variant was delivered. Keep the three sources linkable by the minimum necessary build, level and configuration information. Do not join identifiable production or support data into routine player records without a defined need and authorization.

| Family | Decision it supports | Useful occurrence | Common counting error |
|---|---|---|---|
| Entry and lifecycle | Can people start or resume? | Granted control after loading, restore after interruption | Counting launch, focus changes and reconnects as new play |
| Opportunity and exposure | Could the player make this choice? | Reachable interaction with a rendered cue | Counting an asset queued off-screen as seen |
| Intent and resolution | Did the game accept an attempted response? | An action request paired with the authoritative decision | Counting repeated input polling as repeated choices |
| Progression and outcome | Where does completion or recovery fail? | Objective completion, retry, checkpoint restoration or explicit exit | Treating missing terminal events as known abandonment |
| Economy | Is a resource becoming scarce or inflated? | Source, sink, transfer, reversal and balance snapshot | Treating a transfer as fresh supply on both sides |
| Commerce and service | Was promised value delivered? | Order state, confirmed grant, restoration and reversal in an authorized test ledger | Using button presses as sales or summing notifications more than once |
| Social | Can a party form, play and end safely? | Invitation outcome, party start, safe departure and optional help | Treating repeated interactions in one party as independent people |
| Technical | Which path stalls or fails? | Aggregated frame timing, load result, crash category, graphics tier | Mixing incompatible clocks and averaging rates with unequal exposure |
| Production | Did the intended revision reach the audience? | Content revision accepted, package verified, eligibility configured | Labeling all traffic with the newest build irrespective of actual exposure |

Create a dictionary entry before collecting data. For each event, write **what happened**, **when the record is emitted**, **which occurrence it represents**, **which fields are required**, **valid units and categories**, **example and counterexample**, **owner**, **purpose**, **retention**, and **what decision would be impossible without it**. If the last answer is vague, leave the event out. Names should describe an observed state transition. Avoid labels like “player_confused” inferred from ten seconds of silence. Record the eligible interval and observable action if needed, then test explanations through research.

### Validate a measurement before evaluating a feature

1. Make a synthetic sequence with a first attempt, retry, cleared objective, duplicate delivery, out-of-order receipt, late success, interrupted session and an unfinished observation window. Predict totals on paper. Compare source events, ingested records, normalized events and final report.
2. Check field types and units at the point of creation. A duration in seconds labeled as milliseconds can turn a short retry into apparent abandonment. Use a schema version when a category changes meaning and decide how old clients will be handled.
3. Verify the identity of the counted unit. One account can use several devices, one device can be shared and one party contains several players. State exactly what the available key represents. Do not silently infer a person from a device or reconnect unrelated records.
4. Check event delay and missingness by branch, device and exposure arm. Excluding the slowest devices because their sessions arrive late may hide the reason for the change. Publish incomplete rows separately until the stated cutoff.
5. Reconcile economic changes independently. For an inventory, opening plus legitimate additions minus removals plus net transfers and explicit corrections should equal closing in the chosen units. If it does not, separate measurement loss from an actual incorrect grant before recommending a price change.
6. Rehearse refusal and withdrawal. Confirm that a player who declines optional collection can still use the promised core path. Use minimized local or synthetic fixtures for checks that do not need personal records.

## Read a spatial heatmap as a rate with a denominator

A cluster of defeats can indicate a dangerous area, a popular area, a forced spawn, a long stationary action or a logging bias. Begin with a map of **opportunities** and a map of **outcomes**. Preserve the level revision, floor, mode, side, time slice and player state. Include a coordinate origin, axis directions, scale, floor rule and a transform for any rotated or mirrored layout. Test with known start, middle and end positions before interpreting density.

For a rectangular grid of 4 m cells, origin at (−8, −4) m and positive x and z axes, a sample at (3, 5) maps to column `floor((3+8)/4) = 2` and row `floor((5+4)/4) = 2`. Specify half-open cell boundaries so a sample exactly on an edge appears once. Use floor for negative coordinates after translation. If the display image has y downward while world z points up on the diagram, invert the mapped row consistently. A staircase can link floors. Put it in a documented connector layer or split the trajectory at the transition.

| Area | Distinct eligible visitors | Visitors defeated at least once here | Affected visitor share | Active visitor-minutes | Total defeats |
|---|---:|---:|---:|---:|---:|
| Main bridge | 240 | 24 | 10% | 180 | 36 |
| Upper gate | 40 | 12 | 30% | 30 | 15 |
| Optional recess | 4 | 2 | 50% | 12 | 2 |

The bridge has the largest count. The upper gate has a higher affected fraction and 0.5 defeats per active minute compared with 0.2 on the bridge. The recess has a high visitor fraction on very little evidence. Repeated visitors, skill selection and different objectives matter. Inspect the gate's approach, a comparable safe path and a trajectory with a successful recovery. A high optional challenge rate may be intentional. A modest rate in a compulsory tutorial can deserve greater attention.

- Normalize occupancy by time represented by each sample. A client reporting twice as frequently should not look twice as crowded. Clip long disconnected gaps rather than attributing all missing time to the last position.
- Derive movement from ordered transitions. A heatmap cannot show whether visitors backtrack because a door is unclear or return voluntarily after finding a key. Compare first visit, post-activation, retry and exit directions.
- Compare counts on the same scale, resolution and map version. If a smoothing kernel blurs across a wall, inspect raw cells and reachable paths. Separate floors before smoothing. Show low-support areas as uncertain and avoid exposing tiny identifiable groups.
- Match visual, technical and behavioral evidence. A death cluster appearing after a content revision may line up with an occluded warning, a frame spike or a new spawn. Reproduce the route and distinguish the first cause before changing encounter strength.

## Use a churn model only when an action is worth evaluating

Define an operational label observable within a fixed horizon. For an illustrative first-week study, take players who entered on day zero, calculate features from days zero through six, and label no qualifying return on days seven through twenty. A player whose day twenty has not ended plus the ingestion allowance is still pending. This measures a fourteen-day absence after a chosen observation window. It does not establish permanent departure, dissatisfaction or willingness to receive a message.

Start with a simple baseline. Compare the last active day, count of distinct active days, a failed recovery and a known content ending against a transparent reference such as the overall rate in a previous mature cohort. Use only values available at prediction time. A future support outcome, final lifetime spend or total sessions observed after the cutoff leaks the answer. Keep the same person or party out of both training and evaluation when independence matters. Validate on a later untouched build or period to expose drift. If a label changes with a content release, revisit the target before retraining.

For 1,000 synthetic eligible players suppose 200 meet the absence definition. A rule flags 150, of whom 90 actually meet it. Precision is 90/150 = 60%, recall is 90/200 = 45%, and 60 flagged people would have returned under the recorded conditions. The base rate is 20%. A trivial prediction of return for everyone is 80% accurate here despite finding no absences. Examine calibration as well. If 100 comparable cases receive an estimated absence probability near 0.7, the observed fraction across future comparable cases should be assessed against that prediction with its uncertainty.

Prediction does not establish who benefits from an intervention. A person may be happily finished. A struggling group could need a repaired checkpoint or clearer resume summary available to everyone. Compare a helpful intervention against an appropriate control among eligible users if there is a defensible reason, proper authorization and enough independent units. Track successful recovery, unwanted prompts, opt-outs, accessibility and longer-term effects. Avoid withholding ordinary fixes, targeting distress with purchases or treating inferred vulnerability as a revenue lever.

### Choose between rapid iteration and an experiment

Use [RITE and observation](../../game-design/references/14-playtesting.md) to isolate an unclear control while variants are still changing. Use a stable randomized comparison when the underlying mechanism works and a practically important effect remains uncertain. Decide in advance which unit receives the change, which event establishes eligibility, when outcomes mature, what harm warrants stopping and how repeated looks will be handled. A rerun after every favorable slice is another opportunity for a false claim.

Example decision. In a stable build, players see the directional cue but cannot use the dodge during recovery. A change to the input rule could affect every later encounter. First replay the exact timing. Verify the neighboring actions, accessibility modes and last safe instant. Only then compare learning or later completion where uncertainty remains. A successful machine test establishes functional correctness under the fixture. The trial still needs real exposure and mature outcomes to support a product claim.

Deliver an annotated event dictionary, one reconciled trace, a table with raw counts and uncertainty, a short list of competing causes and the next intervention. Include a decision to collect nothing more when existing observations already identify a deterministic repair.

## Compare two snapshots before calling a retention effect

The [eight-unit return exercise](../templates/cohort-return.md#reproduce-the-eight-unit-example) contains a late receipt that changes a mature D7 result. Reconcile the event and receipt clocks. Report observed delay tails by arm, ages of eligible cohorts, missing assignments and sensitivity to the cutoff. Separate endpoint stability from treatment effect. An apparent difference can vanish when delayed records arrive. A valid instrumentation correction still needs a prespecified analysis plan and adequate evidence.

## Sources

Seif El-Nasr, Drachen and Canossa, eds., *Game Analytics*, chs. 4–5, 10, 16 and 30. Drachen, Mirza-Babaei and Nacke, eds., *Games User Research*, chs. 7, 19–20 and 22. Seufert, *Freemium Economics*, chs. 3–4 and 8. Croll and Yoskovitz, *Lean Analytics*, chs. 2 and 6. Additional methods: Newcombe, [interval estimation for independent proportions](https://pubmed.ncbi.nlm.nih.gov/9595617/), method 10, and Fabijan et al., [sample ratio mismatch](https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/). Values and event examples are synthetic.

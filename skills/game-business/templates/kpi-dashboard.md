# Decision dashboard · [build, market and period]

**Question** — [which decision changes at the next review]. **Data through** — [UTC timestamp, known lag and latest fully observed cohort]. **Action owner** — [role and review date].

| Metric and direction | Eligible unit and entry | Numerator / denominator | Window, timezone and deduplication | Baseline, target and uncertainty | Action or guardrail |
|---|---|---|---|---|---|
| Primary player outcome | | | | | |
| Technical stability | | | | | |
| Fairness, regret, refund or opt-out | | | | | |
| Net commercial outcome, if relevant | | | | | |

## Dictionary and quality

| Event and schema version | Exactly when it fires | Minimum fields and units | Duplicate, offline and missing handling | Purpose, access, retention and deletion |
|---|---|---|---|---|
| | | | | |

Show a raw sequence and its counted result. Test repeated events, no outcome, late events, new versions and a refund. Reconcile assignment → exposure → outcome, then ledger versus reported revenue. Distinguish no data, zero and incomplete follow-up. State how many were excluded and why.

For exact-day return, use the [cohort worksheet](cohort-return.md) and record the qualifying activity, entry clock, late-receipt cutoff and both mature and pending counts. Reconcile session counts to distinct units before using rates.

## Comparison

| Arm or cohort | Eligible and mature | Actual exposure | Positive outcomes | Rate with interval | Guardrail | Data issue |
|---|---:|---:|---:|---:|---|---|
| A | | | | | | |
| B | | | | | | |

State assignment, population, planned sample, duration, minimum useful effect, planned subgroup analyses and stopping rule before reading outcomes. Report differences in percentage points and relative change where defined. A descriptive trend is not sufficient evidence of cause. Use [analytics and experiments](../references/09-analytics-and-ab-testing.md) and the [optional calculator](../scripts/decision_math.py) for independent binary outcomes only.

**Recommendation** — [hold, revise, verify instrumentation or prepare an authorized staged rollout]. Include effect size, strongest rival explanation, risk threshold, rollback and next evidence needed.

---
name: game-business
description: >-
  Decide between premium and free-to-play game models, evaluate pricing, offers,
  live operations, voluntary demo replay, D1 and D7 cohort retention from CSV, late events and experiments, or prepare a Steam or
  mobile launch. Use for unit economics, player protection, game marketing,
  community plans and store policy checks.
---

# Game Business

Start with the game's promise, audience, territory, budget and the decision the evidence can change. Give one recommendation with a reason and an alternative if the key assumption fails. Historical practices and placeholder numbers are not current market facts.

## Pick a mode

| Mode | Trigger | Workflow |
|---|---|---|
| **Model** | "Premium or F2P?", new game | Use [references/01-business-model-selection.md](references/01-business-model-selection.md); deliver a memo ([template](templates/business-model-memo.md)) |
| **Price** | "How much should it cost?" | Comparable analysis + positioning ([references/02-premium-games.md](references/02-premium-games.md), [template](templates/pricing-analysis.md)) |
| **Monetize** | "Design the F2P economy/store" | [references/03-f2p-monetization-design.md](references/03-f2p-monetization-design.md) → monetization map ([template](templates/monetization-map.md)) → ethics gate |
| **Operate** | Events, seasons, updates | [references/04-live-ops.md](references/04-live-ops.md) |
| **Demo** | Did players choose to use the new ability or play again? | [Local observation sheet](templates/demo-observation.md) and [window summary](scripts/demo_return.py). Separate practice, retries, deliberate replay and unanswered opportunities. |
| **Return** | “Did they come back to play or just collect?” | [Exact-day return](templates/cohort-return.md) and [cohort_audit.py](scripts/cohort_audit.py). Separate new sessions and qualifying actions, unfinished windows, late receipts and crash or opt-out signals. |
| **Measure** | KPIs, dashboards, experiments | [references/05-kpis-and-metrics.md](references/05-kpis-and-metrics.md), [references/09-analytics-and-ab-testing.md](references/09-analytics-and-ab-testing.md) |
| **Protect** | Paid chance, refunds, subscriptions, children, privacy, pressure or compliance | [Player protection](references/10-ethics-and-compliance.md) and [review](checklists/monetization-ethics.md) → risks, safer revision and retest |
| **Launch** | Store page, wishlists, release plan | [references/06-steam-launch.md](references/06-steam-launch.md) or [references/07-mobile-launch.md](references/07-mobile-launch.md), [references/08-marketing-and-community.md](references/08-marketing-and-community.md) |

## Knowledge modules

| # | Module |
|---|---|
| 01 | [Business model selection](references/01-business-model-selection.md) |
| 02 | [Premium games: pricing, DLC, discounts, reviews](references/02-premium-games.md) |
| 03 | [F2P monetization design](references/03-f2p-monetization-design.md) |
| 04 | [Live ops](references/04-live-ops.md) |
| 05 | [KPIs and metrics](references/05-kpis-and-metrics.md) |
| 06 | [Steam launch](references/06-steam-launch.md) |
| 07 | [Mobile launch](references/07-mobile-launch.md) |
| 08 | [Marketing and community](references/08-marketing-and-community.md) |
| 09 | [Analytics and A/B testing](references/09-analytics-and-ab-testing.md) |
| 10 | [Ethics and compliance](references/10-ethics-and-compliance.md) |

## Deliver and verify

- Use the [dashboard](templates/kpi-dashboard.md) for definitions and cohort checks. The optional [decision calculator](scripts/decision_math.py) covers [break-even orders](templates/pricing-analysis.md) and [independent binary experiments](references/09-analytics-and-ab-testing.md). Report the input assumptions, absolute effects, uncertainty and exclusions.
- For a launch, use the [launch plan](templates/launch-plan.md) and [readiness checks](checklists/launch-readiness.md). Verify current platform rules, costs, calendars and local obligations with the relevant official sources. State the date, territory and program. Where access is missing, identify what remains unverified.
- Apply the [ethics checklist](checklists/monetization-ethics.md) to pricing, monetization and retention. Avoid deceptive choices, hidden costs, pressure on vulnerable players and targeting minors. Replace a harmful flow with a fair, concrete alternative. Separate the studio's design commitments from legal requirements.
- Check [design](../game-design/SKILL.md) and [production capacity](../game-director/production/scope-and-risk.md) before recommending an ongoing service. Treat an operating plan as a draft until authorized. Never infer permission to publish, spend, message anyone or launch a live experiment from a request for advice.

Read only the relevant files. Answer in the user’s language. Lead with what the user can inspect, explain technical terms on first use and state any consequential assumption or unverified result. [Sources and coverage](SOURCES.md).

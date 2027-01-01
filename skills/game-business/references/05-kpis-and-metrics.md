# KPIs and Metrics

[Frameworks](#frameworks) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Estimates](#numbers-and-rules-of-thumb) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

This module helps the agent pick, define, calculate and explain the numbers that show whether a game is working as a business, for both premium (buy once) and free-to-play (F2P) games. Use it to: choose the one metric that matters for the current stage; write metric definitions the whole team shares; work out retention, engagement, monetization, LTV, acquisition cost, payback and virality with correct formulas; read premium store metrics (wishlists, units, refunds, reviews, net revenue); and tell a non-expert boss what the numbers mean and what to do next. For telemetry, dashboards, funnels and experiment design, see [09-analytics-and-ab-testing.md](09-analytics-and-ab-testing.md). For a ready-to-fill dashboard, use [../templates/kpi-dashboard.md](../templates/kpi-dashboard.md).

> **Numbers in this module are invented for illustration.** Never present them, or any figure from the 2013–2017 source books, as current market benchmarks. See "Benchmarks policy" below.

## Key ideas

1. **Choose a success event that fits the game.** Sustained return matters for an ongoing service. A finite story may succeed through completion, satisfaction and recommendation. Check the promise before scaling acquisition.
2. **Lock definitions before launch.** Write down exactly what counts as "active", where the day boundary falls, and what "churned" means. If a definition changes later, the history is broken (Seufert ch.2, ch.4).
3. **Use cohorts, not blended totals.** Group players by install (or purchase) date. Blended averages mix old and new players and can hide a product that is getting better or worse (Croll & Yoskovitz ch.2; Seufert ch.4).
4. **Check the spending distribution.** Report median, spread and concentration alongside the mean. Inspect outliers for measurement errors, refunds and possible harm. Document exclusions in advance and report sensitivity to a few large contributors.
5. **Pick measures that can change a decision.** Include a baseline, an owner and a guardrail. Some critical counts, such as lost saves, matter even without a ratio.
6. **Focus on a stage-appropriate metric.** Collect the minimum data needed for the decision and its guardrails. Agree on the action and threshold in advance (Croll & Yoskovitz ch.6).
7. **Separate receipts and contribution.** Reconcile discounts, taxes, refunds, store charges and partner terms in settlement order. For acquisition decisions deduct the relevant variable costs once. Check current store terms and define what is included in each figure.
8. **LTV > CAC is a rule for buying users, not proof of profit.** It ignores the cash-flow lag, salaries, overhead and development cost (Seufert ch.5).
9. **Compare LTV and CAC by acquisition source.** A cheap channel can bring players who never pay. Cutting channels on blended LTV destroys value (Luton ch.5; Seif El-Nasr ch.30).
10. **Metrics measure the loops you already have. They don't invent better ones.** Use data to validate and tune, and use design vision for big changes. Avoid optimizing yourself into a local maximum (Croll & Yoskovitz ch.4; Seif El-Nasr ch.5, ch.30).

## Frameworks

### Minimum Viable Metrics (MVM): four pillars (Seufert ch.4)
| Pillar | Core metrics | Why |
|---|---|---|
| Retention (primary) | D1/D7/D28 cohort retention, churn | Best stand-in for whether players enjoy the core game |
| Monetization | Conversion, ARPDAU, ARPPU, revenue by SKU, first-purchase SKU share | Shows whether paid value is landing |
| Engagement | Sessions per DAU, session length (mean + median), onboarding funnel, NPS | Shows the shape of play and where friction is |
| Virality | k-factor (local and global), invites, shares | Shows how much free growth you get |

- **Apply:** instrument only relevant measures with a clear purpose, appropriate consent, minimization, retention window and validation. A local prototype may need only direct observation.
- **Fails when:** a team watches just one pillar, for example pushing monetization while retention quietly slides.

### Good-metric test and five contrasts (Croll & Yoskovitz ch.2)
- A good metric is **comparative** (over time or between cohorts), **understandable**, a **ratio or rate**, and **behavior-changing**.
- Track metrics in tension as **pairs**: conversion with time-to-first-purchase; k-factor with viral cycle time; ARPDAU with D7 retention.
- Separate qualitative from quantitative evidence, exploratory from confirmatory questions, leading from lagging measures, and association from a supported causal claim. Document assumptions and alternative explanations.
- **Fails when:** incentives reward gaming the number (Goodhart's law). Example: begging for 5-star reviews.

### Stage-gated OMTM (Croll & Yoskovitz ch.6, ch.14, ch.20, adapted for games)
Stages run **Empathy → Stickiness → Virality → Revenue → Scale**. Don't move on until the current gate passes. Exception: multiplayer games need a seeded critical mass before stickiness can be tested (Croll & Yoskovitz ch.16).

| Stage | F2P OMTM candidates | Premium OMTM candidates | Typical gate question |
|---|---|---|---|
| Concept (Empathy) | Concept ad CTR across name/icon/art variants (Luton ch.4–5) | Store-page or announcement wishlist-add rate *(industry practice)* | Does the pitch attract the intended player? |
| Prototype / vertical slice | Playtest session-1 completion; share of testers "very disappointed" if the game vanished (Ellis test, Croll & Yoskovitz ch.5) | Same, plus playtest completion of the slice | Is the core loop fun to the target player? |
| Soft launch / demo / Early Access (Stickiness) | D1 → D7 retention, onboarding funnel completion | Demo median playtime, demo-to-wishlist rate *(industry practice)* | Do players come back without being pushed? |
| Virality | k-factor, share rate, rating volume | Review count and score, creator coverage conversion | Do players bring other players? |
| Revenue | Conversion, ARPDAU, net LTV by segment | Wishlist conversion, units, refund rate, net revenue | Does paid value land fairly? |
| Scale | Source-level LTV:CAC, payback day | Tail revenue per month, discount lift, catalog spillover | Can we spend to grow profitably? |
| Live ops | Event participation, returning-player rate, ARPDAU by segment | DLC attach rate, update-driven re-engagement | Does content keep the base healthy? |

**Squeeze toy:** pushing one metric up makes the next bottleneck stick out. When gains flatten (the asymptote), treat the plateau as your own baseline and rotate the OMTM (Croll & Yoskovitz ch.6, ch.28).

### Supporting models
- **AARRR funnel** (Acquisition → Activation → Retention → Revenue → Referral): a quick map to show the boss where the leak is (Croll & Yoskovitz ch.5).
- **Three engines of growth:** sticky (retention), viral (k-factor plus cycle time), paid (LTV > CAC plus payback). Tune one engine at a time, starting with sticky (Croll & Yoskovitz ch.5).
- **Leading-indicator chain:** session frequency → retention → revenue (Pincus in Luton App. C). Look for an early behavior that predicts long-term value (an "inflection metric"), then point onboarding at it. Re-check it as cohorts mature (Seufert ch.3; Croll & Yoskovitz ch.17).
- **Metric classes:** *user* metrics (customer, community, gameplay), *performance* metrics (frame rate, crashes, load time), and *process* metrics (production throughput). Business KPIs alone starve design of information, and gameplay metrics alone ignore whether the game can pay for itself (Seif El-Nasr ch.2).

## How to do it

### Step 0: Definition rules (write these into every KPI spec)
- **Active user:** one valid interaction, defined precisely (for example, a session longer than X seconds that reaches the main loop). Exclude idle screens and background pings (Seufert ch.2; Seif El-Nasr ch.4, ch.7).
- **Day boundary:** pick one, such as UTC, and keep it. **Cohort date:** install (Day 0) date. Report retention back-dated to the cohort's start (Seufert ch.4).
- **Unique users over a window:** count unique users. Never add up daily DAU across a window (Seufert ch.5).
- **Gross vs. net revenue:** label which one, every time.
- **Exclude** test accounts, bots and internal players, and keep incentivized or mercenary installs out of organic cohorts (Croll & Yoskovitz ch.2, ch.10).

### Retention, churn, cohorts
- **N-day retention:** `R_N = cohort users active on day N / cohort installs on day 0`.
- **Worked example:** 10,000 installs on 1 March. 4,000 return on day 1 (**D1 = 40%**), 1,800 on day 7 (**D7 = 18%**), 800 on day 28 (**D28 = 8%**).
- **Curve view.** A flattening curve can suggest a stable returning segment. Check cohort maturity, returning-user mix and the expected natural ending before drawing conclusions.
- D28 lines up weekdays with installation and can reduce one source of variation. It does not remove promotions, holidays or cohort differences. Specify whether the report uses D28 or D30.
- **Churn.** Define an inactivity threshold and horizon from observed return gaps. One minus exact-day retention counts people absent on that particular day, including people who will return. Churn is the complement only when both events partition the same population and time window.
- **Cohort table:** rows are install weeks, columns are days or weeks since install. Read **down a column** to see whether the product is improving for new players. A shift **along a diagonal** is a calendar event (a patch, a sale, an outage).

| Install week | Installs | D1 | D7 | D28 |
|---|---|---|---|---|
| W1 | 10,000 | 40% | 18% | 8% |
| W2 (new tutorial) | 9,500 | 44% | 20% | 9% |
| W3 | 12,000 (paid UA burst) | 37% | 15% | n/a yet |

W3's drop could come from player quality (a new traffic source), not the product. Split by source before reacting.

### Engagement: DAU/MAU, sessions
- **Stickiness = average DAU / MAU** (unique). Example: 20,000 / 100,000 = **20%**, meaning a typical monthly player shows up on about 6 days a month. A UA burst inflates MAU and distorts the ratio, so filter by cohort or source (Luton ch.1; Seif El-Nasr ch.4).
- **Sessions per DAU = total sessions / unique DAU.** **Mean session length = total minutes / total sessions.** Example: 50,000 sessions and 600,000 minutes from 20,000 DAU gives **2.5 sessions per DAU** and **12 min mean**. Report the median too (say 8 min), because a few marathon sessions pull the mean up (Seufert ch.4).
- Long sessions aren't automatically good: time spent can mean the player is stuck (Croll & Yoskovitz ch.2). Pair session length with progression and retention.

### Monetization: conversion, ARPU, ARPDAU, ARPPU
- **Active payer share** = distinct payers among eligible active players divided by eligible active players in a stated period. **Install-to-payer conversion by day N** = distinct members of a mature install cohort who paid by N divided by all eligible installs in that cohort. Keep ad-only viewers separate from payers.
- **ARPDAU = daily revenue / DAU**, **ARPPU = revenue / paying users**, **ARPU = revenue / all users** in the period.
- **Identity for purchases only.** Daily purchase revenue per active user equals daily active payer share × daily revenue per payer, using the same users, time window and revenue basis. Separate advertising revenue. If no one paid, label revenue per payer undefined.
- **Worked example:** DAU 20,000; gross daily revenue $3,000; 400 payers. ARPDAU = **$0.15**, CR = **2.0%**, ARPPU = **$7.50**. Check: 0.02 × 7.50 = 0.15.
- **SKU view:** compare each SKU's share of revenue with its share of *first* purchases. A cheap starter item can bring in a small slice of revenue but trigger most first conversions (Seufert ch.4).
- **Hybrid ad + IAP games** *(industry practice)*: report IAP ARPDAU and ad ARPDAU separately (ad ARPDAU ≈ impressions per DAU × eCPM / 1,000), then the total.

### LTV: three approaches, always net
Use the simplest model that answers the decision. Label gross revenue, receipts and contribution separately. Validate forecasts against mature cohorts before using them to set spending limits.

| Approach | Formula | Use when | Weakness |
|---|---|---|---|
| **Steady-state approximation** | Monthly contribution per eligible active user divided by monthly churn | Homogeneous subscription cohorts with stable activity and margins | Assumes constant churn, contribution and periods paid at the start. Early departures and changing mix can dominate a free game (Croll & Yoskovitz ch. 10) |
| **Duration × daily value** | Sum each day’s exact-day retention × contribution per active user that day, by segment | Transparent model for a stated horizon with sensitivity estimates | Interpolation may bias the tail in either direction. A single trailing average assumes stable daily value (Seufert ch. 5) |
| **Cohort cumulative curve** *(industry practice)* | Cumulative net revenue per install at D7/D30/D90/D180, extrapolated with multipliers from older cohorts | Live games with several months of cohorts | Breaks when the core loop or monetization changes. Rebuild after big changes (Seufert ch.5; Seif El-Nasr ch.11) |

**Worked example A (simple):** monthly ARPU $1.50 gross, monthly churn 25% → lifetime 4 months → gross LTV **$6.00**. Applying a *placeholder* 30% store fee gives net LTV **$4.20**. *Verify current store fee terms. Tiers, regions, web shops and subscription years differ.*

**Worked example B (duration):** D1 40%, D7 18%, D28 8%, D90 4%, with linear interpolation between them. Summed active days per install over D0–D89 = 1 (day 0) + 1.85 (D1–D6) + 2.78 (D7–D27) + 3.74 (D28–D89) = **9.37 days**. At ARPDAU $0.15 → gross LTV90 **$1.41**, net at placeholder 70% **$0.98**. Build this per segment (for example, session-1 payers vs. non-payers), using the same segment rules on both the retention and revenue tabs (Seufert ch.5).

**Worked example C (cohort curve):** older cohorts average cumulative net revenue per install of $0.50 at D30 and $1.10 at D180, a 2.2× multiplier. A new cohort shows $0.45 at D30 → projected D180 ≈ **$0.99**. Re-check projections against what each cohort actually earns, on two time horizons, and don't judge off single outliers (Seufert ch.5).

**LTV governance:** keep one official LTV definition owned by a neutral analytics function. Left to themselves, product teams tend to inflate it and marketing teams tend to deflate it (Seufert ch.5). Seufert recommends undiscounted LTV for most studios. Publishers financing multi-year cohorts may discount cash flows. State which one you use.

### Acquisition: CPI/CAC, eCPA, payback
- **CPI** = eligible acquisition spend / attributed paid installs. **CPA** uses the declared acquisition action. **CAC** divides customer acquisition cost by new customers as explicitly defined. If all new users including organic installs are the denominator, label it blended cost per new user.
- **Effective CPA with virality:** two conventions. Pick one and document it.
  - First-order only (Seufert ch.8): `eCPA = CPI / (1 + k)`. Example: CPI $2.00, k = 0.25 → **$1.60**.
  - All viral generations (Croll & Yoskovitz ch.21): `CPI × (1 − k)` for k < 1. Same inputs → **$1.50**. More optimistic. The conservative choice is first-order.
  - Seufert prefers adjusting cost (eCPA) over inflating LTV ("eLTV"), because the latter encourages over-bidding (ch.8).
- **Contribution payback.** First time cumulative contribution per acquired unit covers acquisition cost on the same basis. For cumulative contribution per install of $0.40 at D7, $0.95 at D30, $1.40 at D60 and $1.70 at D90, a matched $1.60 acquisition cost crosses between D60 and D90 assuming monotonic growth. Cash receipts can arrive later.
- **Simplified payback.** With no churn, constant monthly contribution per acquired customer and no collection delay, $14 / $2.45 ≈ 5.7 months or six monthly collections. Recalculate with actual survival and payout timing for a spending decision.
- **Safety margin:** Croll & Yoskovitz suggest keeping CAC ≤ LTV / 3 to absorb churn you haven't seen yet and forecast error (ch.21). Treat it as a heuristic.
- **Before increasing paid acquisition.** Check incremental contribution by cohort, forecast error, runway, data quality, return behavior and traffic attribution. Document the budget limit and approval. Use a conservative downside case (Seufert ch. 8).

### Virality: k-factor
- **Local k = invites per user × invite conversion.** Example: 3 invites × 8% = **0.24** (Seufert ch.7; Croll & Yoskovitz ch.17).
- **Growth reconciliation.** From 20,000 to 24,000 active users with 3,000 lost, 1,500 paid adds and 500 other organic adds leaves 5,000 unexplained additions. They imply a viral factor of 0.25 only if referrals are the sole remaining source. Check reactivation, overlap and attribution first.
- **Referral multiplier.** With independent new referrals, no overlap, unlimited generations and a constant k below one, the geometric series gives 1 / (1 − k) users per initial user. At k = 0.25 this rounds to 1.33. The series has no finite answer for k ≥ 1. Model saturation, delays and repeat referrals explicitly.
- Always pair k with **viral cycle time**: halving the cycle time can matter more than raising k (Croll & Yoskovitz ch.17). Mark mobile k as an *estimate*, since attribution is imperfect.
- Virality built into play (co-op, competition, communication) retains better than incentivized invites. Treat incentivized invites as a form of CAC (Croll & Yoskovitz ch.17; Seufert ch.7).

### Premium metrics
Most store-specific metric definitions below are *(industry practice)*. Look up the current store's own dashboard docs for exact semantics.

| Metric | Definition | Watch for |
|---|---|---|
| Wishlist adds / net adds | Record gross adds, deletions, conversions and changes in outstanding balances separately. Reconcile the platform’s own definitions | Do not infer unique reach or attribute every movement to one campaign |
| Wishlist conversion | Count purchasers from a fixed starting wishlist cohort over a stated window, divided by eligible members of that same cohort | If only aggregate changes are visible, report them separately. Match windows, prices and discounts before comparing |
| Units | Copies sold, net of refunds, by region and price point | Bundles and keys distort averages |
| Refund rate | Orders eventually refunded within a stated observation horizon divided by eligible orders from the same purchase cohort | Separate refund timing from purchase timing and read the reasons. Recent orders may be immature |
| Review score and volume | Positive / total reviews, plus review count and review velocity | Low volume makes the score noisy. Check whether complaints are about the product or about a store-page mismatch (Croll & Yoskovitz ch.16) |
| Median playtime / completion | Telemetry, or achievements used as proxies | Achievements can serve as post-launch telemetry for offline games (Seif El-Nasr ch.16) |
| Tail revenue | Monthly net revenue after a defined launch window | Compare cohorts at equal ages. Separate updates, discounts and distribution changes (Holiday pt. IV) |

**Revenue waterfall (invented):** 10,000 units at a $20 list price. The realized average after discounts and regional pricing is $18 → gross **$180,000**. Refunds of 5% → −$9,000 → **$171,000**. *Placeholder* 30% store fee → −$51,300 → **$119,700** to the developer, before any taxes, publisher split or platform-specific deductions. **Always verify current store fee tiers, VAT/sales-tax handling and payout terms** in the official store documentation.

### Procedure: build a KPI spec for a project
1. **Classify** the business model and stage (see [01-business-model-selection.md](01-business-model-selection.md)).
2. **Pick the OMTM** from the stage table, and write a line in the sand: "Pass if D7 ≥ X% across two consecutive cohorts."
3. **Choose 4–8 supporting metrics** covering all MVM pillars, plus paired counter-metrics (for example, ARPDAU paired with D7).
4. **Write definitions** (Step 0 rules). Get sign-off from design, business and the analyst.
5. **Map each metric to events** (handed to [09-analytics-and-ab-testing.md](09-analytics-and-ab-testing.md)).
6. **Set targets** from the team's own baselines first, then comparables under the benchmarks policy.
7. **Prepare** the [dashboard](../templates/kpi-dashboard.md). Review at an agreed interval. Change the primary metric when the decision changes.

**Deliverable: KPI spec row format**

| Metric | Formula | Window | Segment cuts | Owner | Target (source) | Decision it drives |
|---|---|---|---|---|---|---|
| D7 retention | D7 actives / D0 installs | Weekly cohorts | Source, platform, country | Design lead | ≥ own W1 +2pp (internal baseline) | Ship / iterate FTUE |

### Benchmarks policy (mandatory)
1. **Don't quote fixed benchmarks as truth.** Every number in the source books is a 2011–2017 snapshot from before the privacy changes, rewarded video and modern store tiers. Book figures teach structure only.
2. **Find current comparables:** same genre, platform, region mix, business model and audience size, from the most recent period available *(industry practice)*. Good sources include store and platform official reports, analytics vendors' published reports, developer postmortems and conference talks, and publisher data shared with the team.
3. **Label every benchmark** with source, date, sample and definition (for example, whether "D30" means classic or rolling retention).
4. **Give ranges, not points**, and say how well the comparable matches.
5. **Prefer your own trend line.** Cohort-over-cohort improvement is the most trustworthy target. When no external comparison exists, use your iteration plateau as the baseline (Croll & Yoskovitz ch.28).
6. **Tell the boss what is uncertain**, and what decision would change if the benchmark turns out to be wrong.

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Low LTV, but CR and ARPDAU look healthy | Retention too short | Work on the retention curve (core loop, FTUE, return triggers), not the store (Seufert ch.5) |
| ARPDAU falling, retention flat | Paid value proposition is wearing out, catalog gaps | Check revenue by SKU, refresh offers, check spend-tier mix (Seufert ch.4, ch.6) |
| Onboarding funnel complete, then a D1 cliff | Product doesn't match the promise or the ad | Align creative, store page and early game (Seufert ch.4; Croll & Yoskovitz ch.10) |
| D1 fine, D7 collapse | Shallow depth, balance stall | Add mid-game goals, tune progression (Katz windows in Croll & Yoskovitz ch.10) |
| D7 fine, D30 decay | Not enough content or live ops | Plan a content and event cadence ([04-live-ops.md](04-live-ops.md)) |
| Blended ARPU flat for months | New cohorts improving while old ones decline (or the reverse) | Break out by cohort (Croll & Yoskovitz ch.2) |
| Cheap channel, poor revenue | Player quality differs by source | Compare source LTV with source CPA (Luton ch.5; Seif El-Nasr ch.30) |
| High k, weak retention | Leaky bucket | Pause paid UA, fix retention (Seufert ch.7) |
| Spend-tier share of DAU swings wildly | Catalog gaps or bad tier thresholds | Re-check segment thresholds, fill price gaps (Seufert ch.6) |
| Premium: high refunds in the first days | Performance problems, store page oversells, content too short | Read refund reasons, fix performance, make store copy honest |
| Premium: many wishlists, low conversion | Wrong audience was wishlisting, price/positioning mismatch, timing | Split by wishlist source and test the demo and price ([02-premium-games.md](02-premium-games.md)) |
| Reviews negative but telemetry fine | Store-page expectation gap or one loud issue | Group complaints by persona, check how many players are actually affected (Croll & Yoskovitz ch.16; Seif El-Nasr ch.11) |

## Checklist

- [ ] Business model and stage stated. One OMTM with a pre-set pass/fail line.
- [ ] Definitions written: active user, day boundary, cohort date, churn cutoff, unique counting.
- [ ] All four MVM pillars covered, plus paired counter-metrics.
- [ ] Retention reported as a cohort curve (D1/D7/D28 or D30, labeled).
- [ ] Mean, median and spread reported for spend and session data. Top spenders kept in.
- [ ] Revenue labeled gross or net. Store fee, refund and tax assumptions written down and **verified against current terms**.
- [ ] LTV method named, segmented, and checked against actual cohort revenue.
- [ ] LTV and CAC compared per acquisition source. Payback fits the cash runway.
- [ ] k-factor labeled as an estimate, with cycle time.
- [ ] Premium: wishlist net adds by source, conversion window stated, refund reasons read.
- [ ] Every external benchmark has source, date, sample and definition. No book numbers presented as current.
- [ ] Each metric linked to the decision it drives. No vanity totals on the main view.

## Numbers and rules of thumb

All of these are **heuristics** for planning, not targets. Replace them with your own data as soon as you have it.
- **Payer conversion.** Treat historical book figures as context. Build conservative, central and optimistic scenarios using the same horizon and acquisition mix. Replace assumptions with mature local cohorts.
- **Retention decay prior for modeling with no data:** D7 ≈ 0.5 × D1, D28 ≈ 0.5 × D7 (Seufert ch.4–5). Replace with soft-launch data.
- **Trailing ARPDAU window:** 28 days by default. Widen it while the game is in flux, narrow it once stable (Seufert ch.5).
- **Churn cutoff:** the inactivity point after which about 80% never return (Seufert ch.4), or ≥10× the mean gap between logins (Seif El-Nasr ch.4).
- **Spend concentration.** Inspect the observed distribution, repeat purchases, refunds and sensitivity to a few very large contributors. Do not target high-spend or distressed players with pressure.
- **UA safety margin:** CAC ≤ LTV/3 (Croll & Yoskovitz ch.21).
- **Audience survey.** Interpret stated disappointment alongside the response rate, recruitment bias, actual return behavior and alternative reasons for stopping. Historical cutoffs are not universal validation gates.
- **k-factor:** above 1 means exponential growth until saturation (Croll & Yoskovitz ch.17).
- **NPS:** above 0 is good, above 50 exceptional (Seufert ch.4). Use it as a qualitative check, not a KPI to optimize.
- **Simple descriptive statistics** cover about 90% of day-to-day needs (Seif El-Nasr ch.5, ch.8). Don't over-model early.

## Genre notes

| Genre / model | Specific guidance |
|---|---|
| Casual F2P mobile | Retention and sessions per DAU lead. Monetization often via convenience and boosters. Watch the FTUE funnel and the D1 cliff (Luton ch.2; Seufert ch.1) |
| Midcore / strategy / RPG F2P | Spend concentration is higher. Segment by spend tier, track the economy (sources and sinks), use LTV by segment (Croll & Yoskovitz ch.24; Seif El-Nasr ch.2) |
| Competitive multiplayer | Add matchmaking health (win/loss extremes, queue times) as guardrails. Treat non-payers as valuable liquidity (Seif El-Nasr ch.4; Croll & Yoskovitz ch.24) |
| Hybrid-casual (ads + IAP) | Report ad and purchase revenue separately. Compare voluntary participation, retention, complaints and net contribution across cohorts |
| Premium narrative / single-player | Wishlists, conversion, refunds, reviews, median playtime and completion. LTV is roughly price plus DLC attach (Seif El-Nasr ch.4) |
| Premium replayable (roguelike, sim) | Add long-tail playtime, return rate after updates, and DLC attach. Judge over 18+ months (Holiday pt. IV) |
| MMO / subscription | Monthly churn and lifetime; steady-state LTV is reasonable. Normalize alt characters to the player before computing per-player metrics (Croll & Yoskovitz ch.23; Seif El-Nasr ch.28) |
| UGC / sandbox | Expect a strong creator/consumer skew (roughly 90/9/1). Track creator retention separately (Croll & Yoskovitz ch.26) |

## Pitfalls

- Reporting cumulative downloads, followers or total wishlists as progress (vanity) (Croll & Yoskovitz ch.2).
- Summing DAU over a window, or mixing segment definitions between the retention and revenue tabs (Seufert ch.5).
- Using gross revenue for LTV and bids. You lose the fee on every dollar spent (Croll & Yoskovitz ch.24).
- Using steady-state lifetime value when early churn dominates. Check cumulative contribution against actual cohorts.
- Multiplying daily revenue per active player by calendar days to estimate monthly revenue per unique monthly player. Multiply the user-day-weighted daily figure by total active user-days per monthly player instead.
- Changing metric definitions mid-stream without restating history (Seufert ch.4).
- Treating LTV > CAC as company profit (Seufert ch.5).
- Chasing chart rank or launch-week totals for a slow-burn niche game (Holiday pt. IV).
- Thrashing the OMTM weekly, or never setting a numeric target (Croll & Yoskovitz ch.6).
- Quoting old book benchmarks to the boss as today's market truth.
- Optimizing monetization numbers in ways that harm trust. Every offer design must pass [../checklists/monetization-ethics.md](../checklists/monetization-ethics.md).

## Related modules

- [01-business-model-selection.md](01-business-model-selection.md): which model determines which KPIs
- [02-premium-games.md](02-premium-games.md): pricing, discounts, reviews
- [03-f2p-monetization-design.md](03-f2p-monetization-design.md): what drives conversion and ARPPU
- [04-live-ops.md](04-live-ops.md): event KPIs, D30+ retention
- [09-analytics-and-ab-testing.md](09-analytics-and-ab-testing.md): telemetry, funnels, cohorts, experiments
- [10-ethics-and-compliance.md](10-ethics-and-compliance.md)
- [../../game-design/references/11-retention-and-long-term-engagement.md](../../game-design/references/11-retention-and-long-term-engagement.md)
- [../../game-design/references/14-playtesting.md](../../game-design/references/14-playtesting.md)
- Template: [../templates/kpi-dashboard.md](../templates/kpi-dashboard.md)

## Reconcile a return metric with actual rows

Rebuild [exact-day cohorts](../templates/cohort-return.md) from authorized session starts and a predeclared return event. Report the result at the stated receipt snapshot, then after the expected delay. The same raw activity can yield different results under calendar and elapsed windows. A carryover session is a distinct question from someone choosing to start another one. Never add sessions to count unique returning players.

## Sources

- Seufert, E. B., *Freemium Economics* (2014): MVM, retention, LTV models, eCPA, virality, segmentation.
- Seif El-Nasr, M., Drachen, A. & Canossa, A. (eds.), *Game Analytics* (2013): metric taxonomy, KPI definitions, churn cutoff, spend concentration.
- Croll, A. & Yoskovitz, B., *Lean Analytics* (2013): good metrics, OMTM, stages, payback, CAC/LTV heuristics.
- Luton, W., *Free-to-Play* (2013): KPI primer, source-level LTV, formula corrections.
- Holiday, R., *Perennial Seller* (2017): long-tail horizons, rejecting chart vanity, CPA < LTV gate.

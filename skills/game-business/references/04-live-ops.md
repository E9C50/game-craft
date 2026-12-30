# Live Ops

[Frameworks](#frameworks) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Estimates](#numbers-and-rules-of-thumb-heuristics) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

This module helps the agent **run a game as a service after launch**. It covers what to ship and when (content cadence, events, seasons, limited-time offers), how to iterate safely (soft launch, A/B tests, economy monitoring, hotfixes), how to bring players back, and how to talk to the community. Use it to produce a **live ops calendar**, a **soft-launch plan**, an **economy health dashboard spec**, or a **hotfix/incident procedure**. Any offer, event reward or retention mechanic you design here must also pass [checklists/monetization-ethics.md](../checklists/monetization-ethics.md). Event themes, formats and reward structures must be original. Cite other games only for principles.

## Key ideas

1. **Launch is the start, not the finish.** A live game is both a product and an always-on service. Payers expect it to work like a dial tone (Pincus in Luton App.C). Treat it as a permanent beta (Luton ch.4).
2. **Fix retention before you scale.** Buying players into a leaky game burns cash. Prove stickiness, then grow (Fields ch.5, ch.7; Seufert ch.7–8).
3. **Ship small, reversible changes.** Separate safety rollout size from the sample needed for a controlled comparison. Use versioned configuration, monitoring, ownership and a rollback check.
4. **Events are return triggers with a dosage.** Too frequent and they lose value; too rare and you lose revenue and attention (Luton ch.2).
5. **Behavior beats opinion, but you need both.** Decide from what players do, and talk to them to understand why. Data without design intuition fails, and so does intuition without data (Luton ch.4, App.C).
6. **Protect earned expectations.** Explain material changes, preserve existing entitlements and provide a remedy when an economy adjustment affects purchased value.
7. **Economies drift.** Inflation quietly prices out new and returning players. Watch sources against sinks continuously (Schreiber ch.6).
8. **Support a voluntary return.** Show a useful, relevant change to people who requested updates. Check opt-outs and fatigue alongside any increase in visits.
9. **Automate with guardrails.** Every automated offer needs a holdout group and a stop-loss (Seufert ch.6).
10. **Treat complaints as evidence to investigate.** A vocal group may reveal severe harm. Check quieter users and technical records before estimating reach.

## Frameworks

### Permanent-beta loop
`Hypothesis → change or test → measure behavior → interpret → keep or discard → repeat` (Luton ch.4; Seufert ch.2 develop–release–measure–iterate). Winners follow **test → prove → propagate**: start small, confirm, then roll out everywhere (Pincus in Luton App.C).
- **Fails when** teams optimize one metric locally and harm the whole game. Example: aggressive prompts that lift sales but cut retention (Seufert ch.1). It also fails when only incremental tests are run and the game gets stuck. Pair data with design judgment and occasional bigger bets (Luton ch.4).

### Return-trigger toolkit for live ops (Luton ch.2)

| Trigger | Live-ops use | Risk |
|---|---|---|
| Appointment | Daily and weekly resets, timed rewards | Punitive streak loss. Use forgiving streaks. |
| Competitive | Weekly leaderboards, seasonal ranks | Needs brackets so non-payers and newcomers can win something |
| Social commitment | Guild or co-op goals | Guilt pressure. Keep it opt-in. |
| Events and sales | Limited-time content, themed offers | Overuse erodes value |
| Nudge (push, email) | Last resort; the weakest trigger | Opt-outs and uninstalls if overused |

Combine one primary trigger with two or three secondary ones (Luton ch.2).

### Event taxonomy

| Event type | Purpose | Monetization tie | Watch-outs |
|---|---|---|---|
| Limited-time challenge or mode | Novelty, re-engagement | Optional entry boosts, cosmetics | Mustn't require purchase to finish |
| Collection event | Goal-setting for achievers | Cosmetic sets, event currency | Disclose any random drop odds. No rigged "last piece." |
| Competitive / leaderboard | Rivalry | Cosmetic prestige rewards | Use friend or league boards and several categories, not raw global rank (Fields ch.7) |
| Collaborative / community | Shared goals build community (Luton ch.2; Fields ch.4 community events) | Usually none; goodwill | Goals must be reachable |
| Seasonal / holiday theme | Freshness, cultural moments | Themed cosmetics with real seasonal scarcity (Fields ch.8) | Fake scarcity erodes trust |
| Sales / limited-time offers | Revenue, conversion (Luton App.B) | Direct | Frequency fatigue; trains players to wait for discounts |
| Named content update | Brings back lapsed players, gives a press beat (Luton App.B) | New catalog items | Load-time and UX regressions (Fields ch.7) |
| Crossover / co-branded | Reach, novelty (Luton App.B; Fields ch.8) | Licensed cosmetics | Disclose sponsorship; brand fit |

### Seasons (industry practice, supported by sources)
A **season** is a multi-week container that bundles a theme, a pass track, a ranked reset and a content drop.
- Seasonal **ranking resets** keep ladders climbable and fresh (Schreiber ch.14).
- **Economic resets** and seasonal rotations are one of three cures for inflation (Schreiber ch.6).
- Season pass design: see [03-f2p-monetization-design.md](03-f2p-monetization-design.md) §G.
- **Fails when** season chores take over the game, or when players who miss one season can never catch up. Add catch-up mechanics so veterans and newcomers can still play together (Fields ch.8).

### Economy health model (Schreiber ch.6)
- **Supply-side inflation** comes from bots, exploits and too-generous drops. **Demand-side inflation** comes from power creep, buffs and new must-have items.
- **Who gets hurt:** new and returning players, whose earn rates fall behind prices.
- **Three cures:** (1) add sinks sized to sources, such as consumables, repairs, fees and upgrades; (2) carefully shrink sources; (3) reset (seasonal rotation, wipes framed as events).
- Sources and sinks interact. Cutting a faucet can crash revenue elsewhere (Schreiber ch.5).

### Respectful re-engagement
Describe a real update in plain language to players who chose to hear about it. Provide a direct opt-out. Avoid guilt, invented social duties, manufactured urgency and reminders aimed at vulnerable players.

## How to do it

### A. Live ops calendar (deliverable)
1. Set **layered cadence** (industry practice; adjust to team capacity):

| Layer | Typical rhythm | Contents |
|---|---|---|
| Daily | Every day | Missions, login reward (forgiving), rotating shop slot |
| Weekly | 1–2 beats per week | Weekly event or reset, leaderboard cycle |
| Major event | Roughly monthly | Themed event, new cosmetics, collaborative goal |
| Season | Several weeks | Pass, ranked reset, content drop, theme |
| Tentpole | A few times a year | Big update, crossover, anniversary |

Luton (ch.2) cites more than one event a month as an example rhythm in a long-running social game. Treat that as a reference point, not a rule.
2. **Plan backward from content lead times.** Art, design, QA and localization usually need several weeks per event (industry practice). Keep a buffer of ready-to-ship "evergreen" events.
3. **Alternate event types** (competitive ↔ collaborative ↔ collection) so different motivations get served (Luton ch.2; Fields ch.7).
4. **Place offers *inside* events sparingly.** Never more than one major paid push at a time.
5. **Mark measurement points:** each event lists a hypothesis and target KPIs ([05-kpis-and-metrics.md](05-kpis-and-metrics.md)).
6. **Deliverable format:** a table with columns `Week | Beat | Event type | Motivation served | Rewards (free/paid) | Offer(s) | KPI + hypothesis | Content owner | Ready date | Ethics check`.

### B. Soft launch and iteration
1. **MVP plus metrics.** Ship the core loop, return triggers, basic store and full instrumentation (retention, monetization, engagement, virality). Unlogged history is gone forever (Seufert ch.2, ch.4; Luton ch.4).
2. **Soft launch in a limited region** with minimal paid acquisition, to validate fun, retention, stability and server cost (Luton ch.4). Pick regions that resemble your target market. Current geo choices change, so verify with up-to-date data (industry practice).
3. **Gate in phases** (industry practice built on Fields ch.5 and Seufert ch.8): technical stability → early retention (D1/D7) → longer retention (D28/D30) → monetization → acquisition economics → scale. Fields suggests proving stickiness with around 1,000 users before spending on ads.
4. **Speed vs. polish.** Fields' interviewees disagree: one ships early and fixes later, another never launches unfinished (Fields ch.4, ch.9). **Reconcile:** iterate fast in a small, scoped soft launch, but never expose a broken build to the broad store. Fields uses a 4-star rating floor (ch.7).
5. **Server-side configuration.** Make tuning values, events and offers editable without a client release. Fields describes deploy pipelines that push to live in minutes (ch.7). Remote config and feature flags are industry practice.
6. **Exit criteria:** write down which metric thresholds trigger global launch, another iteration cycle, or a pivot or kill decision, before you look at the data.

### C. A/B testing workflow (summary; details in [09-analytics-and-ab-testing.md](09-analytics-and-ab-testing.md))
1. One change, one hypothesis, a stated null (Seufert ch.3).
2. Define eligible units and the cost of inconsistent treatment. For price research start with transparent concept comparisons, and review fairness, policy and existing commitments before any live variation.
3. Assign independent eligible units concurrently and persistently. Account for party effects, conflicting experiments and exposure differences.
4. Size an initial safety rollout from risk. Plan a separate, adequately powered comparison, including the observation horizon.
5. Follow the declared sample, time window and stopping rule, with immediate intervention for harm. Investigate missing data and assignment imbalance.
6. Check guardrail metrics (retention, sentiment), not just the target metric.
7. Compare the effect interval, cost of further work and the minimum useful effect before a staged rollout. An inconclusive result is a valid outcome.

### D. Limited-time offers (LTOs)
- Deadlines must be real. Show the end time. Don't re-run "last chance" offers immediately ([ethics](10-ethics-and-compliance.md)).
- Rotate value types: bundles, currency bonuses, cosmetics. Present hard-to-soft exchange boosts as limited offers so rates stay adjustable (Fields ch.10).
- Segment by behavior, for example value buyers vs. bundle buyers (Seufert ch.6). Never charge the same item more to players flagged as less price-sensitive.
- Where feasible, use a fair comparison group for cannibalization. Set stop conditions from the actual baseline and risk. Pause on unintended charges, missing grants or unusual conversion while checking the cause.
- Watch frequency. Constant sales train players to wait and erode value (Luton ch.2).

### E. Re-engagement and win-back
1. Define the inactivity window from observed return patterns. Offer a voluntary update about a feature the player chose to follow. Avoid inferring a personal vulnerability or manufacturing obligation.
2. Channels: opt-in push, email, in-game inbox, cross-promotion from sister titles (Luton ch.5; Fields ch.5). Ask for push permission in context, not at first launch (industry practice).
3. Draft a specific, factual message and a clear opt-out. Respect consent, frequency and quiet hours. Sending requires authorization.
4. **On return:** a welcome-back gift, a "what's new" summary, catch-up boosts, and no punishment for absence (Fields ch.8 equal-strata and catch-up).
5. **Named updates** give lapsed players a reason to return (Luton App.B).
6. Measure meaningful returns over a declared horizon alongside opt-outs, complaints and unintended pressure. Distinguish delivered messages from attributed outcomes.
7. Always honor opt-outs. Spam damages the brand (Fields ch.5).

### F. Economy health monitoring
Dashboard spec (Schreiber ch.6; Luton ch.4; Seufert ch.6):

| Panel | Question | Alert if |
|---|---|---|
| Currency per player over 7/30/90 days, by level and spend segment | Is the economy inflating? | Steady upward drift |
| Faucet vs. sink totals per currency | Do sinks remove roughly what sources add? | Sources > sinks for consecutive weeks |
| New-player earn vs. essential prices | Can a fresh player afford mid-tier essentials in early hours? | Time-to-afford grows release over release |
| Returning-player catch-up | Can lapsed players re-enter? | Large gap vs. active peers |
| Spend-segment share of DAU | Is the catalog serving all levels? | Sharp swings |
| SKU revenue share vs. first-purchase share | Which items convert vs. earn? | Gateway SKU removed or broken |
| Exploit and anomaly feed | Duplication bugs, bot farming | Sudden currency spikes |

**Fix procedure:** find the root cause first (perception or UX vs. real imbalance). Adjust **one parameter per update**, prefer adding sinks to cutting rewards, and announce changes in advance (Luton ch.2 economy tuning; Fields ch.7; Schreiber ch.6).

### G. Community-facing communication
- **Explain before changing.** Announce economy and balance changes ahead of time with reasons. Never ship silent nerfs to purchased items (industry practice, consistent with Fields ch.7 on takeaways).
- **Patch notes** for every update. Keep a known-issues list, a public roadmap at a granularity you can keep, and maintenance notices (industry practice).
- **Compensate** for outages or bugs that cost players time or purchases (industry practice).
- **Build real dialogue** with players. Begging for shares isn't community (Luton App.B). Empower positive community leaders, ship moderation tools (profanity filters, reporting) on day one, and give support staff tools to look up accounts and grant items (Fields ch.4).
- Treat angry feedback as signal. Reply with facts and timelines (Fields ch.4).
- Disclose sponsorships, crossovers and paid creator relationships (Fields ch.8; check current ad-disclosure rules).

### H. Live team rhythm
- **Staffing heuristic:** economy and live-ops capacity around half the dev team size. For indies, reserve at least 20% for polish and content and at least 20% for analytics (Fields ch.9–10).
- **One analytics owner** with locked metric definitions (Seufert ch.2, ch.4).
- **Weekly rhythm** (industry practice): KPI review → event retro → test readouts → next-event go/no-go → content pipeline check. A monthly economy review. An on-call rotation for live incidents.
- Each event ends with a **retro**: hypothesis, result, keep/kill, lessons for the calendar.

### I. Hotfix discipline (mostly industry practice)
1. **Triage severity.** S1: crashes, purchase failures, data loss, economy-breaking exploit. S2: major feature broken. S3: cosmetic or minor.
2. **Contain first.** Use the kill switch or remote config to disable the broken event, offer or feature, then pause affected offers.
3. **Make the smallest fix** in a hotfix branch. No bundled features (Seufert ch.2 on bundled releases).
4. **Test** the fix plus a purchase and progression smoke test. Benchmark load times so the patch adds no friction (Fields ch.4, ch.7).
5. **Roll out in stages** where the platform allows. Watch crash, purchase and retention metrics.
6. **Communicate:** status message, timeline, compensation.
7. **Handle exploits fairly.** Fix the hole, then audit gently (Fields ch.4). Automated cheat detectors flag many innocent players when cheating is rare, so require human review before bans (Schreiber ch.17).
8. **Write a post-mortem** within a week, with an action list.

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Event participation falls each month | Format fatigue; rewards stale | Rotate types; refresh reward categories (Luton ch.2) |
| Revenue only on sale days | Too many discounts | Fewer, more distinct offers; holdouts (Luton ch.2; Seufert ch.6) |
| Returning players churn immediately | Inflation or power gap; no catch-up | Catch-up boosts, welcome-back flow, sinks (Schreiber ch.6; Fields ch.8) |
| Outrage after a patch | Takeaway of generosity, or UX/load regression | Roll back; future changes only to new content (Fields ch.7) |
| Test result can't be explained | Several changes at once or overlapping tests | One knob per test; sequential tests (Seufert ch.3; Fields ch.7) |
| Soft-launch metrics look great, global launch doesn't | Unrepresentative region or early-adopter bias | Validate in markets closer to the target (Seufert ch.7 early-adopter bias) |
| High virality, weak retention | Leaky bucket | Pause acquisition; fix core (Seufert ch.7) |
| Currency hoards skyrocketing | Sources outpace sinks; exploit | Add sinks; patch exploit (Schreiber ch.6) |
| Push opt-outs rising | Too many nudges | Cut frequency; use stronger triggers (Luton ch.2) |
| Offer conversion suspiciously high | Mispriced or exploited | Stop-loss; investigate (Seufert ch.6) |

## Checklist

- [ ] Calendar covers daily, weekly, event and season layers with content lead times.
- [ ] Event types rotate across motivations; collaborative events included.
- [ ] Every event and offer has a hypothesis, KPIs and an ethics check.
- [ ] Soft-launch phase gates and exit criteria written before data arrives.
- [ ] Tuning, events and offers are server-configurable; kill switches exist.
- [ ] A/B tests: one change, random simultaneous split, preset sample, guardrails.
- [ ] Price tests restricted to new users.
- [ ] LTOs use real deadlines, holdouts and stop-losses.
- [ ] Win-back targets likely churners, offers opt-out, and welcomes returners without punishment.
- [ ] Economy dashboard live (sources/sinks, new-player affordability, segment mix).
- [ ] No post-launch takeaways of generosity; changes announced in advance.
- [ ] Moderation, support tools and patch notes in place.
- [ ] Hotfix runbook, severity levels, on-call rotation and post-mortem template exist.

## Numbers and rules of thumb (heuristics)

| Heuristic | Value | Source |
|---|---|---|
| Iteration cycle | ~1 day (web) to ~2 weeks (apps) | Seufert ch.2 |
| Event rhythm example | More than one event per month | Luton ch.2 |
| Evidence before paid acquisition | Plan eligible cohort size from the target precision and risk | See [experiments](09-analytics-and-ab-testing.md) |
| Allocation | Safety rollouts and statistical comparisons serve distinct purposes | See [experiments](09-analytics-and-ab-testing.md) |
| Stop a test theme | Compare the plausible gain, risk and opportunity cost | Project decision |
| Promo stop-loss | e.g., offer conversion above 50% | Seufert ch.6 |
| Re-engagement | Use the consented audience and channel baseline with an explicit window | Project decision |
| Retention tracking | Use D28 (multiple of 7) to smooth weekly cycles | Seufert ch.4 |
| Live/economy staffing | ~50% of dev team; indie ≥20% content and ≥20% analytics | Fields ch.9–10 |
| Store rating floor | ≥4 stars before broad exposure | Fields ch.7 |

## Genre notes

| Genre | Live-ops emphasis |
|---|---|
| Casual puzzle | Regular level drops, weekly events, light competitive boards |
| Builders / city | Themed decor events, collaborative goals, generous timers |
| RPG / hero collector | Banners or events with disclosed odds; story chapters; catch-up for returners |
| Competitive PvP | Seasons with ranked resets, balance patches with notes, cosmetic passes |
| MMO / virtual worlds | Economy monitoring, anti-bot work, community events (Fields ch.4) |
| Idle | Prestige events, limited modifiers; inflation control (Schreiber ch.4, ch.6) |

## Pitfalls

- Scaling acquisition before retention works (Fields ch.5; Seufert ch.7).
- Multi-knob changes and pendulum overcorrection (Fields ch.7).
- Post-launch nerfs to generosity, or added load time (Fields ch.7).
- Spammy nudges and auto-posting (Fields ch.6; Seufert ch.7).
- Automated discounts with no holdout or stop-loss (Seufert ch.6).
- Metric definitions changing mid-stream, which breaks history (Seufert ch.4).
- Banning on automated flags without human review (Schreiber ch.17).
- Events that require purchase to finish, or fake scarcity.
- Burning out the live team with a cadence it can't sustain (industry practice).

## Related modules

- [03-f2p-monetization-design.md](03-f2p-monetization-design.md): offers, passes, currencies
- [05-kpis-and-metrics.md](05-kpis-and-metrics.md): retention, ARPDAU, churn
- [07-mobile-launch.md](07-mobile-launch.md): soft launch and store launch details
- [08-marketing-and-community.md](08-marketing-and-community.md): community building
- [09-analytics-and-ab-testing.md](09-analytics-and-ab-testing.md): experiment rigor
- [10-ethics-and-compliance.md](10-ethics-and-compliance.md) and [checklist](../checklists/monetization-ethics.md)
- [../../game-design/references/06-economy-design.md](../../game-design/references/06-economy-design.md)
- [../../game-design/references/11-retention-and-long-term-engagement.md](../../game-design/references/11-retention-and-long-term-engagement.md)

## Sources

- Will Luton, *Free-to-Play: Making Money From Games You Give Away* (2013), incl. Pincus interview (App.C).
- Tim Fields, *Mobile & Social Game Design: Monetization Methods and Mechanics*, 2nd ed. (2014).
- Eric Benjamin Seufert, *Freemium Economics* (2014).
- Ian Schreiber & Brenda Romero, *Game Balance* (2022), economy, ranking and probability chapters.
- Items marked "industry practice" are current common practice not covered by these books.

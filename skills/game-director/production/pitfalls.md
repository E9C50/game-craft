# Production Pitfalls: Classic Failure Patterns and Countermeasures

[Frameworks](#frameworks) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems-failure-pattern-table) · [Checklist](#checklist-early-warning-review-at-each-milestone) · [Estimates](#numbers-and-rules-of-thumb-heuristics-not-laws) · [Applications](#genre-notes) · [Pitfalls](#pitfalls-for-the-director-itself) · [Sources](#sources)

This module helps the director spot the failure patterns that keep sinking game projects, and act on them early. It is written for a solo developer or a tiny team working for a boss who is not a game expert. Use it at every milestone review, whenever a status report "feels off", and before agreeing to any big change (new feature, new engine, new platform, new funding deal, new date). The output is a short **Pitfall Alert** for the boss: what pattern is showing, what it will cost, and a recommended fix. The table gives early warning signs and fixes. It does not retell case histories.

## Key ideas

- **Games resist fixed schedules.** Fun can't be checked on paper, tools are custom and unstable, and nobody knows how long it takes to find the fun. Keep discovery open-ended and schedule only what has been proven (Schreier Intro; Keith ch.2).
- **Almost every disaster starts small and visible.** Signs include a promise nobody costed, a slow export step, or a demo built from throwaway code. The director's job is to name the pattern while it is still cheap (Chandler ch.5; Keith ch.10).
- **Scope is the only lever that bends safely.** Time, money and quality all trade against scope (Iron Triangle). Adding people late slows a project down, and so does adding hours (Chandler ch.4, ch.7; Keith ch.16, ch.17).
- **Crunch is a symptom, not a strategy.** Long weeks lose output within about a month, and they wreck health and objectivity (Keith ch.16; Schreier ch.2, ch.3).
- **Iteration speed caps quality.** Fifty quick tries beat three slow ones. Protect edit-to-play time like a feature (Schreier ch.8; Keith ch.11).
- **Prove the core loop before mass production.** Making content before the mechanics and metrics are locked leads to rework of 2–3× (Keith ch.2, ch.10; Chandler ch.1).
- **Demos must use real game code.** A faked slice hides problems and leaves you with throwaway work (Schreier ch.1, ch.5, ch.6; Chandler ch.6).
- **Every public promise is a debt.** Stretch goals, hour counts and release dates you announce become fixed scope that you can't take back cheaply (Schreier ch.1, ch.7, ch.9; Hill-Whittall ch.2).
- **One money source or one partner is a single point of failure** (Schreier ch.1, ch.10; Hill-Whittall ch.1, ch.8).
- **Marketing starts in pre-production.** Good reviews can't rescue a game nobody knows about (Hill-Whittall ch.1, ch.5).
- **Launch is a second design phase.** Players log more hours on day one than all of your testing did. Plan for that (Schreier ch.4; Chandler ch.20).
- **In a solo project the AI producer is the counterweight.** Big studios split creative ambition and budget control between two empowered roles. A solo dev has no one in the budget role, so the director takes that seat: costing ideas, enforcing finishing gates and protecting rest (Schreier ch.1, ch.3).

## Frameworks

| Framework | How to apply | When it fails |
|---|---|---|
| **Five volatility drivers** (Schreier Intro): interactivity, moving tech targets, unstable tools, unknown time-to-fun, fun not provable on paper | Explain to the boss why pre-production has no fixed end date. Gate staffing and money on playable proof | When it's used as an excuse never to commit to a production plan |
| **Iron Triangle** (Chandler ch.4, ch.14) | Every change request must name what it costs in time, money, scope or quality. The four ways to absorb creep: more time, more resources, cut secondary features, lower quality | When the boss "adds" without subtracting. Make the trade visible every time |
| **Five debts** (Keith ch.7): technical, art, design, production (unbuilt hours of content), optimization | Track all five at each milestone. Growing production debt plus unproven design debt means you aren't ready for production | When only bugs are counted, design debt stays hidden until beta |
| **Premortem + trigger register** (Keith ch.7, ch.10; Chandler ch.5) | Imagine the game failed a month after launch and list why. Rank risks by probability × impact. Give each top risk a trigger date and a pre-costed fallback. Details: [scope-and-risk.md](scope-and-risk.md) | When it's done once at the pitch and never reviewed again |
| **Peelable scope** (Schreier ch.6) | Ask for more time or money with tiers: +0 / +1 / +3 / +6 months, each with explicit cuts or sellable additions | When the ask is just "we need more time" |
| **Honest slice vs. smoke-and-mirrors** (Schreier ch.1, ch.5) | A slice is built in the real pipeline with shipping-quality assets, and it gives you a real cost-per-minute you can extrapolate | When a publisher milestone rewards spectacle over truth |
| **Sets of Done** (Keith ch.7): prototype → internal demo → external demo → deployable | Tag every feature with its target maturity so no one gold-plates prototypes or ships prototypes | When "done" means "works on my machine" |
| **Change-request flow** (Chandler ch.4) | Request → impact check → decide (slot in, swap, or expand) → publish → update plan | When requests reach the developer directly and skip the flow |

## How to do it

### A. Milestone pitfall review (every milestone, and every 4–6 weeks)

1. Gather evidence first: the current build, playtest notes, throughput against plan, burn against runway, and the public promises log.
2. Run the early-warning checklist below. Score each of the 15 patterns **Green** (no signs), **Yellow** (one sign) or **Red** (two or more signs, or a blocker).
3. For each Red, fill in a Pitfall Alert (format below). For each Yellow, add a trigger to the risk register.
4. Pick the single most dangerous pattern to fix first. Don't launch five rescues at once.
5. Report to the boss in plain language using [../protocol/reporting.md](../protocol/reporting.md). Log decisions in the decision log.
6. Run a blameless postmortem at every milestone and keep at most 5 lessons you will actually act on (Chandler ch.14).

### B. Pitfall Alert (deliverable format)

```
PITFALL ALERT: <pattern name>        Severity: Red / Yellow
Evidence:        <2-3 observable facts, with numbers>
If ignored:      <cost in weeks / money / quality / morale>
Root cause:      <one line>
Options:         1) <recommended> - cost, benefit
                 2) <alternative> - cost, benefit
                 3) <do nothing> - consequence
Recommendation:  <option + one-line reason>
Decision needed by: <date / trigger>
```

### C. Negotiating a cut or a delay

1. Measure first: remaining production debt (content hours × cost per unit from the tracer bullet, meaning a thin, fully finished sample of one content type) against actual throughput (Keith ch.10).
2. Build a peelable-scope table: tiers of time, what each tier ships, what each tier cuts, and the commercial impact (Schreier ch.6).
3. Cut in order of player value, remaining cost and dependency risk. A nearly finished feature may still block release if it breaks saves, accessibility, payment or core play. Test the smallest complete alternative (Schreier ch. 2).
4. Deliver bad news early, within the current release window, never as a surprise at a milestone (Keith ch.17; Chandler ch.8).
5. Never announce a new date until it is confirmed (Hill-Whittall ch.2).

### D. If a reboot is truly unavoidable

1. Get an explicit mandate from the boss to throw away sunk work, and state that cost openly.
2. Audit what can be salvaged (code, systems, assets) and cut only the real blockers (Schreier ch.2).
3. Re-plan story as flexible beats, not a locked script (Schreier ch.2).
4. Give the team immediate "80%-right" tasks so no one sits idle, plus one vision page and one showcase milestone 3–6 months out (Schreier ch.2).
5. Name one final decision-maker per area (Schreier ch.5, ch.7).

## Diagnose problems: failure-pattern table

**Scope and direction**

| Pattern | Early warning signs | Root cause | Countermeasure (prevention) | Director action when detected |
|---|---|---|---|---|
| **1. Scope creep and uncosted promises** | Backlog grows faster than it burns down. "Small" asks arrive mid-sprint. Public stretch goals or hour counts. Boss requests skip the change log | Ambition with nobody holding a veto. Promises priced before one real unit was built (Schreier ch.1, ch.7). Stakeholders going around change control (Chandler ch.4, ch.14) | Change-request flow. MVG budget where adding to one bucket means subtracting from another (Keith ch.10). Price any extra only after timing one real unit. No public hour counts (Schreier ch.9) | Freeze intake. Cost every open request. Present swap-or-cut options. Move mid-sprint ideas to the backlog unless the boss calls a formal reset (Keith ch.4) |
| **2. Late reboot or pivot** | Team can't describe the game the same way. Pillars don't say what gets cut. Story locked before gameplay. A late boss mandate to change the hero or plot (Schreier ch.8, ch.10) | Vision never locked in pre-production. Two people with final say. Leaving mechanics or story alone too late | Lock the premise and pillars before production. One final decision-maker per area. Story kept as movable beats (Schreier ch.2, ch.5) | Ask: is this a design flaw or a schedule flaw? (Schreier ch.6). Cost the reboot against finishing as-is. If rebooting, run Procedure D. Never ambush the team with raw cuts (Schreier ch.8) |
| **3. The 90% illusion (finishing gap)** | New features start while menus, options, endings, saves and settings stay unfinished. Estimates arrive as rolling "a few more months" (Schreier ch.3) | Hopping to fun new work. Boring "glue" work never scheduled. Ending work underestimated (Schreier ch.4) | Finishing milestones with objective exit criteria (Chandler ch.7). Glue tasks in every sprint. Buffer for the last 1% | Ban new features until the finish list is closed. Turn rolling estimates into one honest re-plan |

**Technology and pipeline**

| Pattern | Early warning signs | Root cause | Countermeasure (prevention) | Director action when detected |
|---|---|---|---|---|
| **4. Engine or tool rewrite mid-project** | "We should switch engines" after content exists. Core genre systems missing from the engine. Proven tech scrapped without ROI (return on investment). Frequent tool crashes (Schreier ch.5, ch.6, ch.9) | Engine picked without checking it fits the genre. Building tech alongside content. Custom engine with a micro-team (Hill-Whittall ch.1) | Audit engine fit in pre-production and decide before production (Keith ch.2: defer commitments, but not the engine choice). Buy rather than build tech for small teams (Hill-Whittall ch.1). See [../engine/engine-protocol.md](../engine/engine-protocol.md) | Demand a written ROI: engineer-weeks, risk, what it unblocks. Default answer: stay, and fix the specific gap with a timeboxed spike (ship / re-box / cut, Chandler ch.7) |
| **5. Slow iteration tools** | Edit-to-play measured in minutes, not seconds. Daily broken builds. Designers waiting on programmers to tweak numbers (Schreier ch.8; Keith ch.11) | Tools treated as overhead. No hot-reload or live-tuning UI. Merges done by hand | Hot-reload and an in-game tuning panel from day one. Automated nightly build. Track loop time daily (Keith ch.11) | Make the slowest step the next sprint's top fix. Every iteration-killing step is a bug. Stabilize tools before mass content (Schreier ch.8) |
| **6. Content pipeline can't feed the game** | First level or character takes several times its estimate. One stage piles up a queue. Assets look fine in the art tool but break in-game. Placeholder art blocks tuning | No tracer bullet. Pipeline steps with no owner. No WIP limit (work-in-progress cap). Metrics not locked (Keith ch.10; Chandler ch.14) | Tracer bullet to measure true cost (narrow production debt toward ±5%). Map the pipeline with one owner per step. Cap WIP. Make assets smaller (Keith ch.10) | Find the bottleneck and fix only that, then repeat (Keith ch.6). Re-scope content count to measured throughput. Test assets in-game on the target device |

**Fun and validation**

| Pattern | Early warning signs | Root cause | Countermeasure (prevention) | Director action when detected |
|---|---|---|---|---|
| **7. Core loop missing early** | Art or levels in production while the main verb isn't fun yet. Isolated, polished subsystems with no playable loop ("parts on the garage floor", Keith ch.14). Camera and controls unsettled (Schreier ch.2) | Skipping prototype and requirements work (Chandler ch.1). Pressure to look busy (Schreier ch.2) | Production gate: core loop fun with controller in hand on the weakest target device, metrics locked (Keith ch.10). Gray-box first | Stop content production. Go back to a short prototype loop on the core verb. Run the kill-gate: keep, pivot, or kill (Keith ch.2) |
| **8. Feature-complete but not fun** | Alpha checklist green but playtesters are bored. Scores flat. Reviews done in god-mode or with placeholder audio (Schreier ch.9) | Features judged alone, not by how they fit the loop. Fun never measured. Developer familiarity hides difficulty (Hill-Whittall ch.2) | Score fun at every review. Use a harmony filter: features must strengthen the loop or get cut (Schreier ch.2) | Run a focused weekly system lab on the weakest system: score it 1–10, tune, retest with the same group for about 4 weeks (Schreier ch.6). Cut features that slow the loop |
| **9. Fake vertical slice** | Demo built off-pipeline. Scripted beats hide broken AI. Slice can't be played hands-on. Team dreads anyone going off the demo path (Schreier ch.5, ch.6) | Milestones reward spectacle. Fear of showing honest roughness | Slice built only from shipping code and real assets, with cost per minute measured (Chandler ch.4). If it's fragile, a developer drives a closed-door demo (Schreier ch.1) | Re-label it as a "pitch prototype". Schedule a real slice before production green-light. Tell the boss what the demo does not prove |
| **10. Ignoring playtest data** | Devs explain away tester confusion. One loud tester drives changes. Long gaps since outsiders played. Testers asked to design the game | Ego, sunk cost, no recurring test schedule. Testers used as designers (Keith ch.15) | Recurring tests with target players. Devs watch silently. Publish raw notes (Keith ch.15; Chandler ch.15) | Fix repeated trends and ignore one-off outliers (Schreier ch.2). Separate usability findings (act on them) from feature wishes (filter them). Schedule a retest |

**People**

| Pattern | Early warning signs | Root cause | Countermeasure (prevention) | Director action when detected |
|---|---|---|---|---|
| **11. Crunch and burnout** | 7-day weeks. Late-night commits. Rising bug rate. Cynicism, isolation, lost objectivity near ship. Crunch spreads because others are seen crunching (Schreier ch.2, ch.3) | Scope not cut, so hours absorb the gap. Schedules built on 8 productive hours a day. Belief that crunch is required | Schedule 5–6 productive hours a day and no planned overtime (Chandler ch.7). Breaks between crunches. Hand off non-creative chores (Schreier ch.3) | Cut scope, don't add hours. If catch-up is needed, allow only modest weekday evenings and no weekends, then drop the lowest-priority item (Keith ch.4). Plan rest after milestones and after launch |

**Business**

| Pattern | Early warning signs | Root cause | Countermeasure (prevention) | Director action when detected |
|---|---|---|---|---|
| **12. Funding or runway mistakes** | Budget counts dev tasks only. Runway less than remaining production debt. Raising money while nearly broke. Crowdfunding total treated as cash in hand (Hill-Whittall ch.8) | No overhead, tax, legal or living-wage costs. Gross confused with net. Uncosted backer rewards | Full budget: people, tools, licences, legal and tax, marketing (Chandler ch.8). Monthly burn against runway. Raise before cash runs short (Hill-Whittall ch.8) | Recalculate runway now. Cut scope to fit, look at a bridge (contract work, Early Access only if the game is already playable, Chandler ch.1). Warn funders early |
| **13. Publisher or platform dependency** | One partner, one platform or one contract pays the bills. Unvetted partner. Contract takes IP or port rights. Design bent to a platform gimmick (Schreier ch.1; Hill-Whittall ch.2) | Desperation deals. No diversification | Vet partners through other developers. Keep IP and port rights. Itemize the partner's duties (Hill-Whittall ch.2; Chandler ch.9). Diversify income (Hill-Whittall ch.1) | Model the "partner walks away" scenario. Start a second revenue line or partner conversation. Escalate contract red flags to the boss with legal review |
| **14. Marketing too late** | No store page, mailing list or community by mid-production. No one-line hook. First press contact at launch (Hill-Whittall ch.1, ch.5) | "Build it and they'll come." Marketing seen as a launch task | Write the hook and target audience in pre-production. Grow a community hub early (Hill-Whittall ch.4, ch.5). A store page from the first public beat (industry practice) | Route to `game-business` for a launch plan immediately. Consider moving the date rather than launching unseen |

**Launch and after**

| Pattern | Early warning signs | Root cause | Countermeasure (prevention) | Director action when detected |
|---|---|---|---|---|
| **15. Post-launch firefighting** | No hotfix plan. Crash and server issues met with vague error messages. Patches bundle new features with fixes. Team decisions driven by forum noise | No launch buffer. Polish and compliance left to the end (Hill-Whittall ch.3). Launch treated as the finish line (Schreier ch.4) | Release checklist and known-issues list (Chandler ch.14, ch.20). Rollback plan and loud failure alerts (Keith ch.22). Book post-launch recovery before promising ports or patches (Schreier ch.3) | Use the emergency lane: hotfix critical crashes only (Chandler ch.20; Keith ch.22). Give clear cause and ETA messages (Schreier ch.4). Check complaints against telemetry. Run a blameless incident review |

## Checklist: early-warning review at each milestone

Run the whole list at every milestone. ★ marks the items that matter most at that stage.

**Vision and scope**
- [ ] Can the boss, the team and the AI state the game identically in one sentence? (★ concept/prototype)
- [ ] Do the pillars say what gets cut?
- [ ] Has every change since the last review gone through the change log, with a named trade-off?
- [ ] Are public promises (dates, features, hours, rewards) listed and costed?
- [ ] Is backlog growth lower than throughput?

**Core loop and fun**
- [ ] Is the core loop fun with controller in hand, on the weakest target device? (★ before production gate)
- [ ] Are movement and level metrics locked before mass content?
- [ ] Have target players outside the team played this build since the last milestone?
- [ ] Are repeated playtest trends logged with actions taken?
- [ ] Is the latest fun score flat or falling? (If yes, schedule a system lab.)

**Demo honesty**
- [ ] Is every demo or slice built from shipping code and real-pipeline assets? (★ vertical slice)
- [ ] Do we have a measured cost per minute or per level from the slice?

**Tech and pipeline**
- [ ] Is edit-to-play time measured, and has it held steady or improved?
- [ ] Is there a working build available today?
- [ ] Is there any proposal to switch engine or rewrite core tech? (If yes, demand an ROI memo.)
- [ ] Is production debt measured with a tracer bullet, and does it fit the runway? (★ production gate)
- [ ] Is one named owner assigned to each pipeline step, with a WIP cap on each queue?

**Finishing**
- [ ] Are menus, settings, saves, endings and onboarding scheduled, not deferred? (★ alpha)
- [ ] Is there an integration and bug buffer before each external milestone? (★ alpha/beta)
- [ ] Is platform compliance and certification built in during production, not at the end?

**People**
- [ ] Is anyone working 7-day weeks, or has anyone done so for more than a short burst?
- [ ] Is rest booked after this milestone and after launch?
- [ ] Have non-creative chores (legal, ports, PR, store admin) been offloaded or scheduled?

**Business**
- [ ] Does runway in months exceed the remaining plan, with buffer? (★ every review)
- [ ] Does the budget include overhead, tax, legal, marketing and living costs?
- [ ] Does more than one income source or partner option exist?
- [ ] Have contract terms (IP, port rights, payment timing, partner duties) been reviewed?

**Market and launch**
- [ ] Do the hook, target audience, store page and community hub exist? (★ by vertical slice)
- [ ] Is the press and creator list being built, with a demo plan? (★ beta)
- [ ] Are a hotfix plan, rollback, known-issues list and support messages ready? (★ release candidate)
- [ ] Is the announced date confirmed, not just hoped for?

## Numbers and rules of thumb (heuristics, not laws)

| Heuristic | Use | Source |
|---|---|---|
| Sustained ~60-hour weeks drop below 40-hour output by about week 5 | Argue against crunch with data | Keith ch.16 |
| Plan 5–6 productive hours per 8-hour day; schedule no overtime | Realistic scheduling | Chandler ch.7 |
| Late changes cost 10×+ what early changes cost | Justify locking direction early | Keith ch.12 (citing Boehm) |
| Studios often build 2–3× the assets they ship | Cost of skipping the core-loop gate | Keith ch.2, ch.13 |
| Five minutes saved on twelve daily exports frees up to one hour per day | Count the fraction that actually blocked work. Recheck throughput | Adapted from Keith ch. 11 |
| One reported comparison: 10–15 s vs 10–30+ min iteration loops (~100× worse) | Shows the stakes of tool latency | Schreier ch.8 |
| Tracer bullets narrow production-debt estimates from ~±20% to ~±5% | Production-gate confidence | Keith ch.10 |
| Risks materialize at different rates across projects | Track exposure and the earliest observable trigger for each major risk | Keith ch. 10 |
| Plan ~3 weeks for integration and bug debt before external milestones | Avoid hidden slips | Chandler ch.4 |
| New hires need ~2–3 months to ramp | Why late hiring rarely rescues a date | Chandler ch.10 |
| Crowdfunding receipts can be reduced by fees, taxes, fulfillment and failed payments | Model the actual payout and delivery obligations | Schreier ch. 7 |
| A "99% done" game can take months more to ship | Reserve a finishing buffer | Schreier ch.4 |
| Dropping a low-priority item in about 1 of 4 sprints is healthy; 0% suggests padded estimates | Calibrate commitments | Keith ch.4 |
| Keep postmortem lessons to ≤5 actionable items | Lessons that get adopted | Chandler ch.14 |
| Start outreach ≥2 months before launch (book minimum); current practice starts building wishlists and community much earlier | Marketing timing | Hill-Whittall ch.5; (industry practice) |

## Genre notes

| Genre / context | Pattern most likely to bite | Guidance |
|---|---|---|
| Open world / large RPG | Scope creep, filler, combinatorial bugs | Cut fetch-style filler early. Size the map at real travel speed. No public hour counts (Schreier ch.9) |
| Online / multiplayer | Post-launch firefighting, tech rewrite | Prove netcode early, or cut multiplayer from 1.0 for small teams. Plan for traffic forecasts being wrong. Use clear error messages (Schreier ch.3, ch.4) |
| Narrative / cinematic | Late reboot | Plan story as beats, never a locked script before gameplay. Hook companions or characters in early enough to test them (Schreier ch.2, ch.6) |
| Systemic / sandbox | Funding | Best fit for Early Access, but only with a working core loop (Hill-Whittall ch.8) |
| Crowdfunded niche game | Uncosted promises | Set the goal for the MVP. Make stretch goals cheap swaps, not new campaigns (Schreier ch.7; Hill-Whittall ch.8) |
| Solo cozy or small-scope game | Burnout, 90% illusion | Keep art scope solo-sized. Freeze art rework once your skill plateaus. Use finishing gates and take breaks (Schreier ch.3) |
| New hardware or platform-feature-driven game | Platform dependency | Don't build a design around an unproven platform gimmick (Schreier ch.1; Keith ch.23) |

## Pitfalls (for the director itself)

- **Crunch fatalism.** Some studio cultures treat crunch as the price of greatness. Treat that as reporting, not best practice (Schreier ch.2 vs. Keith ch.16).
- **Overcorrecting.** After a rushed failure, teams often bloat the next plan, and after a hit they cling to the old formula. Separate schedule damage from design flaws (Schreier ch.4, ch.6).
- **Crying wolf.** Flagging every Yellow as a crisis numbs the boss. Escalate Reds. Log Yellows as triggers.
- **Checklist theatre.** Green boxes with no build evidence. Every check must point to a build, a number or a playtest.
- **Hiding bad news in slices.** Never send "a few more weeks" updates one after another. Give one honest re-plan (Schreier ch.3).
- **Fixing everything at once.** Pick the worst constraint, fix it, then re-check (Keith ch.6).
- **Copying a hit's design to rescue a struggling game.** Pivots must stay original. Take principles from other games, never their content (see the non-negotiables in [../SKILL.md](../SKILL.md)).
- **Weaponizing metrics.** Throughput and velocity are for forecasting, not quotas (Keith ch.9).

## Related modules

- [milestones.md](milestones.md): gate definitions and exit criteria referenced here
- [agile-iteration.md](agile-iteration.md): sprints, Kanban, iteration-speed setup
- [scope-and-risk.md](scope-and-risk.md): risk register, change control, cutting scope
- [roles-and-handoffs.md](roles-and-handoffs.md): single decision-makers, ownership of pipeline steps
- [../protocol/acceptance.md](../protocol/acceptance.md): self-review before delivery
- [../protocol/reporting.md](../protocol/reporting.md): how to deliver a Pitfall Alert to the boss

## Sources

- Jason Schreier, *Blood, Sweat, and Pixels* (2017): primary source for failure patterns, reboots, crunch, tools velocity, funding and publisher risk.
- Clinton Keith, *Agile Game Development: Build, Play, Repeat*, 2nd ed. (2021): debts, production gates, iteration speed, crunch data, playtesting, live-ops incident handling.
- Heather Maxwell Chandler, *The Game Production Toolbox* (2020): risk assessment, change control, scheduling, budgeting, launch and live operations.
- Richard Hill-Whittall, *The Indie Game Developer Handbook* (2015): small-studio mistakes, tech choice, marketing timing, funding and publisher terms.

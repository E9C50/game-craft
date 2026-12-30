# Mobile Launch: Soft Launch, ASO, User Acquisition, Virality

[Frameworks](#frameworks) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Estimates](#numbers-and-rules-of-thumb) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources) · [Current requirements](#verify-current-store-requirements)

This module helps the agent plan a mobile launch, mostly for F2P games but also for premium ones. It covers what a soft launch must prove and in what order, how to pick test markets, how to optimize the store listing (ASO), how user-acquisition economics work (CPI/eCPA vs. LTV, organic vs. paid, creative testing), how much virality can realistically do, and how privacy changes limit attribution. The books cover the economics and the logic of staged validation. Structured modern soft-launch practice and the privacy landscape are labeled **(industry practice — verify)**. Store policies, fees, privacy frameworks and ad-platform tooling change often, so confirm specifics in the current Apple App Store and Google Play developer documentation. Designs, icons and ad creatives must be original. Study other games only for principles.

## Key ideas

- **Retention first, then virality, then revenue, then scale.** Validate in stages, and don't scale a stage before the previous one passes (Croll & Yoskovitz ch.14, ch.20 "Empathy → Stickiness → Virality → Revenue → Scale"; Fields ch.7 ARM loop).
- **Don't pour paid users into a leaky bucket.** Buying installs before retention works wastes cash and first impressions (Seufert ch.7–8; Fields ch.5, ch.7; Croll & Yoskovitz ch.16).
- **Paid UA works only when LTV beats acquisition cost, with a margin.** Use net LTV (after store fees and tax) and keep a buffer for forecast error (Croll & Yoskovitz ch.21, ch.24; Seufert ch.5; Holiday pt.III).
- **LTV > CPA is a campaign rule, not proof of profit.** It ignores cash-flow lag, salaries and overhead (Seufert ch.5).
- **Small studios start with a structural disadvantage in paid mobile UA.** Incumbents have more data and volume, and the traffic for sale is skewed toward low-value users ("adverse selection"). Lead with organic, niche and creative strength (Seufert ch.8).
- **Virality is designed into the core loop, not bolted on.** Collaborative, competitive or communicative loops beat invite spam. Nagging invites signal low quality (Seufert ch.7; Fields ch.8, ch.6).
- **The store listing is a conversion machine.** Icon, first screenshots and the first line of copy do most of the work. Test them like features (Hill-Whittall ch.4; Seufert ch.8; Dreskin ch.8).
- **Never ship broken to the broad store.** Bad early ratings depress discovery, and recovery is slow. Hold a rating floor (Fields ch.7, ch.9; Seufert ch.8).
- **Attribution is now partial.** Privacy frameworks limit user-level tracking. Plan measurement around aggregated data and experiments (industry practice — verify; Seufert ch.8 on the "opaque data moat").

## Frameworks

### Staged soft launch (gates)
The books provide the stage logic (Croll & Yoskovitz ch.20 Table 20-1 game row; Fields ch.5, ch.7). The phase names and geo practice are **industry practice — verify**.

| Phase | Question | Primary signals | Gate to pass (set numbers before starting) |
|---|---|---|---|
| 0. Closed test | Does it run, and is it fun? | Crash-free sessions, load time, playtest observation | No blockers. The core loop is fun for target players who weren't coached (Holiday pt.II "LA Car Test") |
| 1. Technical | Is it stable at scale on real devices? | Crash rate by device, load and install time, server stability, first-session funnel | Stability and performance targets met on low-end target devices (Seufert ch.3 on device segmentation) |
| 2. Retention | Do players come back? | D1/D7/D28 cohort curves, tutorial funnel, session length and frequency | Retention curve flattens and hits genre-appropriate targets (Seufert ch.4; Croll & Yoskovitz ch.10) |
| 3. Monetization | Do they pay or watch ads, and at what value? | Conversion, ARPDAU, ARPPU, first-purchase SKUs, early LTV projection | Projected net LTV exceeds expected acquisition cost with buffer (Croll & Yoskovitz ch.21) |
| 4. Scale test | Does it hold up under paid volume? | CPI trend as spend rises, ROAS by day, creative fatigue | CPI stays below what LTV supports as volume grows (Fields ch.7 "carrying capacity") |
| Global launch | — | All of the above, plus featuring and press readiness | Go/no-go review |

- **Gate discipline:** write a "line in the sand" target for each phase before you see the data (Croll & Yoskovitz ch.6). Don't lower a gate after the fact just to pass (Croll & Yoskovitz ch.15, ch.19).
- **Order matters:** a monetization test on users who don't return gives noise. Fix the D1 cliff before tuning the store (Seufert ch.4; Croll & Yoskovitz ch.10).
- **Exception:** multiplayer and social games need enough players seeded to test retention fairly (Croll & Yoskovitz ch.16).
- **Speed vs. polish:** Fields records disagreement between "ship and fix later" and "never launch unfinished" (ch.4 vs. ch.9). **Synthesis:** iterate fast in small soft-launch markets, and require polish before broad exposure.

### Churn windows (Croll & Yoskovitz ch.10, citing Keith Katz; Seufert ch.4)
| Drop at | Usually means | Look at |
|---|---|---|
| Tutorial / first session | UX friction, slow load, permissions asked too early | Event-by-event onboarding funnel (Seufert ch.8; Fields ch.4 "easy start") |
| End of funnel → D1 | Store or ad promise doesn't match the game | Ad creative vs. actual gameplay, store screenshots (Seufert ch.4) |
| D7 | Not enough depth, balance stalls | Progression pacing, difficulty spikes, economy |
| D28/D30 | Thin long-term content or live ops | Event calendar, social systems, endgame ([04-live-ops.md](04-live-ops.md)) |

### UA economics
- **CPI = spend / installs. eCPA = spend / (paid + viral installs) = CPA / (1 + k)** (Seufert ch.8). Seufert recommends bidding against eCPA rather than inflating LTV with assumed virality, which leads to overbidding.
- **Viral-adjusted CAC:** each paid user brings 1 + k + k² + … users in total (Croll & Yoskovitz ch.21).
- **Safe ratio:** keep CAC at or below about a third of CLV to absorb lagging churn and forecast error (Croll & Yoskovitz ch.21).
- **Net, not gross:** subtract store fees and taxes from revenue before comparing with CPI (Croll & Yoskovitz ch.24; fee levels vary by program and region, verify current terms).
- **Carrying capacity:** CPI rises as you exhaust the cheapest, most interested audience, so scale until the spread (LTV − eCPA) closes (Fields ch.7; Seufert ch.8).
- **Premium mobile caveat:** paid UA rarely pays back for paid-upfront mobile games. Rely on featuring, press, creators and organic search (Croll & Yoskovitz ch.24). See [02-premium-games.md](02-premium-games.md).
- Formulas and LTV methods are covered in detail in [05-kpis-and-metrics.md](05-kpis-and-metrics.md).

### Organic vs. paid
| Source | Strength | Weakness |
|---|---|---|
| Store search (ASO) | Free, high intent | Slow, depends on ratings and relevance (Seufert ch.8) |
| Editorial featuring | Large spike | Can't be controlled, fickle traffic. Prepare to retain it (Holiday pt.III; Croll & Yoskovitz ch.10) |
| Word of mouth / inherent virality | Highest-quality users, highest retention | Hard to track or force (Seufert ch.7; Croll & Yoskovitz ch.17) |
| Creators / short video | Reach plus trust | Results vary. Needs clip-friendly moments (industry practice) |
| Paid UA | Scalable, controllable | Adverse selection, rising CPI, attribution limits (Seufert ch.8) |
| Cross-promotion | Near-zero cost | Often just moves users between your games. Check that combined LTV rises (Seufert ch.8; Fields ch.7) |

### Virality types (Croll & Yoskovitz ch.17; Seufert ch.7)
- **Inherent:** sharing is part of play (co-op, competing with friends, sending items). Best retention.
- **Artificial:** invites with incentives. Treat this as a cost of acquisition. Keep the incentive below CPI (Fields ch.7). Lower retention.
- **Word of mouth:** organic talk. Highest conversion, can't be tracked.
- **K-factor = invites per user × acceptance rate.** Above 1 means exponential growth, rare and temporary. Most games sit well below 1, where virality amplifies paid and organic installs rather than replacing them (Croll & Yoskovitz ch.17; Fields ch.7; Seufert ch.7).
- **Cycle time matters as much as k:** a faster loop compounds dramatically (Croll & Yoskovitz ch.17).
- **Saturation:** growth bends into an S-curve as networks fill up (Seufert ch.7).
- **Equal strata:** recruits must be able to play meaningfully with the people who invited them. Steep level gaps kill invites (Fields ch.8).

## How to do it

### Procedure A: Pre-soft-launch readiness
1. Instrument the minimum metrics (retention, monetization, engagement, virality) before any external build. Data you didn't log is lost forever (Seufert ch.2, ch.4).
2. Define DAU, "new user", churn window and conversion denominators in writing (Seufert ch.2; Fields ch.5). Exclude ad viewers from payer conversion (Seufert ch.4).
3. Make the game tunable from the server (remote config, feature flags) so it can change without a client update (Fields ch.7; Croll & Yoskovitz ch.16).
4. Check telemetry against external receipts (Fields ch.5, ch.7).
5. Set numerical phase gates from matched cohorts, cost structure and a stated risk tolerance. Document the uncertainty. Historical genre averages need new evidence before use.
6. Run privacy and compliance checks: consent flows, store privacy disclosures, children's rules if relevant (industry practice — verify; see [10-ethics-and-compliance.md](10-ethics-and-compliance.md)).

### Procedure B: Choose test markets
Selection logic (the principle comes from Fields ch.4 and ch.6 on market tiers. The specific practice is industry practice — verify current choices):
1. **Representative behavior:** pick markets whose players act like your launch markets (language, device mix, genre taste, spending culture).
2. **Cost split:** use **cheaper-CPI markets for the technical and retention phases**. They give volume for less money. Use **markets resembling your highest-value targets for monetization tests**, because LTV and CPI differ greatly between market tiers (Fields ch.4: top-tier English markets have high LTV and high CPI, other markets lower on both).
3. **Isolation:** prefer markets with limited press and social spillover into your main launch markets, so early flaws don't define the game.
4. **Localization:** test in a language you'll ship. Localization tends to lift results (Fields ch.5–6 *Ravenwood Fair* case).
5. **Device realism:** include the low-end devices your audience actually uses (Seufert ch.3).
6. Document why each market was chosen, its gate metric, and its budget.

### Procedure C: Soft-launch operating loop
1. First consider organic or existing opt-in cohorts. Where research spend is justified, set the market, hypothesis, explicit budget and stop conditions. Paid acquisition requires authorization.
2. Read cohorts by install date, version, source and spender tier. Never blend old and new cohorts (Croll & Yoskovitz ch.2; Fields ch.5).
3. Ask narrow questions ("Where do new players drop in the tutorial?") rather than looking at dashboards with no question (Fields ch.7; Seufert ch.4).
4. Separate a small safety rollout from an adequately powered experiment. Keep a record of eligibility, randomization, guardrails, maturity and exposure.
5. Ship a focused update on a steady cadence and keep a written log of hypotheses and results (Croll & Yoskovitz ch.10 Wooga weekly cadence).
6. Use the baseline, decision cost and smallest useful effect to plan sample size. A historical round number cannot establish significance. See [experiment planning](09-analytics-and-ab-testing.md).
7. Hold a go / iterate / pivot / kill review at each gate. When results stall, consider aiming the existing game at a different segment, platform or business model before adding features (Croll & Yoskovitz ch.18).

### Procedure D: ASO basics
| Element | Guidance |
|---|---|
| Icon | Readable when tiny, no words, competitive beside chart leaders, no "FREE/SALE" badges. Test it beside the top genre games (Hill-Whittall ch.4; Dreskin ch.8) |
| Title / subtitle | Name plus a clear genre or benefit keyword. Check name collisions and truncation (Dreskin ch.3; Hill-Whittall ch.4) |
| Keywords | Use the keyword fields where the store offers them, without repeating words already in the title. Field rules differ by store (Hill-Whittall ch.4; verify current limits) |
| First screenshots / video | Most people never scroll. The first frames must show the core verb and the fantasy. Captions should state benefits (Dreskin ch.8) |
| Description line 1 | Hook first. Only the opening is visible before truncation (Dreskin ch.6, ch.8) |
| Copy consistency | Use the same tone and terms across ads, store and onboarding. Mismatched promises lower conversion (Seufert ch.8) |
| Ratings | Use permitted native review flows at a neutral pause. Keep the request optional. Avoid incentives, sentiment screening and selective routing of satisfied users. Check current store rules |
| Testing | Test one theme with 1–3 variants. Roll the winning wording out everywhere (Seufert ch.8). Use store-native listing experiments and custom product pages where available (industry practice — verify) |

### Procedure E: Creative testing pipeline (industry practice, built on Seufert ch.8 and Fields ch.7)
1. Brainstorm several distinct **concepts** (hooks), not just variations of one ad.
2. Produce cheap versions first: short gameplay captures, playable moments, different openings.
3. Test concepts for click-through, install rate and, most importantly, **downstream retention and payer quality** per creative. A cheap install that churns on D1 is not a win (Seufert ch.4).
4. Scale the winners. Refresh constantly, because creatives fatigue and CPI rises as audiences saturate (Fields ch.7).
5. Ads must show the real game. Misleading creatives cause the D1 cliff and policy problems (Seufert ch.4; industry practice — verify ad platform policies).

### Procedure F: Global launch sequence
1. All gates passed. Server load tested with autoscaling and failover (Fields ch.4, ch.7).
2. Store listings localized. Featuring pitch submitted through official developer channels well ahead (verify current lead times).
3. Press, creator and community beats aligned to launch week ([08-marketing-and-community.md](08-marketing-and-community.md)).
4. UA ramp planned by market tier with daily spend caps and stop-loss rules (Seufert ch.6, ch.8).
5. Live-ops calendar for the first 4–8 weeks ready ([04-live-ops.md](04-live-ops.md)).
6. Customer support tools (account lookup, item grants, crash logs), profanity filters and anti-cheat live on day one (Fields ch.4, ch.7).
7. Daily war-room review: crashes, ratings, retention by source, CPI and ROAS, payments.

### Privacy and attribution (industry practice — verify current platform documentation)
- Major mobile platforms now restrict user-level cross-app tracking without consent. Attribution relies more on aggregated, delayed, privacy-preserving reporting, on modeling, and on experiments such as geo holdouts.
- **Consequences for planning:** per-campaign LTV is less certain, so keep larger safety margins on CAC vs. LTV. Put more weight on creative quality, store conversion and organic signals. Treat "how did you hear about us?" surveys and period-over-period lift as directional evidence (Seufert ch.8 on measuring non-attributable media).
- Acquisition quality is uncertain at purchase. Compare matched cohorts over the same horizon and report what attribution cannot distinguish (Seufert, ch. 8).
- Never collect or share data beyond what consent and store policies allow. Children's audiences carry extra legal rules ([10-ethics-and-compliance.md](10-ethics-and-compliance.md)).

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Large drop inside the tutorial | Friction, slow load, early permission or signup walls | Delay signup until after the fun, cut steps, aim for play within about a minute of opening (Fields ch.4; Seufert ch.8) |
| Tutorial completes, D1 low | Mismatch between ad or store and the game, weak core hook | Align creative and listing with real gameplay, revisit the core loop (Seufert ch.4) |
| D1 fine, D7 collapses | Shallow progression, difficulty spike, economy stall | Pacing and depth fixes (Croll & Yoskovitz ch.10) |
| Good retention, low conversion | Store hidden, no compelling first purchase, value unclear | Starter offer review, first-purchase analysis ([03-f2p-monetization-design.md](03-f2p-monetization-design.md); Seufert ch.4) |
| ARPDAU falling, retention flat | Value of paid items eroding | Audit catalog and pricing (Seufert ch.4) |
| CPI rising fast as spend scales | Saturation, creative fatigue | Refresh creatives, broaden markets, cap spend at carrying capacity (Fields ch.7) |
| High virality, weak retention | Leaky bucket | Pause paid UA. Fix retention first (Seufert ch.7) |
| Ratings dropping after an update | Regressions, load times, jarring changes | Roll back or hotfix. Benchmark load times every patch (Fields ch.7; Seufert ch.8) |
| Soft-launch numbers won't converge | Mixed cohorts, too many changes at once, small samples | Isolate cohorts, one change per test, longer windows (Croll & Yoskovitz ch.2; Fields ch.7) |
| Ad-reported installs ≠ store numbers | Attribution limits, modeled data | Reconcile with store consoles and receipts. Use lift tests (industry practice) |

## Checklist

- [ ] Minimum metrics instrumented. Metric definitions written. Telemetry reconciled with receipts.
- [ ] Remote config and feature flags working. One-button deploy or rollback.
- [ ] Phase gates (technical, retention, monetization, scale) set as numbers before the test.
- [ ] Test markets chosen with written rationale (representativeness, cost, isolation, language, devices).
- [ ] Cohorts read by install date, source and version, never blended.
- [ ] Net LTV (after fees and tax) projected per segment. CAC target includes a safety buffer.
- [ ] Creative testing judges retention and payer quality, not just CPI.
- [ ] Icon, first screenshots and description line 1 tested. Keywords set. Copy consistent with ads and onboarding.
- [ ] Review prompts are optional, neutral and compliant with the current platform flow. No incentives or review gating.
- [ ] Privacy consent, store data disclosures and child-safety rules checked against current docs.
- [ ] Servers load tested. Support tools, moderation and anti-cheat live.
- [ ] Live-ops calendar for the first weeks ready. Featuring pitch submitted.
- [ ] Go/no-go meeting held, and the decision recorded.

## Numbers and rules of thumb
These are heuristics. The books' dollar benchmarks from 2011–2013 are dated, so replace them with current genre data.
- **Acquisition sensitivity.** Compare the cost per new customer against conservative same-cohort contribution over the actual payback window. No single ratio establishes safety.
- **Net revenue:** subtract store fees and tax before any LTV vs. CPI comparison. Gross-LTV bidding loses money (Croll & Yoskovitz ch.24).
- **First generation only.** For k incremental referred users per paid user, cost per acquired user is paid acquisition cost per user / (1 + k). Deduplicate and verify incrementality before attributing a discount.
- **Retention.** Use separate scenarios for each horizon. Check exact-day definitions and maturity. Do not infer one week by dividing another by two.
- **Payer share.** Use eligible cohorts with a declared purchase horizon. Stress-test a lower rate and costlier support before committing funds.
- **Pre-scale check.** Plan representative mature cohorts with precision appropriate to the spend decision. Test retention, cost, support and uncertainty together.
- **Test split.** Choose the allocation, sample requirement and horizon for the primary outcome independently of a technical safety rollout.
- **Friction.** Identify which step loses players and why. Preserve consent, age-appropriate controls, safety checks and accessibility.
- **CPI inflation:** Fields observed CPI rising as audiences saturate (about 10% per additional 100k players in his example, ch.7). Use this to understand the shape of the curve, not as a forecast.
- **Rating floor:** keep a high store rating (Fields cites at least 4 stars, ch.9). Don't expose broken builds broadly.
- **Copy tests:** one theme plus 1–3 variants. Expect small lifts (Seufert ch.8).

## Genre notes

| Genre | Mobile launch guidance |
|---|---|
| Casual puzzle | Huge scale needed. The ad/IAP mix matters. Session-1 clarity matters most. Social gates and level-drop cadence (Seufert ch.1; Fields ch.2) |
| Hybrid / hyper-casual | Creative testing is the core skill. Ad monetization usually central (industry practice — verify) |
| Midcore RPG / strategy | Higher LTV supports higher CPI. Longer soft launch to validate the D28+ economy and live ops (Croll & Yoskovitz ch.24; Fields ch.8) |
| Multiplayer / PvP | Seed liquidity before testing retention. Fairness for non-payers matters (Croll & Yoskovitz ch.16, ch.24; Fields ch.9) |
| Async social / word games | Inherent virality via turns. Push reminders done respectfully (Fields ch.2) |
| Premium mobile | Paid UA rarely pays back. Pursue featuring, press, creators and organic search. Hold the launch price, then discount strategically (Croll & Yoskovitz ch.24; Hill-Whittall ch.2) |
| Kids / family | Strict privacy and ad rules. Avoid ads and manipulative virality (Hill-Whittall ch.6; see [10-ethics-and-compliance.md](10-ethics-and-compliance.md)) |

## Pitfalls
- Scaling UA before retention flattens (Seufert ch.7; Fields ch.5).
- Bidding on gross or virality-inflated LTV (Croll & Yoskovitz ch.24; Seufert ch.8).
- Blending incentivized, paid and organic cohorts (Croll & Yoskovitz ch.10).
- Changing many variables at once, then swinging back and forth (Fields ch.7).
- Lowering gates after the fact to justify a launch (Croll & Yoskovitz ch.15).
- Forced invites, auto-posting and incentivized ratings undermine trust. Remove them and check current distribution terms before proposing an alternative.
- Misleading ad creatives that show a different game.
- Blaming "traffic quality" instead of fixing retention and monetization (Seufert ch.8).
- Launching globally without a live-ops pipeline, support tools or moderation (Fields ch.4).
- Copying a hit's icon or ads. Take the principle (clarity, a clear hook) and make original assets.
- Quoting fees, privacy rules or store limits from memory instead of current docs.

## Related modules
- [03-f2p-monetization-design.md](03-f2p-monetization-design.md): economy and offers validated in soft launch
- [04-live-ops.md](04-live-ops.md): post-launch event cadence
- [05-kpis-and-metrics.md](05-kpis-and-metrics.md): retention, LTV, CAC formulas
- [09-analytics-and-ab-testing.md](09-analytics-and-ab-testing.md): experiment design and sample sizes
- [10-ethics-and-compliance.md](10-ethics-and-compliance.md): privacy, minors, ad and virality ethics
- [06-steam-launch.md](06-steam-launch.md), [08-marketing-and-community.md](08-marketing-and-community.md)
- [../checklists/launch-readiness.md](../checklists/launch-readiness.md), [../templates/launch-plan.md](../templates/launch-plan.md)

## Sources
- Eric Benjamin Seufert, *Freemium Economics* (Morgan Kaufmann, 2014)
- Tim Fields, *Mobile & Social Game Design: Monetization Methods and Mechanics*, 2nd ed. (CRC Press, 2014)
- Alistair Croll & Benjamin Yoskovitz, *Lean Analytics* (O'Reilly, 2013)
- Ryan Holiday, *Perennial Seller* (Portfolio, 2017)
- Joel Dreskin, *A Practical Guide to Indie Game Marketing* (CRC Press, 2016)
- Richard Hill-Whittall, *The Indie Game Developer Handbook* (Focal Press, 2015)
- Current practice: Apple App Store and Google Play developer documentation (verify policies, privacy frameworks, listing experiments)

## Verify current store requirements

Inspect [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), [Google Play policy center](https://support.google.com/googleplay/android-developer/topic/9858052?hl=en) and the applicable release console. Record country, program, distribution path, data safety disclosures, billing, ratings, testing tracks, review state and evidence date. A rollout plan does not authorize ads or submission.

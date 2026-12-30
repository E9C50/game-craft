# Business Model Selection

[Frameworks](#frameworks) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Estimates](#numbers-and-rules-of-thumb) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

Use this module when the boss asks "premium or free-to-play?", when a new concept needs a revenue plan, or when an existing project's model looks wrong. It helps the agent pick among premium, premium + DLC/expansions, early access, F2P (IAP, ads, hybrid) and subscription/service models; check that the team can actually run the chosen model; and spell out how that choice reshapes pacing, progression, economy and content plans. The deliverable is a business model memo ([template](../templates/business-model-memo.md)). The model is a design decision, not a late marketing decision.

## Key ideas

- **Test the business model before locking scope.** A change of model can change progression, service commitments, support and player expectations. Price a migration and protect existing purchases before proposing a switch.
- **Cost to replicate a file differs from cost to serve a player.** Estimate marginal hosting, support, content, licensing and compute. Test whether the contribution from the whole audience covers both fixed and recurring costs (Luton ch. 1, Seufert ch. 1).
- **Free entry removes the initial price decision.** Installation size, account creation and a slow first session can still reduce uptake. Measure each step (Luton ch. 1).
- **Offer a clear choice.** A fair free route and transparent optional additions can serve different preferences. Avoid inferring ability to pay or tailoring the same price by vulnerability.
- **Revenue concentration is a risk.** Test the model with a lower payer share and with the largest contributors removed. Protect the experience of every participant, including people who spend nothing (Seufert chs. 3 and 6).
- **Retention before monetization.** Weak retention breaks every revenue metric that follows from it. Prove the game is sticky first, then virality, then revenue, then scale. Never buy users into a leaky game (Seufert ch.4, ch.7; Croll & Yoskovitz ch.14, ch.16; Luton ch.2).
- **F2P and subscriptions are services, not products.** They need analytics, live ops, steady content and always-on reliability. If the team can't run a service, it can't run these models (Luton app.C; Seufert ch.1–2).
- **The shape of the content points to the model.** Finite, authored, story-driven games cap how much a player can spend, which suits premium or episodic models. Systemic, social or competitive games with endless repeat play suit F2P, service or expansion models (Luton ch.3; Croll & Yoskovitz ch.24).
- **Discounts affect expectations.** Model how an introductory or permanent change affects price perception, platform cooldowns and access for prior buyers. Verify current terms before recommending a calendar.
- **Trust is the long-term asset.** Predatory monetization or abandoning a game burns goodwill for good and kills long-tail revenue in any model (Holiday pt.IV).
- **A "model" is really several choices combined.** Selling tactic (free trial, freemium, upfront), revenue source (purchase, IAP, ads, subscription) and delivery (product or service) are separate dials. Decide each one on purpose (Croll & Yoskovitz ch.7).

## Frameworks

### 1. Engagement × loyalty matrix (Croll & Yoskovitz ch.24)
Place the game by expected play frequency and by how long players stay (about a 90-day horizon).

| | Low loyalty (players finish and leave) | High loyalty (players stay for months) |
|---|---|---|
| **High frequency** | Per-episode or per-completion pricing, then promote the next title | Live service: IAP, subscription, ads, ongoing DLC |
| **Low frequency** | Upfront premium price | Premium + expansions, upsells, referrals |

*Apply:* use it as the first sort, then run the gates below. *Fails when:* the team guesses frequency and loyalty without playtest data. Treat the placement as a hypothesis to check in prototype or soft launch.

### 2. Freemium viability gates (Croll & Yoskovitz ch.23; Seufert ch.1)
Evaluate the following conditions for an ongoing free service. A material unknown needs an evidence plan. A failed condition needs a remedy or a different model.
1. The expected contribution covers realistic per-player hosting, support and compute costs.
2. Players can experience the promised value with appropriate onboarding.
3. Free feels trustworthy. The free game is complete, not a crippled demo (Seufert ch.1).
4. Meaningful progress gives players a voluntary reason to return, with a safe stopping point.
5. The reachable audience is big enough to survive a low payer rate.
6. The team has enough capacity and expertise for the chosen update, support and measurement plan.
7. Players can choose fairly priced optional value. Spending limits, history, receipts and a playable free path remain available (see [ethics](10-ethics-and-compliance.md)).

If the reachable audience cannot cover costs, compare a smaller scope, a complete paid edition or a free sample with a one-time unlock. Check actual willingness to pay before choosing.

### 3. Four freemium decisions adapted from Seufert (ch. 1)
**Reach** covers the cost of reaching and serving the intended audience. **Insight** uses justified, consent-aware data to understand choices. **Monetization** provides optional, clearly priced value. **Optimization** pairs every commercial metric with a player outcome and a stop condition.

### 4. Stage gates (Croll & Yoskovitz ch.14, ch.20)
**Empathy** (is the core fun, and who is it for?) → **Stickiness** (onboarding, D1/D7/D30 retention) → **Virality** (ratings, shares, invites) → **Revenue** (conversion, ARPU, CAC) → **Scale** (localization, new regions, ports). Each stage has a pass/fail target before moving on. The model memo should say which gate the project is at.

### 5. Three engines of growth (Croll & Yoskovitz ch.5)
**Return** through satisfying play, **referral** through voluntary sharing and **acquisition** through channels with sustainable incremental contribution. Choose the most uncertain assumption first. Keep player outcomes visible alongside revenue.

### 6. Positioning strategy vs. resources (Luton ch.5, after Ries & Trout)
Defensive (market leaders), Offensive (well-funded challengers), Flanking (uncontested genre or platform, high risk), Guerrilla (a profitable neglected niche, the safest choice for small teams). A small team cloning a leader's F2P model is the classic mismatch.

**Niche audiences.** The large reach discussed in Luton’s appendix C is a historical case. A smaller game can sustain a service only when credible reachable demand and contribution cover its costs. Compare that case with one-time sales and a lower operating burden. A game that works only with a handful of extreme spenders needs redesign.

## How to do it

### Step-by-step selection procedure
1. **Describe the game in one sentence plus its audience** (who it's for and who it isn't). An audience of "everyone" is a red flag (Holiday pt.I; Dreskin ch.2).
2. **Classify content shape:** finite and authored, or endlessly repeatable (systemic, competitive, social, collection-driven). Estimate session frequency and expected months of play (Framework 1).
3. **Check platform and genre norms.** What do comparable successful games on this platform charge, and how? Look for stigma, such as paid versions of genres players expect to be free, or mobile-style designs sold at a premium price on PC (Hill-Whittall ch.2, ch.5). Name the comparables for principles only. The design itself stays original.
4. **Audit team capacity** against each candidate model using the capability table below: live ops staff, analytics, content production rate, UA budget, community management, server operations.
5. **Estimate reachable audience size** with a top-down sanity check (genre comparables) and a bottom-up check (where the first 1,000 or 10,000 buyers will come from) (Holiday pt.II).
6. **Check the service conditions** above. Hold an unsupported commitment while testing the weakest assumption. Compare a paid edition or a hybrid if service costs prove prohibitive.
7. **Shortlist 2–3 models** using the decision table below.
8. **Run rough economics per model** with Low/Medium/High scenarios rather than one optimistic number (Dreskin ch.2). Premium: price × units − store/publisher cuts − taxes − dev cost − marketing. F2P: users × net LTV − acquisition and live ops costs. Set a breakeven point and a maximum acceptable loss up front (Dreskin ch.2). Use **net** revenue after platform fees and taxes (Croll & Yoskovitz ch.24).
9. **Translate the choice into design requirements.** Check [economy design](../../game-design/references/06-economy-design.md) and identify a change that would invalidate the recommendation.
10. **Define a validation plan** with numeric gates: prototype fun test, then a playtest or soft-launch retention target, then a conversion check. Name the signal that would trigger a change of model (Croll & Yoskovitz ch.18; Luton ch.4).
11. **Write the memo** ([template](../templates/business-model-memo.md)): recommendation, rejected alternatives with reasons, capacity gaps, design implications, risks, validation gates.

### Decision table

| Model | Fits when | Requires | Avoid when |
|---|---|---|---|
| **Premium (one-time)** | Finite, authored or crafted experience. Niche or core audience. PC/console. Small team with no live ops capacity | Clear hook and positioning, polish, launch burst, long-tail discount plan (see [02](02-premium-games.md)) | The genre is expected to be free on the platform. The core value depends on a huge concurrent population |
| **Premium + DLC/expansions** | Strong base game with loyal players who return less often. Systemic or replayable content that can grow | Content pipeline after launch, a base game that feels complete, a DLC plan from pre-production | The base game is thin or DLC would look like cut content |
| **Early access** | Systemic, sandbox or simulation games that benefit from player feedback. Core loop already fun. Cash runway needed | A working core loop, honest roadmap, regular patches, community management (Hill-Whittall ch.2, ch.8) | Linear story games. The team can't patch regularly. The core isn't fun yet |
| **F2P (IAP)** | Endlessly repeatable, social or competitive play. Mass-market reach. Large catalog depth possible | Analytics, live ops, economy design, UA know-how, ethics review (see [03](03-f2p-monetization-design.md), [10](10-ethics-and-compliance.md)) | Niche audience, finite content, no analytics, no live ops staff |
| **F2P (ads-led)** | Casual, short-session games for adults. Large volume with low spend per player | Ad placements kept to natural breaks, an ad-removal purchase, network/mediation setup | Children's games (legal and backlash risk). Immersive 3D experiences (Hill-Whittall ch.6) |
| **Hybrid (IAP + ads)** | Casual or midcore mobile titles where few players pay but many watch ads | Ads hidden from payers, rewarded placements by opt-in (industry practice) | Ads that undermine perceived quality or push players out of the game (Luton ch.3; Croll & Yoskovitz ch.10) |
| **Subscription / service** | High-frequency, high-loyalty play (MMO-like, persistent worlds, steady content), or placement in a platform's subscription catalog | Steady content cadence, low churn, server operations, support | Content is finite or the team can't ship regularly |
| **Premium + cosmetic IAP** | Premium core audience that also enjoys self-expression or long multiplayer tails | Cosmetic-only (no power), clear messaging | Hardcore audiences who resent any monetization. For them, "no IAP" can itself be a selling point (Dreskin ch.7) |

Subscription economics depend on acquisition cost, contribution, cancellation, billing period and the promised benefit. Estimate cohort survival from matched evidence. A platform catalog license has different contractual economics. Check its actual terms.

### Capability gate (run per candidate model)

| Capability | Premium | Premium + DLC | Early access | F2P / hybrid | Subscription |
|---|---|---|---|---|---|
| Live ops / event staff | Optional | Light | Medium | **Required** | **Required** |
| Analytics and BI | Basic sales tracking | Basic plus attach rates | Medium | **Required at MVP** (Seufert ch.2) | **Required** |
| Content cadence | Launch plus patches | Periodic packs | Frequent patches | Continuous | Continuous |
| Paid UA budget and know-how | Optional | Optional | Optional | Usually required on mobile | Medium |
| Server / support operations | Low | Low | Medium | High (Luton app.C) | High |
| Economy design | Minimal | Minimal | Minimal | **Core skill** | Medium |

If a bolded cell is a "no," that model is off the table unless the gap is hired or partnered for and budgeted.

### How the model changes the design

| Design area | Premium | Premium + DLC | Early access | F2P | Subscription |
|---|---|---|---|---|---|
| **Pacing** | Authored arc with a satisfying ending. Respect the player's time | Base arc complete; DLC extends or adds side arcs | Core loop first; content added in layers | Short sessions that end before fatigue, each with a reason to return (Luton ch.2) | Habit-forming routines; weekly rhythm |
| **Progression** | Skill and content gates; no paywalls | Base progression complete; DLC adds new tracks | Systems may be rebalanced openly | Long, layered meta-progression; upgrade, wait or grind loops (Luton ch.2) | Long horizon; status and stored value |
| **Economy** | Simple or none | Simple; DLC sold as clear content | Expect resets; say so up front | Soft/hard currencies, sources and sinks, choices with a viable free route (Luton ch.3) | Value tied to staying subscribed |
| **Content plan** | Ship complete; patches, ports, definitive edition | Plan DLC at pre-production, after launch | Public roadmap; patch cadence | Live ops calendar, events, endless item pipeline (Luton app.B) | Regular content drops sized to beat churn |
| **Onboarding** | Can be slower; the purchase signals commitment | Same | Sets expectations about work-in-progress | Value has to show within the first minutes; very few steps to understand the premise (Luton app.C) | Trial-to-subscribe conversion is key |
| **Endings** | Fine and expected | Fine | Evolving | Avoid hard endings that cap spending (Luton ch.3) | Avoid hard endings |
| **Analytics** | Sales, reviews, wishlists | Plus attach rates | Plus feedback and retention | Minimal justified events for the next decision | Churn and cohort tracking |

For retention mechanics see [../../game-design/references/11-retention-and-long-term-engagement.md](../../game-design/references/11-retention-and-long-term-engagement.md). For F2P economy and store design see [03-f2p-monetization-design.md](03-f2p-monetization-design.md).

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| F2P soft launch: good funnel completion, then a cliff at D1 | Mismatch between what the store promised and the product, or the core isn't fun (Seufert ch.4) | Fix the core and store messaging before touching monetization |
| Healthy conversion and ARPDAU, but low LTV | Retention problem (Seufert ch.5) | Retention work first; hold off on scaling UA |
| CPI higher than net LTV | Leaky retention, wrong audience, or LTV calculated on gross revenue (Croll & Yoskovitz ch.24) | Recalculate on net, segment by acquisition source, cap spend (Luton ch.5) |
| Premium game reviewed as "should be free" | Genre/platform stigma (Hill-Whittall ch.2) | Reposition, add depth, or reconsider F2P/hybrid |
| F2P story game earns almost nothing after players finish | Finite content caps spending (Luton ch.3) | Switch to premium, episodic or premium + DLC |
| Players call it pay-to-win | Competitive-advantage items sold without a fair free path (Luton ch.3) | Move spending to cosmetics and convenience; matchmake by skill |
| Early access sales stall after the launch spike | Infrequent patches or no visible roadmap (Hill-Whittall ch.8) | Regular update cadence, devlogs, honest roadmap |
| Live ops team burning out | Model's content needs exceed team capacity | Cut cadence, reuse systemic content, or change model |
| Revenue falls after a price reduction | Smaller margin, mismatched traffic or changed expectations | Reconcile net contribution by comparable window and check the platform rules before adjusting |

## Checklist

- [ ] Model chosen in pre-production, before the core design locks
- [ ] One-sentence pitch and target audience (including who it's *not* for) written
- [ ] Content shape and play frequency/loyalty placed on the matrix
- [ ] Comparable games and platform norms reviewed (principles only; design stays original)
- [ ] The model survives conservative reach and service-cost assumptions, or a narrower alternative is recommended
- [ ] Capability gate passed, or gaps budgeted and staffed
- [ ] Low/Medium/High economics on **net** revenue, with breakeven and max acceptable loss
- [ ] Design implications reconciled across pacing, progression, economy and content capacity
- [ ] Retention gate set before any monetization tuning or paid UA
- [ ] Ethics check planned for any IAP, ads or randomized rewards ([10](10-ethics-and-compliance.md))
- [ ] Validation gates and model-change triggers written down
- [ ] Current platform fees and policies verified from official sources

## Numbers and rules of thumb

Treat the figures discussed in older books as historical examples. Use the project tests below before recommending a budget.

| Question | What to measure | Evidence or method |
|---|---|---|
| Payer conversion | Distinct payers divided by eligible installs at a declared age | Mature cohorts, source and market matched |
| Free experience | Completion and recovery with purchases disabled | No-spend journey and observation |
| Reach | Reachable people × participation × contribution per player | Compare to fixed and live costs. Test the downside |
| Onboarding | First meaningful action and unprompted reuse | Observe a new player, then remove hints |
| Retention | Compare exact-day return at equal ages and full windows | Never infer the next week by halving one observed rate |
| Acquisition | Compare incremental contribution and acquisition cost over the same population and period | Include uncertainty, cash delay and runway |
| Revenue to use in calculations | Net of store fee, tax and refunds, never gross | Croll & Yoskovitz ch.24; Seufert ch.5 |
| LTV > CPA | Governs acquisition campaigns only, not company profit (ignores overhead and cash lag) | Seufert ch.5 |
| Subscription churn | Cohort survival, cancellation reasons and net contribution | Compare with the break-even curve for this service |
| Ad removal | Foregone net ad value, purchase contribution and player trust | Explain exactly which ads remain |
| Post-launch effort | Staffing, patch cadence, moderation, support and sunset costs | Verify funded hours, including incident coverage |
| Audience fit | Repeat use, completion and willingness to recommend | Check survey selection bias against behavior |

Store fee tiers, small-developer rates and web-shop rules change. Verify current terms before modeling (industry practice).

## Genre notes

| Genre / context | Model guidance |
|---|---|
| Narrative / linear single-player | Premium or episodic. F2P fits poorly because endings cap spending (Luton ch.3) |
| Systemic sandbox / simulation / survival | Premium + expansions or early access (Hill-Whittall ch.8) |
| Competitive multiplayer / PvP | F2P with cosmetics and convenience, or premium + cosmetics. Keep ranked play skill-only (Luton ch.3) |
| Card battler / collection | F2P viable only at scale and with odds disclosure. See [10](10-ethics-and-compliance.md) (Luton ch.3) |
| Casual puzzle / builder (mobile) | F2P or hybrid IAP + ads. Short sessions, events (Luton ch.2) |
| Hyper-short adult casual | Ads-led with an ad-removal purchase (Hill-Whittall ch.6) |
| Children's games | Avoid ads and aggressive IAP. Premium or parent-facing purchase (Hill-Whittall ch.6; [10](10-ethics-and-compliance.md)) |
| Hardcore arcade / challenge | Premium. "No IAP" as a selling point (Dreskin ch.7) |
| Persistent online world / MMO-like | Subscription, F2P service or hybrid. Switching cost from stored progress and status (Croll & Yoskovitz ch.5) |
| Multiplayer requiring critical mass | Free entry helps fill matchmaking. Non-payers are the community and the opponents (Seufert ch.6; Luton ch.1) |

## Pitfalls

- Treating F2P as "premium with a store bolted on." It's a different product with different staffing (Luton ch.3; Seufert ch.1).
- Picking F2P because the market is big while the team has no analytics, no live ops and no UA budget.
- Scaling paid acquisition before retention flattens: a leaky bucket (Seufert ch.7; Croll & Yoskovitz ch.16).
- Modeling on gross revenue or on blended averages that hide the power-law skew (Seufert ch.3; Croll & Yoskovitz ch.2).
- Permanent price cuts in a price war. They're very hard to reverse (Seufert ch.1).
- A revenue model dependent on a few high spenders, endless mandatory play or disabling spending controls.
- Intrusive ads that cheapen the game and cannibalize IAP (Luton ch.3).
- Copying a competitor's monetization without asking why it works for their audience. Reference other games for principles only.
- Trading trust for short-term revenue, which shortens the game's life (Holiday pt.IV).
- Switching models late without re-planning design, economy and marketing (Dreskin ch.2).

## Related modules

- [02-premium-games.md](02-premium-games.md): pricing, DLC, discounts, catalog
- [03-f2p-monetization-design.md](03-f2p-monetization-design.md): economy, store, offers
- [05-kpis-and-metrics.md](05-kpis-and-metrics.md): retention, LTV, CAC formulas
- [06-steam-launch.md](06-steam-launch.md): PC launch execution
- [08-marketing-and-community.md](08-marketing-and-community.md): positioning and word of mouth
- [10-ethics-and-compliance.md](10-ethics-and-compliance.md): monetization ethics gate
- [../../game-design/references/11-retention-and-long-term-engagement.md](../../game-design/references/11-retention-and-long-term-engagement.md): retention design
- Templates: [business-model-memo.md](../templates/business-model-memo.md), [pricing-analysis.md](../templates/pricing-analysis.md)

## Sources

- Will Luton, *Free-to-Play: Making Money From Games You Give Away* (2013), including the Mark Pincus interview (app.C)
- Eric Benjamin Seufert, *Freemium Economics* (2014)
- Alistair Croll & Benjamin Yoskovitz, *Lean Analytics* (2013)
- Ryan Holiday, *Perennial Seller* (2017)
- Richard Hill-Whittall, *The Indie Game Developer Handbook* (2015)
- Joel Dreskin, *A Practical Guide to Indie Game Marketing* (2016)

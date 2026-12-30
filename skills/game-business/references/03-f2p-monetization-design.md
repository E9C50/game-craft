# F2P Monetization Design

[Frameworks](#frameworks) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Tests](#decisions-to-test-before-release) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

This module helps the agent decide **what a free-to-play game sells, how it is priced and presented, and where spending sits in the player journey**, without breaking the core game or player trust. Use it to produce a **monetization map** ([template](../templates/monetization-map.md)), to review an existing store or economy, or to choose between levers (direct IAP, currencies, passes, random rewards, ads, subscriptions) for a given genre. Every output must then pass the ethics gate ([checklists/monetization-ethics.md](../checklists/monetization-ethics.md); background in [10-ethics-and-compliance.md](10-ethics-and-compliance.md)). Designs must be original: other games are referenced only to illustrate principles, never as store layouts, prices or systems to copy.

## Key ideas

1. **Name the value.** Identify the experience a purchase adds, show it clearly and compare the price with player expectations and sustainable costs. Keep essential play accessible.
2. **Retention comes before monetization.** A store cannot rescue a game nobody returns to. Fun and soft rewards come before the first hard-currency pitch (Fields ch.9–10; Seufert ch.4; Luton ch.2).
3. **Protect non-paying play.** Model a range of payer shares using comparable evidence. Check the experience of someone who never buys anything, including recovery, multiplayer fairness and support.
4. **Sell positive value only.** Offer *more, faster, today, prettier* on top of a complete free path. Never sell relief from pain you deliberately added (Pincus interview in Luton App.C).
5. **Build monetization into the systems from day one.** A store bolted onto finished mechanics breaks balance and reads as a cash grab (Fields ch. 9).
6. **Offer distinct value at clear prices.** Show total cost and purchase history. Support reasonable controls and limits. A catalog dependent on unlimited repeat spending is fragile.
7. **Preserve a useful free route.** Test the least fortunate supported progression path. Keep scarcity tied to an interesting decision and never manufacture pain to sell relief.
8. **Protect "the toy."** No sold item may break the core loop, stigmatize buyers or decide competitive outcomes (Fields ch.4, ch.8–9; Schreiber ch.6).
9. **Check the first purchase.** Confirm understanding of price, terms and restoration. Measure abandonment, unintended purchases and successful delivery alongside conversion.
10. **Price honestly.** Every pack's real-money value must be easy to read. Larger packs never cost more per unit (Schreiber ch.4).
11. **Everything is connected.** A faucet change can silently move revenue elsewhere. In one documented case, cutting coin drops cut revenue by more than half (Schreiber ch.5). Model the change before you tune.

## Frameworks

### The Four Cs (+ Mixed): what players pay for

| Category | What it sells | Type | Main motivation | Revenue shape | Fairness risk | Guardrail |
|---|---|---|---|---|---|---|
| **Content** | Areas, classes, modes, story episodes | Durable | Explorers (+ socializers) | One-off; caps spend if used alone | Low; "cut content" backlash if base feels gutted | Additive only; base game complete (Fields ch.8) |
| **Convenience** | Wait skips, speed-ups, inventory space, auto-collect | Mostly consumable | Achievers, time-poor players | Repeatable; meets demand that would otherwise go to grey markets | Medium; tempts designers to add grind just to sell skips | Free pacing must already feel fair (Fields ch.8) |
| **Competitive advantage** | Stat items, power boosts | Consumable or durable | Competitors ("killers") | High but corrosive | High: pay-to-win, empty servers | Earnable by play, or separated by matchmaking, or PvE only (Luton ch.3; Schreiber ch.6) |
| **Customization** | Skins, decor, emotes, avatar items | Durable, deep catalog | Socializers, self-expressers | High repeat spend through status and identity | Lowest; "gold standard" (Fields ch.8–9) | Real scarcity only; avoid random-only access |
| **Mixed Cs** | Bundles crossing categories (e.g., a decor item that also produces soft currency) | Either | Several at once | Widens appeal | Can hide power inside cosmetics | Disclose every effect (Luton ch.3) |

- **Map Cs to your audience.** Bartle-style drives map neatly onto the Cs. Socializers → Customization; achievers → Convenience and collections; explorers → Content; competitors → Competitive (Luton ch.2–3). Serve at least 2–3 drives. Treat types as a mix within each player, not fixed boxes. Add drives the 1996 taxonomy misses (relaxation, creativity). See [retention module](../../game-design/references/11-retention-and-long-term-engagement.md).
- **Failure case.** A finite catalog may struggle to cover a recurring service. Selling power undermines fair competition. Revisit scope and price before adding pressure.

### Positive vs. negative value (Pincus, in Luton App.C)

| Positive value: OK to sell | Negative value: refuse |
|---|---|
| Progress faster than the free pace | A wall tuned so free progress effectively stops |
| Extra expression, variety, status | Paying to avoid losing what you already earned (decay, withering) |
| Play more right now | Difficulty spikes added only to push purchases |
| Convenience on top of a fair baseline | Bait-and-switch: generous early, then a sudden paywall |

**Test:** if the item were removed, would the free experience be *good*, or merely *survivable*? Only "good" passes.

### Pinch point and supply tuning
- Scarcity can create meaningful trade-offs. Test that free players always have a viable next action. If a shortage exists only to trigger payment, remove it.
- **Near completion.** A player with 18 of 20 pieces may value the last two highly (Schreiber ch. 6). Show progress and actual odds. Do not secretly reduce the final drop rate.
- **Early pacing.** A generous opening followed by an abrupt wall can hide the real experience. Compare the first session with later milestones. Test recovery after bad luck and after skipping several sessions (Luton App. C, Fields ch. 7).

### Value perception triad (Luton ch.3)
1. **Comparison.** Make the price, quantity and practical difference between real options easy to compare. Remove fake anchors and intentionally unattractive decoys.
2. **Quality:** polish, art and stability set the price ceiling players will accept.
3. **Purchase and use experience:** a short flow plus a satisfying payoff (VFX/SFX) when the item is bought and used.
- **Fails when:** anchors use fake "was" prices, or currency math hides the real cost. That becomes a dark pattern (see [ethics](10-ethics-and-compliance.md)).

### Fairness spectrum and open-economy controls
- **Fairness spectrum.** Start with fixed-price expression or optional content. Test every shortcut for indirect power, such as gear access that determines ranked outcomes. Market demand cannot excuse a misleading or coercive mechanic.
- **Four controls once real money enters an economy** (Schreiber ch.6):

| Control | Use when | Example |
|---|---|---|
| Spending caps | Any repeat purchase | Voluntary account-level limit with clear history and a cooling-off option |
| Power limits | Default for PvP | Money buys options and cosmetics, not stats |
| Competitive gates | Mixed spend levels | Skill or power-bracket matchmaking, protected newbie zones |
| "Survival of the richest" | Avoid | Spender-vs-spender arms races |

### Time ↔ money ↔ skill ↔ luck (Schreiber ch.19)
Evaluate each time-saver against a satisfying free baseline. Keep competitive performance independent of payment. Treat any paid random path as a separate regional and age-sensitive review.

### Spending distribution and risk
- Spending may be concentrated. Report the observed median, percentiles, share from repeat purchases and sensitivity to outliers. Use the same population and time window across comparisons.
- Avoid inferring enthusiasm, age or affordability from a large payment. Give everyone the same protections. Keep segment reporting aggregated and use it to identify harm or service issues.
- Investigate sharp changes in cohort composition, seasonality, instrumentation, payment failures and refunds before proposing a catalog change (Seufert ch. 6).
- **Fails when:** the business depends on a few high spenders with no guardrails. That risks harm to impulsive or vulnerable players and minors, and it concentrates revenue risk. Apply the ethics gate.

## How to do it

### A. Monetization map (main deliverable)
1. **Confirm F2P fit.** Model reachable demand, service costs and capacity. Compare with a one-time unlock using [model selection](01-business-model-selection.md).
2. **Name the toy and the core loop.** List what must never be sold (Fields ch.4).
3. **List player motivations** for the target audience and map them to the Four Cs.
4. **Draw the economy.** Resources, faucets, sinks and currencies. Decide what is purchasable *before* production (Fields ch.9; see [economy design](../../game-design/references/06-economy-design.md)).
5. **Trace progress.** For first play, later sessions, return and endgame, show the meaningful free choice, any optional addition and recovery after failure.
6. **Build the catalog.** Per SKU: C-category, price tier, durable or consumable, motivation, power impact (none / PvE / PvP).
7. **Design offers.** First purchase, bundles, pass, LTOs (live cadence in [04-live-ops.md](04-live-ops.md)).
8. **Decide non-IAP levers.** Ads, subscription/VIP. Mark who sees what (payers vs. non-payers).
9. **Define metrics** per lever: conversion, first-purchase share by SKU, ARPDAU, segment mix, retention guardrails ([05-kpis-and-metrics.md](05-kpis-and-metrics.md)).
10. **Run the ethics gate**, fix BLOCKERs, and list A/B tests ([09-analytics-and-ab-testing.md](09-analytics-and-ab-testing.md)).

**Deliverable:** a filled [monetization-map.md](../templates/monetization-map.md). One page of tables plus a one-paragraph rationale that a non-expert boss can read.

### B. Currency architecture

| Option | Pros | Cons | Use when |
|---|---|---|---|
| **Direct pricing** (real money buys items, no premium currency) | Most transparent; simplest | Less flexibility for bundles and rewards | Small catalogs and clear one-off upgrades. Review any child access separately |
| **Single currency** | Easy to understand | Hard to balance: earned and bought supply mix (Luton ch.3); 1:1 cash feel can shock players (Fields ch.10) | Simple casual games with tight sinks |
| **Dual (soft + hard)** | Separates earned and paid supply; easier tuning (Luton ch.3; Fields ch.10) | Can hide real cost; soft currency can become worthless | A second currency has a clear gameplay purpose and remains understandable |

Dual-currency rules (Fields ch.9–10; Schreiber ch.4, ch.6):
- Treat earned and purchased balances separately where necessary for accounting and refunds. Start with direct pricing unless another currency has a demonstrated player benefit.
- Document conversion direction, rates, rounding, expiry, restoration and purchase history. Check for loops and leftover credit. Keep cash-out, wagering and transfers outside the default design.
- Give **both** currencies meaningful sinks into the endgame. Soft currency that's useless after the first hours drives free players away (Fields ch.10).
- **Scale.** Use quantities that are easy to read and compare. Show the actual money required from zero balance and from the player’s current balance.
- Keep an exact purchase option. Compare per-unit cost and the cash needed for a real item. Avoid unnecessary remainders, oversized bundles and confusing exchange chains.
- Explain currencies with short tooltips framed in the game's fiction (Fields ch.10).

### C. Store and price ladder
- **Range.** Compare a few genuinely distinct items at transparent local prices. Use current platform rules. A high ceiling or an impulse purchase is never a design requirement.
- **Placement.** Give interested players a clear route to a labeled shop. Keep it away from repeated play inputs and immediate defeat. A visible exit returns to play without a purchase.
- **Curation:** trim and rank options per player so the catalog stays broad without causing analysis paralysis (Seufert ch.6). Recommendations must stay opt-in and leave the player in control.
- **Purchase flow:** remove unneeded taps and celebrate the purchase (Luton ch.3). Keep confirmations, platform parental controls and clear prices (ethics; frictionless billing risks accidental child spending).
- **Social proof:** let players see items others own in play (Luton ch.3; Fields ch.8, cosmetics as self-advertising).
- **Price items by time saved** (Fields ch.9): `value ≈ seconds saved × soft-per-second × real-money-per-soft`. Check units; the book's own worked example contains a unit slip.

### D. First-purchase offer
1. Pick a durable, clearly high-value item that **doesn't break balance**, at the lowest store tier (Luton ch.3: the "no-brainer first dollar").
2. Show it only after the player has *used or seen* what it improves.
3. One per account, plainly labeled. Real deadlines only. Don't re-run "last chance" offers.
4. Measure **first-purchase share by SKU** separately from revenue share. A small SKU can drive most first conversions (Seufert ch.4).
5. **Fails when:** the starter pack is overpowered (Luton ch.3) or appears during the first minutes.

### E. Bundles and anchoring
- Offer a few genuinely useful options. Show per-unit and total cost without decoys.
- **Ethical limits.** Use real reference prices and honest itemized comparisons. Show the effective cost and any unused credit. Remove fake urgency and misleading comparisons.
- Personalized bundles (industry practice): fine for relevance, such as gear for the player's class. Not fine for charging the same item more to players flagged as less price-sensitive. Schreiber (ch.6, ch.13) flags per-player price discrimination and exploiting low-income spenders as trust-destroying.

### F. Cosmetics
- Cosmetic goods can support identity and long-term expression (Fields ch.8–9). Check readability, visual parity across teams, optional sharing and fair access. Artificial scarcity is unnecessary.
- Plan cosmetic slots and attachment points in production. Use curated parts, not free-form uploads (hate-speech and IP risk) (Fields ch.9).
- Scarcity must be real: seasonal or event-themed, with honestly stated return policies. Prefer direct purchase over random-only access.

### G. Battle / season pass (industry practice)
This illustrative structure is a production example. Verify current platform terms before implementation.
- A **free track** plus a **premium track**, both progressed by play over a fixed season (often several weeks). Rewards are mostly cosmetics, currency and convenience.
- **Rules:** completable by an engaged player who doesn't play every day. No PvP power exclusive to the premium track. Show the full reward list and season end date up front. Tune XP so "buy tiers" stays optional, never needed to finish. Decide and state whether unfinished rewards expire.
- Fits Luton's appointment triggers and Fields' VIP logic: a predictable value bundle that anchors a habit. Watch that pass chores don't take over the game.

### H. Consumables and boosts
- Treat repeatable purchases as a cumulative expense. Show quantity, spending history and limits. Place optional offers at a deliberate break and keep a clear decline path.
- For any PvE boost, verify the no-purchase experience, social eligibility and subsequent competition. Prefer a free catch-up route if an absence prevents friends from playing together.
- **Refuse:** consumables required to survive deliberately unfair spikes, and offers that exploit anger right after a loss (Fields ch.8–9 ethics flags).

### I. Energy and timers
- **Session pacing.** Offer a satisfying stopping point and flexible return. A timer that only interrupts interested players to sell more time warrants removal.
- **Player-experience risks** (Fields ch.7–8): they feel arbitrary, stop engaged play, and kill retention if tight early. Skipping waits also burns content faster, which leads to boredom churn.
- **Rules:** generous at the start. Never tighten after launch. Stop at natural break points, never mid-cliffhanger. Show the cap and regen time. Offer play-based refills. Never add decay or withering that destroys progress. Stacked decay penalties drive permanent churn (Fields ch.7). Luton's withering example is now treated as negative value.
- Alternatives: energy only for bonus modes, or soft session ends such as daily-challenge completion (Luton ch.2 implicit sessioning).

### J. Random rewards
- **Schedule rule:** variable rewards for frequent, low-stakes actions; fixed rewards for rare, high-effort milestones (Luton ch.2).
- **Paid randomness** (loot boxes, gacha) has the highest ethical and regulatory risk (Fields ch.8; Schreiber ch.11). If used:
  - Check the current rules for every platform and market. Where a paid random mechanism remains in scope, show accurate applicable odds before purchase, including conditional changes. See [ethics](10-ethics-and-compliance.md).
  - Add **pity / guarantee** systems and duplicate protection (industry practice). Show pity progress in the UI.
  - **Audit total exposure.** For k equally likely items with total pool probability p and independent draws with replacement, the mean draws for a full set from empty are (k/p) × (1 + 1/2 + … + 1/k). At 1% per item across five items, p = 5% and the mean is 228.33 draws. At 1% for the entire pool it is 1,141.67. This model fails with changing odds, guarantees or duplicate protection. Enumerate the actual states and inspect unlucky tails.
  - For a uniform pool the per-item chance equals pool probability divided by pool size. For unequal weights use the actual conditional distribution.
  - Roll on the server. Never fudge disclosed odds (Schreiber ch.20–21).
  - No cash-out or real-money trading of results (gambling law exposure, Fields ch.8).
- Prefer earned-only randomness, direct purchase, or random rewards whose contents are shown before buying (industry practice).

### K. Ads
- **Historical view.** Luton ch.3 and Fields ch.8 discuss how ads can reduce perceived quality. Review the no-spend path independently. Never make play deliberately unpleasant to sell ad removal.
- **Disagreement:** Seufert (ch.4) treats ads as an anti-conversion exit and says not to count ad views as conversion. Current practice adds **opt-in rewarded video**: the player chooses to watch for a stated reward. It often coexists with IAP in casual and hybrid games (industry practice). **Apply:** keep counting ad viewers separately from payers, and treat rewarded video as opt-in value.
- **Placement.** Keep optional ads at natural breaks. Explain the reward and limits before viewing. Test refusal, a missing ad and a failed grant. Verify audience, consent, network and current store requirements. Preserve a no-ad route.

### L. Subscriptions and VIP
- Optional **VIP tier** next to free play: a currency stipend, convenience, cosmetic flair, priority support (Fields ch.8, the subscription-to-F2P pivot model).
- Predictable income requires consistent value and transparent cancellation. Avoid requiring daily claims for a paid benefit. Protect access to essential support for every player.
- Current daily-stipend memberships and pass hybrids are industry practice. **Always:** clear renewal terms, easy cancellation, and no trials that silently convert without notice (verify platform and consumer rules).

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Good retention, very low conversion | No first-purchase gateway; store hidden; items don't map to motivations | Add a durable starter offer; one-tap store; re-map catalog to Four Cs (Luton ch.3; Fields ch.3–4) |
| Few sales per payer | Limited interest, a narrow content set or a healthy low-cost offering | Check value and viability before changing price. Preserve spending controls |
| Revenue spike then retention drop | Aggressive prompts optimizing one KPI | Throttle prompts; track retention guardrails (Seufert ch.1 local vs. global optimization) |
| Free players churn at a specific level | Pinch point too hard, or soft currency worthless there | Loosen supply; add soft sinks with real value (Luton ch.3; Fields ch.10) |
| PvP community anger, empty queues | Sold power decides matches | Move power to cosmetics or earnable items; bracket matchmaking (Schreiber ch.6; Fields ch.9) |
| Two small packs offer better unit value than the middle pack | Unclear or inverted pricing | Compare cash per usable unit and total cash due, then simplify the offer |
| Unusual promo conversion | Denominator change, reporting delay, price or grant error | Verify order and fulfillment records, compare with an appropriate baseline and follow the agreed stop plan |
| Spend distribution changes suddenly | Cohort mix, instrumentation, refund or support issue | Reconcile the data and look for player harm before considering any offer change |
| Players complain the game "got stingy" | Post-launch tightening | Roll back; apply future changes to new content only (Fields ch.7) |
| Low pass completion | XP tuning too grindy | Retune; add catch-up XP (industry practice) |
| Ad revenue up, IAP and retention down | Ads intrusive or shown to payers | Hide ads from payers; switch to opt-in rewarded (Luton ch.3) |
| New item "doesn't sell" | Store clutter or poor presentation, not the item | Check store UX and placement before cutting (Luton ch.4) |

## Checklist

- [ ] Core loop is fun and retaining before any store prompt; the toy is protected.
- [ ] Every SKU tagged with C-category, motivation, price tier and power impact.
- [ ] Complete, enjoyable free path exists (positive-value test passed).
- [ ] Each offer has a clear use and total price. Spending controls and an unpressured exit are available.
- [ ] Every currency and conversion has a gameplay purpose. No unreviewed transfers, wagering or cash-out.
- [ ] Each currency retains useful choices. Check inflation with the [economy model](../../game-design/references/06-economy-design.md).
- [ ] Cash totals and unit costs are visible. No required unusable remainder.
- [ ] First-purchase offer is non-breaking, one-time, honestly labeled.
- [ ] No sold item decides ranked PvP outcomes.
- [ ] Energy and timers generous early, visible, no decay or withering.
- [ ] Paid random rewards: odds disclosed, pity shown, full-set cost calculated, regional rules verified.
- [ ] Ads opt-in or at natural breaks, frequency-capped, hidden from payers.
- [ ] Subscription and pass terms, end dates and cancellation are clear.
- [ ] Metrics and guardrails defined; first-purchase share tracked.
- [ ] [Ethics review](../checklists/monetization-ethics.md) includes evidence and a remedy for every unresolved concern.
- [ ] Design is original; competitor references are principles only.

## Decisions to test before release

| Decision | Working check | Basis |
|---|---|---|
| Payer share | Report eligible cohort, age, uncertainty and range across channels | Current evidence |
| Pre-launch risk | Model conservative, base and upside cases with matched costs | Studio scenarios |
| Concentration | Recalculate without the largest contributors and investigate harmful patterns | Aggregate risk review |
| Entry offer | Access deliberately, preview the entire item and decline without losing progress | Usability test |
| Currency scale | Ask for the cash due and leftover balance before checkout | Comprehension test |
| Staffing | Cost content, QA, support, moderation, incidents and pause coverage | Production estimate |
| Promo stop | Predefine a baseline and tolerable delivery, refund and complaint rates | Approved monitoring plan |
| Full collection, independent uniform draws with replacement | Five items at 1% each, 5% total, mean 228.33 draws. Recompute for changed odds or guarantees | Schreiber ch.11 |
| Price comparison | Give genuine alternatives and show the cash total and unit value | Studio design criterion |
| Price testing | Prefer transparent stated-choice research first. Check platform, fairness, assignment and authorization before a live test | [Experiment design](09-analytics-and-ab-testing.md) |

## Genre notes

| Genre | Guidance |
|---|---|
| Casual puzzle | Lives/energy plus boosters sold between levels; regular level drops; narrow direct catalog can work at scale (Seufert ch.1; Fields ch.8) |
| Builders / farm / city | Timers, speed-ups, decor (mixed Cs), dual currency; avoid withering (Luton ch.2–3; Fields ch.8) |
| RPG / MMO | Cosmetics, convenience (bags, respec), catch-up boosts, content expansions, optional VIP (Fields ch.8–9) |
| MOBA / RTS / tower defense | Offer readable cosmetics between matches. Check visual parity and equal competitive access |
| Competitive shooter / PvP | Cosmetics and passes; no stat sales; brackets (Luton ch.3; Schreiber ch.6) |
| CCG / hero collector | Offer useful starter decks and deterministic crafting. Audit paid randomness, duplicates and power creep separately |
| Runner / arcade | Cosmetic themes between runs. Protect leaderboards from paid advantages |
| Sports / racing / sim | Avoid mid-match prompts; monetize meta layers (cars, training, seasons) (Fields ch.8) |
| Social / virtual world | Housing, avatars, gifting; power items sell poorly (Fields ch.8) |
| Narrative / linear | Weak F2P fit; consider episodic or premium-plus-IAP (Luton ch.3) |
| Idle / incremental | Boosts, offline earnings, prestige multipliers; watch exponential inflation (Schreiber ch.4, ch.11) |
| Hyper/hybrid casual | Rewarded ads plus remove-ads plus small IAP (industry practice) |

## Pitfalls

- Retrofitting a store onto finished systems (Fields ch.9).
- Assuming a limited content catalog will pay for an indefinitely staffed service. Model the actual costs and duration.
- Pay-to-win in PvP, which empties servers and speeds content burn-through (Luton ch.3; Fields ch.8).
- Generous early play followed by a sudden cap or post-launch nerf (Fields ch.7).
- Soft currency becoming worthless in mid or late game (Fields ch.10).
- Hidden per-unit penalties in bundles; obfuscated dual-currency costs (Schreiber ch.4).
- Overpowered starter packs (Luton ch.3).
- Using rarity to excuse strictly better items, which turns into pay-to-win as collections fill up (Schreiber ch.2).
- Spammy prompts and forced invites (Fields ch.6; Seufert ch.7).
- Judging monetization by averages. Check the distribution, cohort composition and refund experience too (Seufert ch. 3, Luton ch. 4).
- Hackable client-side economies. Keep purchases and rolls on the server (Luton ch.3; Schreiber ch.21).
- Copying a competitor's store, prices or pass wholesale instead of deriving from your own economy (Schreiber ch.1 warns cloned numbers break when mechanics differ).

## Related modules

- [01-business-model-selection.md](01-business-model-selection.md): is F2P the right model?
- [04-live-ops.md](04-live-ops.md): LTOs, events, seasons, economy monitoring
- [05-kpis-and-metrics.md](05-kpis-and-metrics.md): conversion, ARPDAU, ARPPU, LTV
- [09-analytics-and-ab-testing.md](09-analytics-and-ab-testing.md): price and offer tests
- [10-ethics-and-compliance.md](10-ethics-and-compliance.md) and [checklist](../checklists/monetization-ethics.md): mandatory gate
- [../../game-design/references/06-economy-design.md](../../game-design/references/06-economy-design.md): faucets, sinks, inflation
- [../../game-design/references/11-retention-and-long-term-engagement.md](../../game-design/references/11-retention-and-long-term-engagement.md): loops, triggers, motivation

## Sources

- Will Luton, *Free-to-Play: Making Money From Games You Give Away* (2013), incl. Mark Pincus interview (App.C).
- Tim Fields, *Mobile & Social Game Design: Monetization Methods and Mechanics*, 2nd ed. (2014).
- Eric Benjamin Seufert, *Freemium Economics* (2014).
- Ian Schreiber & Brenda Romero, *Game Balance* (2022), F2P and economy chapters.
- Items marked "industry practice" reflect current common practice not covered by these books. Verify them against current platform documentation.

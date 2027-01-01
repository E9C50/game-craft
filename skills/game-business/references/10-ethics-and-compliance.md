# Player protection, commercial ethics and compliance review

Use for pricing, offers, subscriptions, random rewards, ads, notifications, data collection, social play and launches. Deliver a specific review of the proposed player journey with severity, evidence, a safer design, a retest and unresolved external requirements. This is product guidance. Legal clearance depends on the actual jurisdictions, audience, contracts and release configuration.

## Separate three kinds of decision

| Basis | What it decides | What to record |
|---|---|---|
| Studio design floor | Whether the experience respects a player's understanding, choice, time and money | The behavior, harm, alternative and evidence that the safer path works |
| Platform or contract | Whether a particular store, billing program, SDK or service permits the configuration | Current official page, exact section, market, applicable program, check date and unresolved condition |
| Law or regulatory guidance | Whether local legal obligations or interpretation require a change or specialist review | Country or region, audience, data and payment flows, official text and scope, qualified reviewer where needed |

A permissive platform setting cannot resolve a regional legal question. A general recommendation can be stricter than the applicable rule. Label which one drives the decision. When a rule is unknown, continue the safe design work and mark the affected launch claim unverified. Avoid declaring a product compliant on the basis of a checklist.

## Audit the complete journey

Start with the first invitation, then preview, selection, payment, receipt, access, renewal or expiry, cancellation, restoration, refund and support. Repeat using the shortest possible sequence of rapid inputs. Test a slow connection, a duplicated request, a canceled platform payment, a failure after money is taken, a second device and a user who declines. Include the smallest screen and the largest relevant text setting. Document whether eligibility, price and consequences remain clear at the point of commitment.

| Problem | Why it can harm players | Preferred revision | Evidence to require |
|---|---|---|---|
| A continue button turns into a purchase in the same position | Repeated play input can charge unintentionally | Separate actions, show clear item and total, ask for deliberate confirmation and offer Back | Repeated input, cancel and pending-state tests produce no unintended order |
| A fake countdown restarts on every visit | Pressure depends on a false claim | Remove the timer or show a real, consistent end date with zone and return policy | Compare clocks, reconnect and a second visit |
| A pack forces leftover paid credit | The cheapest advertised equivalent understates cash required | Direct purchase or exact top-up, show actual cash due and balance after purchase | Demonstrate zero-balance and partial-balance paths |
| A progression wall appears after repeated losses | Frustration becomes the purchase trigger | Preserve a learnable free route, useful feedback and optional fixed-price extras away from defeat | Test the lowest-resource path and a player who never spends |
| A recurring plan hides renewal or cancellation | The player cannot anticipate future charges | State billing period, trial end, next charge, entitlement and accessible cancellation route | From a fresh account find terms, decline, cancel and verify the result |
| A streak or guild threat punishes absence | Social guilt substitutes for voluntary return | Offer chosen goals, flexible catch-up or an archive. Protect accumulated paid value | Skip the session, opt out, return later and inspect state |
| A closing icon looks like a reward | An ad can cause accidental taps or mislead about sponsorship | Clearly mark the ad, disclose the reward and preserve a usable decline path | Back, unavailable ad, failure and retry give the promised outcome at most once |
| Price, difficulty or odds react to distress or high spend | The system can target vulnerability | Offer transparent eligibility and stable terms. Use spending signals for protection and aggregate monitoring | Compare equal eligible accounts, check controls and investigate abnormal patterns |

### Currency arithmetic example

An item costs 750 tokens. Only packs of 500 for 5 currency units are sold. At a zero balance, 7.50 is the nominal token equivalent, **10 is the actual minimum checkout** and 250 tokens remain. A player starting with 300 tokens needs one pack, pays 5 and retains 50. Show all three quantities where applicable. Prefer a direct sale or exact-denomination funding that avoids forced leftovers. If multiple exchange rates, bonuses or taxes apply, calculate the actual reachable route for that player. Never use a fictional or inflated reference price to claim a discount.

## Random rewards and paid access

Prefer a clear, fixed-price item or an earned deterministic path. If reviewing an existing randomized implementation, separate free play, payment-linked currency, premium access and tradable value. Trace indirect payment too. Do not target children or vulnerable users with paid chance. Treat cash-out, transfers, wagering, legal ambiguity, age restrictions or unsupported regional rules as reasons to hold the affected release path for qualified review.

- Describe the eligible pool, exact pre-purchase probabilities for relevant items or outcomes, duplicate behavior, current guarantee state, progression, resets and expiry. Verify current store rules and local treatment. Odds disclosure alone cannot make an otherwise restricted mechanism acceptable.
- Enumerate each reachable state, including a player with partial inventory, a guarantee one draw away, a multi-draw, a pool rotation and a disconnected result. Confirm that mutually exclusive probabilities total one before display rounding. Check whether duplicate protection changes the next distribution. Compare the server configuration version, UI and transaction record.
- For a group of mutually exclusive outcomes, sum the applicable probabilities. For a two-stage draw multiply the probability of the group by the conditional chance of the item in that group and combine all paths. A 10% group with four equally likely items yields 2.5% per item, not 10% per item. For varying odds use conditional failure probabilities or state enumeration. See [balance](../../game-design/references/05-numbers-and-balance.md).
- Provide accessible spending history, controls, receipts and a real support or remedy process. Avoid hiding the total cost of multiple steps. If a nonrandom alternative removes the risk without undermining the player promise, recommend it.

## Children, privacy, ads and community

1. **Audience.** Examine actual subject matter, presentation, marketing, distribution, expected users and known age signals. A stated age label alone cannot settle the audience question. For mixed or child-accessible products, adopt a safer design with appropriate guardianship, communication restrictions, purchase controls and age-appropriate protections. Avoid gathering extra personal information simply to segment a marketing campaign.
2. **Data.** For each field, SDK and recipient record purpose, necessity, basis, destination, retention, deletion and owner. Describe behavior before choice, after refusal and after withdrawal. Keep raw chat, contacts, precise location and payment details out of ordinary analytics. A pseudonymous key can still be personal data. Check the real build and third-party behavior against the store disclosure.
3. **Commercial contact.** No automatic posting, contact harvesting, guilt, hidden endorsements or rewarded positive reviews. Provide clear sponsorship disclosure and appropriate opt-out mechanisms. Avoid commercial targeting of minors. Drafting a message or plan does not authorize sending it.
4. **Social safety.** Include mute, block, report, appeal, moderation ownership and safe defaults. Keep important game signals accessible when chat is off. Assess exposure to unsolicited contact and user-created content before a launch.
5. **Remedy.** Reconcile order, grant and refund by a stable transaction ID. Avoid duplicate charges or grants. Document what happens to entitlements on refund, service closure or a migration. Preserve support access when payment fails. Test with approved test environments rather than real charges.

## Official starting points for a fresh check

These are non-book sources. Read the live text for the actual version, territory and program. Record the date and exact applicable section in the deliverable. Where official sources conflict, explain their respective scope and obtain specialist review for the unresolved part.

| Scope | Source | Check in context |
|---|---|---|
| Apple distribution | [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) | Payments and purchased random items under 3.1.1, subscriptions, user content, Kids Category and privacy provisions |
| Google Play | [Payments policy](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en) and [Families policy](https://support.google.com/googleplay/android-developer/answer/9893335?hl=en) | Pricing clarity, odds near purchase, billing exceptions and audience-specific data or advertising restrictions |
| Steam | [Steamworks onboarding](https://partner.steamgames.com/doc/gettingstarted/onboarding) and [microtransactions](https://partner.steamgames.com/doc/features/microtransactions) | Content restrictions, entitlements, billing integration and testing |
| US children's data | [FTC COPPA guidance and links to the amended rule](https://www.ftc.gov/business-guidance/resources/complying-coppa-frequently-asked-questions) | Child-directed services, actual knowledge, data flows, notice, consent, retention and applicable exceptions. Read the current rule alongside the FAQ |
| European consumer protection | [European Commission coordinated actions and CPC principles](https://commission.europa.eu/topics/consumers/consumer-rights-and-complaints/enforcement-consumer-protection/coordinated-actions/social-media-online-games-and-search-engines_en) | Real prices, currency packages, pre-contract information, withdrawal and vulnerable consumers. Distinguish guidance from binding local law |

Other markets need their own authorities and release rules. Do not infer the launch region from the language being used. Separate confirmed restrictions from open questions. A design review does not execute a live submission, price change or legal filing.

## Decision output

Use the [monetization checklist](../checklists/monetization-ethics.md). Mark each issue **block**, **revise**, **verified for the stated scope**, or **unverified**. Give the smallest change that removes the risk and a precise test. A material unknown blocks a positive launch recommendation for that path while unrelated work can continue. For example, offer a fixed-price cosmetic catalog with no purchase prompts after losses, then verify the full decline and refund path before any approved rollout.

## Sources and book context

Luton, *Free-to-Play*, chs. 2–4, and Fields, *Mobile & Social Game Design*, chs. 5–9, describe historical value and engagement mechanics. Seufert, *Freemium Economics*, chs. 3–6 on measurement and segmentation. Norman, *The Design of Everyday Things*, chs. 1 and 5 on feedback and errors. The protections above are current review criteria and original applications. The historical books cannot establish current law or store policy.

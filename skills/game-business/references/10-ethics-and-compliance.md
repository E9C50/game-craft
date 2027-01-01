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

## Run a review with a test account and a decision owner

Start from the player promise. “A full adventure with optional outfit purchases” should let someone complete the advertised adventure while declining every optional purchase. “A monthly archive” needs a precise statement of access during the paid period, at expiry and after reactivation. Compare the public promise, menu copy, account state, actual entitlement and support remedy. Any mismatch should become a concrete work item with an owner.

Prepare a small evidence packet. Use synthetic or authorized sandbox transactions. Include the product and offer revision, intended audience, storefront and territory, item and entitlement identifiers, currency, total amount, renewal behavior, grant conditions, test setup, starting account state and expected result. Use the exact build for final approval. A screenshot from a previous price or placement revision cannot establish what the present candidate displays. Keep actual payment details and personal records out of the packet.

| Journey | Exercise | Acceptance question |
|---|---|---|
| Refusal | Decline on the first screen, return after a defeat and try the normal route | Can play continue without lost value, repeated pressure or hidden restrictions? |
| Comparison | Enter with no balance, a partial balance and enough balance | Can the player explain the actual cash needed, item quantity, remaining credit and access duration? |
| Commitment | Press rapidly, release outside the button, change focus and cancel at the platform step | Is there exactly one deliberate decision with the expected terms? |
| Pending | Delay the response and reopen the screen | Is the unresolved order visible without inviting a duplicate payment? |
| Confirmation | Confirm once, receive the result twice, reload and sign into an authorized second test device | Is the same entitlement delivered exactly once under the applicable account rules? |
| Reversal | Exercise a supported cancel, refund or reversal in a sandbox | Does the recorded result agree with the disclosed policy and preserve unrelated progress? |
| Recovery | Restore after reinstall, migration or a service interruption | Can the player identify what remains available and get help for a mismatch? |
| Closure | Retire an item or simulate a service ending | Is there a clear policy for access, notice, support and outstanding paid value? |

### Separate money, entitlement and presentation

An attempted purchase, provider confirmation, recorded entitlement, inventory update, displayed success and subsequent reversal are different facts. Use the authorized purchase and support systems as appropriate. The analytics chart does not own paid value. An empty inventory screen can mean an unconfirmed payment, a confirmed but missing grant, a delayed synchronization or a stale display. Each needs a different response.

For a fictional outfit, consider four records. A was canceled before payment. B was confirmed and delivered. C was confirmed but the grant is still unresolved. D was delivered and later reversed under the test policy. Counting four button presses as four completed sales is false. There are three confirmed events before reversal, one subsequent reversal, one outstanding fulfillment issue and one currently delivered unreversed outfit under this simplified example. The player with C needs reconciliation and an understandable status. Asking them to buy again is a serious failure.

Verify a duplicate success notification, cancellation arriving after an earlier pending display, a return to the menu before confirmation and a synchronized update on a second device. Preserve an observable route to support even when access is restricted. A payment problem should not prevent a player from seeing a receipt or seeking a remedy. Avoid assuming how a particular platform handles restoration or consumable items. Check the current integration and its official documentation.

## Review pressure at the exact moment it appears

A voluntary-looking choice can become coercive through context. Compare the same offer in a quiet catalog, immediately after failure, after a long session and while a group is waiting. Identify what is lost by declining, whether the decision can be revisited, what the player knows about the cost and whether another person can impose pressure. Repeat with sound off, high text scaling, controller navigation and a slow response.

- **After a loss.** Show the cause, retry, settings and exit first. Preserve earned progress and an opportunity to practice. Keep unrelated sales away from the frustration moment. If the user asks for higher conversion, examine clarity, relevance and actual value of optional goods in an appropriate setting.
- **Timed offers.** Verify the actual start, end, time zone, eligibility, any repeat schedule and behavior after offline return. A recurring catalog entry should not masquerade as a unique last chance. Allow a deliberate comparison and avoid overlapping countdowns that hide real decisions.
- **Social obligations.** A group contribution should not make one player's absence cost another person paid value. Test leaving a team, refusing a request and taking a long break. Offer optional shared milestones, catch-up opportunities and protected personal progress.
- **Rewarded advertising.** State the action, expected reward and availability before play. Preserve a clear decline route. Test interrupted playback, missing inventory, delayed confirmation, repeated notifications and the normal non-ad path. Do not disguise a promotional destination as an ordinary game control.
- **Subscriptions.** Describe when access begins, the period, how the next amount is determined, what renews, how to manage or decline and what remains after expiry. Test a saved project or outfit that depends on the plan after it expires. Preserve access to appropriate support and user-owned work.

### Inspect a random collection system as a state machine

Use a free, non-tradable collection exercise as a reference. Before each action show the eligible pool, whether a duplicate can occur, what it becomes and the exact guarantee counter. Give a direct earned route. A counter described as “within ten” should specify whether the tenth eligible action includes the promised item, what resets the count, what carries between pools and how multiple draws are processed. An unrelated rarity must not satisfy a guarantee described as a specific target.

With independent 10% target probability for the first nine eligible actions and certainty on action ten if still missing, the chance of receiving the target naturally by action nine is `1 - 0.9^9`, about 61.26%. The remaining 38.74% reach the forced target on action ten. These are different from an advertised constant 10% chance on every action or a claim that only 10% ever need the guarantee. Process a batch in sequence. A success on action four can change the state for action five. Compute the actual configured rules and compare displayed, executed and persisted states, including reconnect and rollover. For a full collection design use [the collection playbook](../../game-design/genres/25-collection-rpg.md).

If a paid or indirectly paid route exists, trace every exchange layer and separately assess access, audience, market, store, tradability, randomized value, cost visibility, remedies and qualified review needs. The free exercise does not establish eligibility for a paid implementation. Prefer a deterministic choice where it can meet the same collection goal. No model of probability substitutes for the actual applicable rules.

## Minimize data and protect participants throughout operation

Build a map of what information leaves the device during first use, play, support, payment, optional analytics, advertising and social activity. For each optional item ask what player-facing decision it supports, what less detailed alternative exists and what happens when the player declines. Verify behavior in a controlled approved environment. A consent screen does not by itself demonstrate the behavior of every service. Do not gather new private data simply to illustrate a design report.

| Question | Lower-data approach | Evidence for review |
|---|---|---|
| Is the second level too hard? | Count anonymous or appropriately authorized attempt outcomes by broad configuration and use consented observation | Known eligibility, refusal behavior and absence of unnecessary identifiers |
| Did a clothing item arrive? | Use the designated entitlement and support record | Scoped reconciliation, minimal access, defined retention |
| Are people losing a session to a slow build? | Collect representative aggregate timings or approved local test traces | Device class, build, sample counts and limits |
| Does a chat feature help coordination? | First test a bounded vocabulary of cooperative signals | Muting, blocking, reporting and recovery without raw chat in routine analytics |
| Are actors comfortable with a new use of performance data? | Use a fictional proxy until the authorized scope is clear | Agreed use of likeness, voice, animation, derivatives, distribution and storage |

Separate the age suitability of the experience from assumptions about the purchaser. A family account, shared tablet or mixed-audience product can expose someone other than the presumed account holder to offers and messages. Design a genuinely usable route without targeted commercial pressure. Specify safe communication defaults, guardian and purchase controls where appropriate, age-appropriate explanations, moderation coverage and a way to report harm. Seek current, jurisdiction-specific review for the actual design. Avoid using a generic checkbox as evidence that every audience question is resolved.

### Close the operational loop

Record the **affected path**, player consequence, current evidence, outstanding question, proposed change, decision owner and acceptance test. A serious risk can be contained by disabling a specific offer while leaving an unrelated paid game or noncommercial activity available. If approval is unavailable, present the safer design and make the disputed path clearly conditional. Do not silently widen restrictions beyond the affected case.

After an authorized release, compare complaints, unresolved orders, reversals, accidental input reports, successful restoration and decline behavior alongside conversion. Include exposure and absolute counts. A decline in complaints can mean the support entry became harder to find. Review a fixed sample of normal and failed journeys and check the path to help. Set a concrete owner and response when a harm signal appears. A revenue increase with unfulfilled purchases or hidden cancellation is a failed outcome.

For a user-facing recommendation, lead with what can ship under the evidence available, the specific part that needs revision, what will protect the player and the exact source or test still required. State the scope of any policy review and avoid issuing blanket legal clearance.

## Sources and book context

Luton, *Free-to-Play*, chs. 2–4, and Fields, *Mobile & Social Game Design*, chs. 5–9, describe historical value and engagement mechanics. Seufert, *Freemium Economics*, chs. 3–6 on measurement and segmentation. Norman, *The Design of Everyday Things*, chs. 1 and 5 on feedback and errors. The protections above are current review criteria and original applications. The historical books cannot establish current law or store policy.

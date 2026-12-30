# Milestones and Phase Gates

[Frameworks](#frameworks) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Estimates](#numbers-and-rules-of-thumb) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

This module helps the director split a game project into phases and decide what "done" means at each one. It also covers running go/kill gates with the boss and producing a milestone plan sized for a solo developer or tiny team working with AI agents. Use it at protocol step 4 (Plan) for every large request. Use it again whenever the boss asks "where are we?" or "should we keep going?". Day-to-day work inside a phase is covered in [agile-iteration.md](agile-iteration.md). Sizing and cutting are in [scope-and-risk.md](scope-and-risk.md).

## Key ideas

1. **Phases retire uncertainty in a fixed order.** Is it fun? Can we build it at quality? Can we build all of it? Does it work for strangers? Can we ship and support it? Do not answer a later question before an earlier one (Keith ch.2, ch.10; Chandler ch.1).
2. **Entering production before the fun and the cost per piece of content are known is the classic killer.** Building levels before mechanics lock causes 2–3× rework (Keith ch.2, ch.10). Skipping the planning phases leads to vision drift, blown budgets and cancellation (Chandler ch.1).
3. **Every milestone gets a one-sentence definition of done** that anyone can recite, backed by objective exit criteria (Chandler ch.4, ch.7).
4. **Done means playable.** A milestone is judged on a build, never on a document. A demo convinces more than a design doc, a doc more than slides, slides more than talk (Rogers Level 17; Keith ch.4).
5. **Gates are decisions, not ceremonies.** The outcomes are go, re-box, pivot or kill. Killing a weak idea early is cheap and counts as a success (Keith ch.2, ch.17; Fullerton ch.13).
6. **Plan backward from launch.** Store review, age ratings, platform certification and festival deadlines are fixed blocks that the plan must work around (Chandler ch.4, ch.7).
7. **"Every discipline finished on time" does not mean "the game works".** Schedule integration and bug-fix time explicitly (Chandler ch.4, Taylor sidebar).
8. **Defer irreversible decisions to the last responsible moment.** But lock the 3Cs (character, camera, controls) and core movement metrics before mass content production (Keith ch.2, ch.10; Rogers Level 5).
9. **Protect the end of the schedule for polish.** Much of the quality players perceive appears in the final stretch (Fullerton ch.13). One indie team reported that skipping its final polish month permanently hurt sales (Hill-Whittall ch.2 Q&A).
10. **Shrink the ceremony, not the gates.** A solo project still needs separate phases. Mixing exploration with mass asset production is a top indie failure (Keith ch.23).

## Frameworks

### The phase ladder (merged from Chandler, Keith, Fullerton)

| Phase | Question it answers | Working mode | Sources |
|---|---|---|---|
| Concept | Is this worth prototyping? | 1-week spikes, written pitch | Chandler ch.5; Fullerton ch.1, ch.6 |
| Pre-production: prototype | Is the core loop fun for the target player? | Short sprints, throwaway builds | Chandler ch.6; Fullerton ch.7–8; Keith ch.2 |
| Pre-production: vertical slice | Can we hit final quality, and what does each piece of content cost? | Sprints, tracer-bullet assets | Chandler ch.4; Rogers Level 17; Keith ch.8, ch.10 |
| Production | Can we build all the content efficiently? | Kanban flow plus a feature lane | Keith ch.10 |
| Alpha | Is the whole game in and playable end to end? | Triage starts, features freeze | Chandler ch.4; Fullerton ch.13 |
| Beta | Is it content complete and stable for strangers? | Fix-only, A/B/C triage | Chandler ch.4; Keith ch.9 |
| Release candidate | Is this exact build shippable? | Showstopper fixes only | Chandler ch.18, ch.20 |
| Launch | Did it ship cleanly? | Monitor, hotfix lane | Chandler ch.20 |
| Live / post-launch | What do we learn and update? | Small batches, hypotheses | Keith ch.22; Chandler ch.20 |

**Where sources disagree on Alpha.** Chandler places Alpha at about 50% of the schedule: mechanics working on target hardware, with 40–50% of final art and sound. Fullerton defines Alpha as *feature and experience complete*. **For small teams, use Fullerton's stricter definition**: every feature is in and the game plays start to finish, with placeholder content allowed. A tiny team cannot absorb late features. Chandler's version fits larger, content-heavy productions where art trails code.

**Beta, merged.** Enter Beta when content is complete and features are locked (Chandler: about 75–85% of the schedule, fixes only). Exit Beta at zero top-priority bugs (Fullerton ch.13).

### Kill-gate vs stage-gate (Keith ch.2, ch.17)

- **Kill-gate:** build several cheap prototypes and fund only the winner. Use it in Concept when the idea itself is uncertain. Solo version: 2–3 prototypes of about one week each.
- **Stage-gate:** commitment checkpoints, such as "concept approved" and "production approved". The risk is that saving decisions for gates delays learning. Fix it by having the boss play a build every 1–2 weeks, so the gate only confirms what everyone already knows.

### Sets of Done: maturity tiers (Keith ch.7)

| Tier | Meaning | Expected by |
|---|---|---|
| Prototype | Runs on the dev machine, no crash on the main path | Prototype gate |
| Internal demo | Runs on the target platform; lower performance acceptable | Vertical slice |
| External demo | About 90% of assets final, target performance and budgets met | Public demo, Beta |
| Deployable | Meets all platform and store requirements, polished, no leaks | Release candidate |

Tag each backlog item with the tier it must reach in the current phase. This stops gold-plating prototypes and stops half-finished work slipping into release builds.

### Vertical slice vs horizontal layer (Rogers Level 4, Level 17)

| Approach | What it is | Proves | Risk |
|---|---|---|---|
| Vertical slice | One segment at near-final quality: about 80% final (Rogers), or a 15–20 minute polished chunk (Chandler ch.4) | Final feel, art cost, pitchability | Crunch to polish something that may still change |
| Horizontal layer | Whole game greyboxed first, then fidelity passes | Structure and pacing across the whole game | Never proves final quality; hard to show anyone |

**Recommendation for small teams:** do a short vertical slice (one level, one run, one day-cycle), then greybox the rest horizontally. Lead with horizontal only for systemic or procedural games where pacing across the whole game is the main risk.

### Firm vs fixed dates (Keith ch.10, ch.17)

- **Firm** dates can slip a little if the extra time is clearly worth it.
- **Fixed** dates cannot move: a festival demo, a platform event, a seasonal tie-in. Vary *scope* instead, and never add people late. Late additions slow a project down (Brooks' Law).

Label every date in the plan as firm or fixed.

## How to do it

### Step 1: Pick the phase depth for the request

| Project size | Phases used | Gate count |
|---|---|---|
| Jam / toy (days) | Concept → Prototype → Release | 1 (after prototype) |
| Pitch demo / festival demo (weeks) | Concept → Prototype → Vertical slice (+ Beta-style hardening) | 2 |
| Small commercial game (months) | Full ladder | 5–6 |
| F2P / live game | Full ladder; launch is a minimum viable game (MVG), then live phases repeat | 6+ |

### Step 2: Apply entry and exit criteria per phase

**Concept**
- *Entry:* Request Card filled ([intake](../protocol/intake.md)). The boss confirms the goal.
- *Work:* 2–3 one-line pitches; a player experience goal; 2–3 comparable games; SWOT (strengths, weaknesses, opportunities, threats); first risk list (Chandler ch.5; Fullerton ch.6; Rogers Level 4).
- *Done means:* the one-page pitch is approved, the top 3 risks each have a named prototype that will test them, and exclusions are written down.
- *Deliverables:* [one-page-pitch](../templates/one-page-pitch.md), [risk-register](../templates/risk-register.md), [decision-log](../templates/decision-log.md) entry.
- *Gate question:* "Is this worth a prototype?"

**Pre-production: prototype**
- *Entry:* approved pitch. Each prototype has one testable question.
- *Work:* the cheapest prototype that answers the question: paper, spreadsheet, greybox or a small code demo. Allow 2 days to 2 weeks each (Fullerton ch.7–8). Treat exploratory code as throwaway and never build the shipping game on it (Chandler ch.6). Expose tuning values live.
- *Done means:* the core loop is playable on the dev machine. People outside the team played it without coaching. The evidence answers the question against the experience goal.
- *Gate question:* "Is the core fun enough to invest in final quality?"

**Pre-production: vertical slice**
- *Entry:* core loop proven; 3Cs drafted.
- *Work:* build one representative chunk at near-final quality. Make one finished example of each content type (a "tracer bullet") and time it (Keith ch.8). Lock 3Cs and movement metrics such as jump height and corridor width (Keith ch.10; Rogers Level 5). Check performance on the weakest target device (Keith ch.12). Prove the asset pipeline end to end. Write the style bible and asset specs (game-art).
- *Done means:* the **production readiness gate** passes (Keith ch.2, ch.10, ch.12):
  - [ ] Core loop is fun with controller in hand, at target frame rate, on the weakest spec.
  - [ ] Metrics are locked, so no ledge or door sizes get retrofitted later.
  - [ ] The cost of each content type is measured. Keith's target is narrowing remaining-content uncertainty from about ±20% to about ±5%.
  - [ ] The full content list is sized and a scope ladder (minimum/target/stretch) exists ([scope-and-risk](scope-and-risk.md)).
  - [ ] Economy and monetization are tested, if the game is F2P or live.
- *Gate question:* "Commit to building all of it, at this scope, for this cost?"

**Production**
- *Entry:* readiness gate passed; schedule re-planned from *measured* costs.
- *Work:* content flows through a work-in-progress-limited board ([agile-iteration](agile-iteration.md)). Each asset type enters mass production on its own once its spec is stable, not on a calendar date (Keith ch.2). Keep a playable build weekly and run outside playtests every few weeks. Store page and community work begin (game-business).
- *Done means (= Alpha entry):* every feature is implemented and no unknown systems remain.

**Alpha**
- *Entry:* feature complete.
- *Work:* remove unbuilt feature stories from the backlog (Keith ch.9, ch.15). Finish content. Start formal bug tracking. Run wider external playtests. Do performance passes. Prepare the text freeze for localization.
- *Done means (= Beta entry):* content complete, features locked, user-facing strings final, no known blockers on the critical path.

**Beta**
- *Work:* fixes, balance, polish, hardware compatibility QA, localization QA, store assets, age ratings. On PC, run compatibility QA at Beta and again at release candidate (Hill-Whittall ch.3).
- *Done means:* zero blocker and critical bugs (Fullerton ch.13), the known-issues list is approved, and performance targets are met.

**Release candidate (RC)**
- *Work:* produce numbered candidate builds and run the full test plan (Chandler ch.18). Fix showstoppers only. Every fix produces a new RC plus a regression pass.
- *Done means:* the release sign-off checklist is complete and the boss has signed ([roles-and-handoffs](roles-and-handoffs.md)). Store and certification windows have passed.

**Launch**
- *Work:* ship. Monitor crashes, reviews and community. Publish release notes with known issues and workarounds (Chandler ch.20). Keep an emergency fix lane open.
- *Done means:* the live build is stable, the first patch is planned and the post-mortem is booked.

**Live / post-launch**
- *Work:* hotfix critical crashes *only*. Scheduled updates bundle high-value fixes and small quality-of-life changes without feature creep. Check loud forum complaints against telemetry before acting (Chandler ch.20). New features ship as hypotheses with a measurable expected result (Keith ch.22). See game-business live ops.
- *Done means:* each update ships with a changelog and a short review of what happened compared with what was expected.

### Step 3: Run a gate review

1. **Freeze the gate build** a day or two before the review and check it against the phase's definition of done.
2. **Write a one-page gate memo:**
   - exit criteria, each marked pass or fail with evidence;
   - playtest findings;
   - updated cost and date forecast;
   - top 3 risks;
   - a recommendation (go, re-box, pivot or kill) with the reason.
3. **The boss plays the build for 10–20 minutes.** If they have not played anything in weeks, expect surprises. Fix that cadence (Keith ch.17).
4. **Record the decision** in the [decision log](../templates/decision-log.md) and update the plan.

| Decision | Use when |
|---|---|
| **Go** | All must-pass criteria pass |
| **Re-box** | Evidence is promising but incomplete. Run one more fixed timebox with a narrower question; at expiry, ship, re-box or cut (Chandler ch.7) |
| **Pivot** | Something *else* in the build is fun. Follow it rather than forcing the original plan (Fullerton ch.4) |
| **Kill** | The core question was answered "no", or the forecast cost exceeds what the boss will spend. Ignore what has already been spent |

### Step 4: Build the milestone plan

1. Fix the launch date and label it firm or fixed.
2. Work backward and block out external windows: store page review, ratings, platform certification (if any) and festival deadlines. Also block music and voice delivery. Chandler wants final music mixes and stems about 6 weeks before launch, and music rights signed about a month before (Chandler ch.16).
3. Reserve integration, hardening and polish blocks *before* filling in production.
4. Place Beta, then Alpha, using the proportions below. Pre-production comes first, with an honest note that its length is uncertain until the slice gate.
5. For each milestone, write the one-sentence definition of done and the exit criteria. Add a **milestone matrix**: rows are disciplines, columns are milestones, and each cell states what "shippable" means for that discipline at that point (Chandler ch.4).
6. Re-plan after the vertical slice using measured costs. If the slice took 4× the estimate, cut scope at once instead of hoping. Keith describes a team whose first city took 4× its estimate; they cut from six cities to two polished ones and hit launch (Keith ch.10).
7. Deliver the plan with [templates/milestone-plan.md](../templates/milestone-plan.md).

*Illustrative layout for a 12-month solo premium PC game.* This applies Chandler's proportions; replace it with measured costs after the slice.

| Concept | Prototype | Slice | Production | Alpha | Beta | RC + launch |
|---|---|---|---|---|---|---|
| ~2 wks | ~4–6 wks | ~6–8 wks | to ~month 6 | ~month 6 | ~month 9–10 | ~months 11–12 |

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Levels keep being rebuilt during production | Production started before metrics and 3Cs locked | Return to slice-level work for that content type; freeze metrics before resuming |
| "90% done" for months | Done is defined by effort, not a playable build; no exit criteria | Write a one-line definition of done and a burn-down of the content list |
| Alpha keeps slipping | Features still being added; no scope ladder | Cut to the target tier; remove unbuilt feature stories |
| New features appearing in Beta | Feature lock not enforced | Change control ([scope-and-risk](scope-and-risk.md)); new ideas go to the post-launch backlog |
| Boss surprised or unhappy at a gate | Boss has not played a build in weeks | Send a playable build or 2-minute video every 1–2 weeks |
| Launch slips for store, rating or certification reasons | External windows missing from the plan | Re-plan backward with those windows blocked |
| Every part "done" but the build is broken | No integration time | Add an integration and hardening block before each milestone |
| Prototype code is now the shipping game | Throwaway code was kept | Budget a clean rebuild of core systems at the start of production |
| Vertical slice cost 3–4× the estimate | Normal discovery | Re-scope from measured costs now; never assume later work will be faster |
| Pre-production never ends | No timebox on discovery | Set a box per question; at expiry go, re-box once or kill. Fullerton cites killing failing pre-production around 6 months at AAA scale; scale this down |

## Checklist

- [ ] Every phase in the plan has a one-sentence definition of done and objective exit criteria.
- [ ] Every milestone is judged on a playable build with a stated Set of Done tier.
- [ ] Each gate has a recommendation (go, re-box, pivot or kill) recorded in the decision log.
- [ ] The production readiness gate passed before mass content work started.
- [ ] Launch date is labeled firm or fixed; external windows are blocked out backward.
- [ ] Integration, hardening and polish blocks exist and are not the first thing cut.
- [ ] Alpha means feature complete; Beta means content complete plus feature lock.
- [ ] The boss plays a build at least every 1–2 weeks.
- [ ] The plan was re-forecast after the vertical slice using measured costs.
- [ ] A post-mortem is scheduled after each major milestone and after launch.

## Numbers and rules of thumb

These are heuristics; replace them with your own measured data as soon as you have it.

| Rule | Value | Source |
|---|---|---|
| Vertical slice size | ~15–20 min of play; ~80% final quality | Chandler ch.3–4; Rogers Level 17 |
| Alpha position | ~50% of schedule (example: month 12 of 24) | Chandler ch.4 |
| Beta position | ~75–85% of schedule (example: months 18–20 of 24) | Chandler ch.4 |
| Rapid prototype window | 2 days to 2 weeks; longer is a warning sign | Fullerton ch.7 |
| Exploratory prototype | Often under a week, 2–3 people | Chandler ch.6 |
| Content uncertainty before production | Narrow from ~±20% to ~±5% | Keith ch.10 |
| Hidden integration and bug debt | ~3 weeks on a team project; scale down but never zero | Chandler ch.4 (Taylor) |
| Music delivery | Final mixes + stems ~6 wks before launch; rights signed ~1 month before | Chandler ch.16 |
| Platform certification | 2–20 days per cycle; a failure restarts the clock (verify current) | Chandler ch.4, ch.20 |
| Age-rating turnaround | Varies by board, roughly 10–45 days; digital questionnaire systems can be faster (verify current) | Chandler ch.14, ch.20 |
| Polish leverage | Much of perceived quality emerges in the final ~10% | Fullerton ch.13 |
| PC compatibility QA | Twice: at Beta and at release candidate | Hill-Whittall ch.3 |

## Genre notes

| Project type | Milestone guidance |
|---|---|
| Premium PC indie | Plan a public demo around Beta quality, clearly marked as work in progress (Hill-Whittall ch.2). Festival dates are fixed dates. Announce a release date only once confirmed (Hill-Whittall ch.2, ch.7). |
| Early Access | Enter only with a working core loop and the headline features (Hill-Whittall ch.8). A crashy Early Access build kills buyer trust (Keith ch.23). After entry, each update runs a mini-ladder: prototype → build → harden → release. |
| F2P / mobile | Launch is a minimum viable game: a small, complete, bug-fixed feature set (Chandler ch.4; Keith ch.10). Test monetization and the economy in pre-production, and test on weak and mid-range devices (Keith ch.2, ch.12). A soft launch in limited markets before global release is common (industry practice). |
| Console | Build platform requirements in *during* production, not at the end (Hill-Whittall ch.2). Plan for certification resubmission loops. |
| Online multiplayer | Prove networked movement and physics in the prototype (Keith ch.7, ch.12). Load-test before Beta (Chandler ch.4). |
| Narrative / voice-heavy | Record cinematic voice early and in-game voice late (Chandler ch.16). The text freeze at Alpha drives the localization schedule. |
| Pitch or festival demo only | Stop at the vertical slice plus a one-week hardening pass (Keith ch.9). |
| Fixed-date tie-in | Ship date-critical content first; scope is the only variable (Keith ch.10, ch.17). |

## Pitfalls

- Treating a gate as a slideshow instead of a playable build.
- Letting the prototype become the product without a clean rebuild (Chandler ch.6; Fullerton ch.8).
- Showing placeholder art to the boss or partners without framing; it invites nitpicking of unfinished work (Chandler ch.6). Say which parts are placeholder before they play.
- Starting levels, cutscenes or voice before the 3Cs lock (Rogers Level 5; Keith ch.10).
- Calendar-driven production entry for every asset type at once (Keith ch.2).
- Scheduling overtime to hit a milestone. Output at 60 hours a week falls below the 40-hour baseline within about five weeks (Keith ch.16).
- Spending money before a funding milestone has actually been paid (Fullerton ch.13, ch.16).
- Copying another game's milestone content or structure wholesale. Borrow the principles; the game stays original.

## Related modules

- [agile-iteration.md](agile-iteration.md): how work runs inside each phase
- [scope-and-risk.md](scope-and-risk.md): scope ladder, estimates, risk register
- [roles-and-handoffs.md](roles-and-handoffs.md): QA, release sign-off, post-mortems
- [pitfalls.md](pitfalls.md): classic project failure patterns
- [../templates/milestone-plan.md](../templates/milestone-plan.md) · [../templates/one-page-pitch.md](../templates/one-page-pitch.md) · [../templates/decision-log.md](../templates/decision-log.md)
- [../protocol/acceptance.md](../protocol/acceptance.md): self-review before any gate memo
- game-design: [prototyping](../../game-design/references/13-design-process-and-prototyping.md), [playtesting](../../game-design/references/14-playtesting.md)
- game-business: [Steam launch](../../game-business/references/06-steam-launch.md), [live ops](../../game-business/references/04-live-ops.md)

## Sources

- Heather Maxwell Chandler, *The Game Production Toolbox* (2020)
- Clinton Keith, *Agile Game Development: Build, Play, Repeat*, 2nd ed. (2020)
- Tracy Fullerton, *Game Design Workshop*, 5th ed. (2024)
- Scott Rogers, *Level Up! The Guide to Great Video Game Design* (2010 edition text)
- Richard Hill-Whittall, *The Indie Game Developer Handbook* (2015)

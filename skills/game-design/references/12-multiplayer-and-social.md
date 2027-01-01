# Multiplayer and social systems

Before specifying a lobby, decide what another human adds to the moment of play. Return the player relationship, interaction rules, match lifecycle, population assumptions, safety controls and evidence that the experience survives uneven skill and interrupted play.

## Choose a relationship

| Intended value | Arrangement | What can go wrong | Prototype first |
|---|---|---|---|
| Shared discovery | Cooperative, complementary information | One expert directs every move | Split information and local authority, swap seats on a second run |
| Mastery against a rival | Direct synchronous competition | An early mistake makes the rest hopeless | Equal starts, short rematches, readable counters |
| Friendly comparison | Asynchronous races or score challenges | Different versions or tools make times incomparable | Record rule version, course and assist conditions, compare personal bests first |
| A living place | Low-pressure presence and trade | Spam, exclusion, inflation, off-hours emptiness | Combine a complete solo loop with optional bounded contributions |
| Team identity | Small-group coordination against another team | Role shortages and blame | Flexible duties, shared objectives and recognition for support |
| Local companionship | Shared controller, couch co-op or split screen | Camera drag, tiny UI, dominant player | Test seating distance, controller recovery and divergent movement |

Match the dependency to the availability of partners. Forced synchronous play needs overlapping players in compatible regions, modes and skill ranges. A solo route or clearly labeled asynchronous option can preserve value when the population is small. Do not disguise bots as people.

## Design a cooperative decision

Start with a real dependency. One partner has information, position, timing or a tool the other lacks. Give each an independent judgment and a way to recover a partner's error. Include a non-voice path. If progress requires perfect coordination, provide a safe rehearsal and a clear restart.

### Example · two-person canal lock

The upstream player controls water flow and can see a surge forecast. The downstream player sees the cargo's tilt and controls a movable guide rail. Each can place a short-lived direction ping and signal readiness. Opening the gate moves the cargo. Steering early saves time but increases tilt. Closing the gate briefly gives the other person a chance to recover. Both see the shared result and can request a reset.

- **Novice with expert.** Hide the other player's precise local readout, keep shared goals visible, and let each make a choice that cannot be reduced to repeating a spoken instruction. Observe who initiates, whose suggestion changes play, and who waits without agency. If the novice can leave the controls untouched, revise the dependency.
- **Silent strangers.** The forecast, tilt state, intent and ready status each need distinguishable icons or motion with labels and alternative cues. Test without voice, color or precise pointing. Rate-limit repeated signals and allow mute without hiding official warnings.
- **Dropout.** Freeze at a safe gate, allow a defined reconnect window and offer a solo switch or consensual exit. Preserve banked progress. On resume, restore role, gate state and cargo position before applying new input. Never grant cargo twice.
- **Solo fallback.** Pause time while switching stations and display the last reading. This preserves planning. It cannot demonstrate that another human feels useful, which requires a paired test.

## Specify the match lifecycle

Write an authoritative state table. For online APIs, consult the [engine protocol](../../game-director/engine/engine-protocol.md). The following defines behavior independently of implementation.

| State | Owner and transition | Exit or conflict policy | Evidence |
|---|---|---|---|
| Invite and party | Each participant accepts. Eligible party chooses mode | Decline privately. Resolve mixed versions, blocked connections and missing content before queuing | Party integrity, invitation failure reason |
| Queue | Match service reserves a compatible set | Cancel returns the party together. State whether acceptance can expire | Wait distribution and abandonment by region and group size |
| Ready and load | Each participant confirms, then loads a consistent ruleset | Timeout offers a safe requeue. No loss for a failed start | Time to interactive control and failed starts |
| Active | Declared authority resolves contested actions once | Explain ties, pause votes, substitutions, surrender, reconnect and host loss | Input-to-result delay, interruptions, contested outcomes |
| Result | Final state settles score and rewards once per match and recipient | Retry delivery safely after interruption, distinguish void from defeat | Reconcile rewards, rank changes and outcome screen |
| Return | Players choose rematch, group exit or report | Respect blocks and consent. Provide an exit even if another player stalls | Rematch, exit, report and successful recovery |

Define the observable result of simultaneous pickup, disconnected host, merged reconnect and match end, and leaving during reward presentation. Decide whether a late joiner can affect rank and rewards. Avoid assigning a competitive loss to ordinary cancellation before a playable match. For repeated disruptive quitting, use proportionate rules, an explanation and an appeal path.

## Match quality and population

1. **Separate hard constraints from preferences.** Compatible rules, access, safety restrictions, party integrity and a tested playable network envelope are constraints. Skill distance, map preference or role flexibility may soften with wait time. Make any material change visible. Never match for spending pressure.
2. **Estimate arrivals, not just monthly users.** In a simplified stationary queue with no refusals, the first of k solo players needs k−1 further compatible arrivals. At 3 arrivals/minute, a six-person game waits about 5/3 minutes on average for that first arrival's group to fill. Split the same traffic evenly into three modes and this becomes roughly five minutes per mode. This is an illustration, not a percentile forecast. Existing queues, parties, ratings and abandonment change it.
3. **Model the tails.** Replay anonymized or synthetic arrivals by hour, region and party size. Track median and high-percentile waits, timeouts, canceled queues, match quality and ability to finish. A low wait among successful matches can hide everyone who gave up. Reduce fragmentation before weakening fairness.
4. **Separate rank, skill estimate and uncertainty.** A visible season badge may describe progression. A matchmaking estimate predicts relative performance. New or returning players need uncertainty-aware placement and monitoring. Check calibration by predicted win bands, side advantage, party composition, map and version. A global 50% win rate in a two-sided zero-sum game is largely built in.
5. **Test meaningful recovery.** Plot time between a practically decided outcome and the actual end. Compress dead time, preserve decisions through alternative goals or give a respectful concession. Hidden outcome manipulation can undermine skill learning and trust.

### Competitive and social failure checks

- **Counterplay.** For each high-impact action identify what the opponent can see, when they can respond and what it costs. Check an experienced coordinated group against strangers. A counter locked behind spending is an access problem.
- **Free riding and griefing.** Trace who can deny progress, hoard shared rewards, stall votes, spam signals or pressure another player. Bound unilateral harm. Reward contribution without reducing healing or coordination to a single farmable score.
- **Communication safety.** Provide mute, block, report, privacy controls, moderation ownership and clear outcomes. Minimize personal information. Use safer defaults and appropriate review for young audiences. A public leaderboard or user-generated content system creates ongoing moderation work.
- **Accessibility.** Preserve essential cues when chat is off. Test a player using slower input, larger text and no voice. Keep control over joining and leaving. Online coordination can be inaccessible even when each individual action is easy.
- **Measurement.** Two teammates influence each other. Compare interventions at party, match or cluster level where appropriate, accounting for repeated players. Use [experiment guidance](../../game-business/references/09-analytics-and-ab-testing.md) before interpreting results.

## Acceptance

Demonstrate one normal game, a skill mismatch, the lowest-population path, a contested action, an interruption and a post-match remedy. Record who benefited, who waited and whether both parties could explain the result. Use the [feature brief](../../game-director/templates/feature-brief.md), [playtest script](../templates/playtest-script.md) and [economy ledger](06-economy-design.md) for shared rewards.

## Build a population that gives different people a reason to stay

Use interests as hypotheses about a session. A person can explore after work, compete with friends on the weekend and teach a newcomer next week. Treating a player as one immutable personality can exclude someone from exactly the experience they are ready to try. Instead trace the exchanges made possible by a feature. Record what one person can do, what another receives and what can go wrong when the first group becomes unusually powerful or scarce.

| Interest today | Useful action at the canal | Value to someone else | Harm if left unbounded | Design response |
|---|---|---|---|---|
| Discover | Chart a safe current | A newcomer gets a route hint | Every secret appears before discovery | Opt-in partial hints, personal exploration record |
| Master | Finish a difficult run with low cargo loss | A partner learns a new timing | One optimal route crowds out the rest | Rotate route conditions and honor distinct contributions |
| Belong | Organize a practice crew | Strangers get a low-pressure invitation | A clique can gate ordinary progress | Open practice, private invitations, independent progression |
| Compete | Accept a speed challenge | Rivals receive comparable ghosts | Repeated targeting or public humiliation | Explicit opt-in, limited rematch, private comparison and exit |
| Help | Take a teaching shift | The learner gets an explanation | Mentors can commandeer the controls | Learner initiates hints and retains the relevant action |

Draw a small interaction graph. For each role put incoming benefits on one side and obligations on the other. Remove the largest guild, the experienced helper and the daily visitor in turn. Can a new player still start? Does a returning member find something they own? If the community needs regular teaching, let teaching be rewarding through participation or visible appreciation with consent. Avoid paying by positive rating alone. That can reward reciprocal voting or punish a mentor who takes difficult assignments.

Consider a schedule with 60 newcomers per hour and 12 available mentors. If a guided trip occupies a mentor for 15 minutes, each can complete at most four trips per hour without breaks. At one learner per trip, 48 places leave 12 unmet even before cancellations. A two-learner lesson doubles theoretical seats to 96, but a spectator role may undermine learning. Test a rotating third responsibility, a shorter optional practice lock and an asynchronous annotated route. Count learners who later operate a station independently. Seating every learner may still fail that measure.

### Choose the smallest social surface

- **Presence without dependency.** Show anonymous traces of recent traffic, a restored dock or a contribution counter with a meaningful time window. A quiet server should still look intentional. Avoid fictional activity represented as real people.
- **Asynchronous help.** A saved practice route needs a rule version, aid flags, expiry behavior, author visibility, moderation and a fallback for incompatibility. A recipient should be able to dismiss an old challenge without notifying or penalizing anyone.
- **Invitation.** Let the sender preview what is shared and the receiver see expected time, role, skill requirement and permitted communication. Keep rejection private and make repeated requests controllable. Check return to a solo task when the invitation expires.
- **Persistent group.** Specify joining, leadership succession, inactivity, opt-out, ownership of common resources, dissolution, removal and appeal before adding a treasury or competitive season. A contribution should not turn leaving a group into loss of unrelated personal progress.
- **Direct competition.** Offer bounded rivalry with an explicit start, stakes and end. A duel that one side can extend forever is an ongoing moderation problem. Analyze rematches and withdrawals as well as completed wins.

Test the whole relationship with two paper identities before writing a social menu. One starts a challenge, the other declines. Then change roles. If ordinary play, previous rewards or safe communication depend on accepting, revise the incentive. A healthy loop also works on the evening when a friend is unavailable.

## Quantify a competitive layout before reading its win rate

Make a top-down graph of spawns, decisions, first cover, objective edges, resupply, lines of sight, retreat and respawn exits. Label each edge with travel time for representative movement kits, time exposed, information available and whether a player can turn back. Include vertical traversal, acceleration, doors and collision congestion. A perfectly mirrored footprint can produce different outcomes with a biased camera shoulder, sunlight direction or a one-way drop. Consult [level design](08-level-design.md) for spatial iteration.

Consider a contested lock. Team North travels 42 m at an idealized 6 m/s and opens a 1.2 s gate. Team South travels 48 m at the same speed with no gate. The North arrival is 8.2 s and South arrives at 8.0 s. Now add 0.6 s to deploy cover. North cannot get ready until 8.8 s. If South controls the approach at 8.0 s, its first uncontested threat window is 0.8 s. A weapon with a 0.9 s visible preparation and one with an immediate effect exploit the same map differently. Measure first **effective** action with the actual kit.

| Map check | How to measure | What can reverse the recommendation |
|---|---|---|
| Opening race | First useful sight, shot, contest and defensive setup from spawn | Early access may be compensated by deliberate exposure or scarce resources |
| Exposure | Sum vulnerable time along the actual path and find the longest unbroken crossing | Multiple threats overlap. A nominal wall may fail for a taller avatar |
| Alternative route | Travel cost after learning the main lane is blocked | An escape discovered only after commitment gives no counterplay |
| Reinforcement | Defeat to respawn plus safe return, including waves and regrouping | Defenders may retake forever if their return precedes the objective interaction |
| Spawn pressure | Time until a new player can see a threat, reach cover and choose either exit | An enemy may cover both exits from one safe location |
| Objective information | Time between first actionable cue and irreversible loss at each spawn | Audio-only cues, camera occlusion or visual effects may shorten the real window |

In the same example, an exposed crossing of 12 m at 6 m/s lasts 2 s. Put a usable shelter halfway and initial exposure still totals 2 s if speed is unchanged, but the longest uninterrupted stretch falls to 1 s. If a defender's recovery lets the runner cross the second segment after a bait, the new route changes strategy. If both halves remain visible from above, the shelter changes little. Draw the angle, play both sides with identical loadouts, then repeat with a different ranged option. Preserve side labels when swapping teams.

Use paired side swaps and log order, party composition, role, map variant and objective phase. Familiarity can favor the second round regardless of side. Counterbalance who plays first and recruit another group for first-use claims. For 40 completed rounds with 24 North wins, a raw 60% invites diagnosis. It cannot by itself establish a structural advantage, particularly if one party accounts for many rounds or early departures are excluded. Cross-check arrivals, first pressure, resource denial, recovery and voluntary exits. Change one edge or cover angle and test a fresh encounter.

## Resolve a disputed outcome fairly

Define an authority for shared gameplay state. In a server-led match, clients send intended actions and can show provisional feedback. The match authority decides eligibility, state transitions and the final result under published rules. A local prediction must be able to return to the accepted state. For a local party game one process can own the same rule. For asynchronous comparisons, separate incomparable versions, modifiers and assist categories where they actually change the scored result. Preserve access to play.

1. **Pick a rule for ties.** A single crate can be awarded by an agreed initiative order, shared, or returned for a new contest. Explain the tie visually. An earlier local animation is unreliable evidence for deciding between two machines. Keep a stable result after reconnect.
2. **Budget perceived delay.** Draw input, local response, decision, confirmation and visible correction on one trace. Rehearse representative connection quality, delayed confirmation and an ordinary loss of connectivity in a controlled test. Show provisional pickup separately from committed inventory. Track corrections that change a decision and check whether they can be understood.
3. **Reconcile once.** Distinguish the match result, grant to each eligible player, presentation of the reward and lookup of prior results. Retry an interrupted presentation without creating another reward. After a service interruption resume from the committed ledger and explain any pending state.
4. **Handle suspected unfair play conservatively.** Specify authoritative scoring, valid play boundaries, replay review, proportionate responses and an appeal route. An unusual score, a connection correction or a group of reports is a reason to review context. Compare exceptional skill, accessibility options, legitimate rule combinations and service errors before imposing a sanction. Keep high-impact decisions reviewable and limit record access.
5. **Protect the ordinary participant now.** Mute and block can restore control immediately. Reporting must not require remaining in an abusive match. Provide an understandable category, minimal relevant evidence, acknowledgment and follow-up compatible with others' privacy. Design a path for reports against a group leader. Test in the language and input mode of the affected player.

### Make operations part of the prototype

A queue of safety cases is production work. In a fictional launch day, 500 completed matches produce 30 distinct review cases after grouping related reports. At an assumed ten minutes each, that is five staff hours before appeals, escalation, coverage across languages or follow-up. A two-hour allocation leaves a backlog even if the reporting UI works perfectly. Reduce exposed communication surfaces, narrow the rollout or fund coverage. Do not hide reporting to lower the count. Track time to first protective action, unresolved age of cases, repeat harm and overturned decisions alongside report counts. Increased reporting can reflect a more usable tool.

Walk a disruptive situation with a silent participant, a helper and a moderator. One player repeatedly pings over official hazard cues. The recipient mutes the player and still sees the canal warning. A report can be filed after leaving. The helper can finish or exit without forfeiting unrelated progress. The reviewer can identify the event with a minimized case record and document a remedy. Repeat with a false report, a blocked sender in a rematch and a disconnected recipient. Verify the player-facing result and the operational burden separately. Consult the [player protection review](../../game-business/checklists/monetization-ethics.md) whenever rewards, social pressure or spending intersect.

Use social features to create mutual value. Compare invitations accepted voluntarily, subsequent solo competence, matches finished after a role swap, recovery from a mistake and return without reminders. Separate genuine preference from an obligation enforced by the group. If the feature improves group retention while making solitary completion significantly worse, report both effects and test a viable independent route.

## Sources

Fullerton, *Game Design Workshop*, ch. 3 on interaction patterns. Bartle, *Hearts, Clubs, Diamonds, Spades*, on player interests in social worlds. Sylvester, *Designing Games*, chs. 5–7 on decisions, balance and multiplayer behavior. Schreiber and Romero, *Game Balance*, chs. 12–16 on competitive play, ratings and evaluation. Fields, *Mobile & Social Game Design*, on social features and asynchronous competition. Totten, *An Architectural Approach to Level Design*, on multiplayer space and sight lines. The state table, queue estimate and moderation practices are original design applications. Verify current platform safety requirements separately.

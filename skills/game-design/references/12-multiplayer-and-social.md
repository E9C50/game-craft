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

## Sources

Fullerton, *Game Design Workshop*, ch. 3 on interaction patterns. Bartle, *Hearts, Clubs, Diamonds, Spades*, on player interests in social worlds. Sylvester, *Designing Games*, chs. 5–7 on decisions, balance and multiplayer behavior. Schreiber and Romero, *Game Balance*, chs. 12–16 on competitive play, ratings and evaluation. Fields, *Mobile & Social Game Design*, on social features and asynchronous competition. The state table, queue estimate and moderation practices are original design applications. Verify current platform safety requirements separately.

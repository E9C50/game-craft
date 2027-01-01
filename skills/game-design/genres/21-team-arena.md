# Team arenas, MOBAs and objective competition

Choose the map decision the team must make together. The design should offer useful information, a real sacrifice and a chance for opponents to respond. Deliver an objective timeline, role coverage matrix, recovery model, queue feasibility check and low-population plan.

## Design the contest

Start with two routes and one shared objective. Mark spawn, vision, safe fallback, resource income, travel times and the opponent's possible approach. State whether players know the objective schedule, what interrupts capture, how ties resolve and what each member receives. Ensure a team missing a specialist has some route to contribute. Add roles by distinct decisions such as scouting, protecting a channel or forcing movement, avoiding a dominant combination with no accessible counter.

**Example.** A courier produces 6 score per second while escorting a cart. Leaving for a beacon costs 8 s out, 6 s capturing and 8 s back, or up to 132 forgone score if nobody covers the cart. The beacon yields 180 on success. Ignoring denial and future position, the expected direct return is favorable only above 132/180 ≈ 73.3% success. If an ally keeps half of the cart output, the opportunity cost falls to 66 and the threshold becomes about 36.7%. A meaningful cooperation mechanic has changed the decision. Recompute when a captured beacon also denies enemy points, travel is contested or death adds downtime.

## Tune the match arc

1. Teach local objectives, show the first rotation opportunity and provide a safe point to inspect tactical information. Make enemy commitment visible early enough to reorganize. A marker arriving after the last response window is decorative.
2. Track resources that compound a lead. A victory granting damage, map income and faster re-entry can decide the match twice. Compare the last plausible comeback time with match end. Use visible alternate objectives, returns that taper, or a credible concession path. Avoid covertly changing combat results.
3. Validate a close final contest. Map positioning, reserves and earlier commitments should matter. A last-minute objective worth more than all earlier play can make the opening feel pointless. A hopeless defense with no exit wastes player time.
4. Test contribution beyond kills, including saves, disruption, transport and creating safe space. A score rewarding only final hits can discourage useful team behavior. Check whether measured actions can be farmed while intentionally ignoring the win condition.

## Operations and model

Estimate compatible arrivals by region, mode, party size and hour. Test solo versus organized parties, role shortages, an early disconnect, overtime, reconnect during settlement and a long queue. Give non-voice coordination, mute, block, report and fair recovery. Compare outcomes by side, skill, role, patch and party structure. A global team win rate near 50% cannot reveal a map-side advantage.

Premium can work for small private-group competition with a useful practice or bot path. F2P needs population, sustained balance, hosting and moderation. Keep counterplay, information and hit readability outside paid advantages. Cosmetic variants must preserve recognition, including at the edge of the camera.

## Recompute an objective when the team changes

At a 60% chance of success, the beacon's expected direct award is 108. Relative to abandoning the cart completely the change is 108 − 132 = −24. With an ally preserving half the escort output it becomes 108 − 66 = +42 before accounting for that ally's alternative action. If the covering ally would otherwise earn 50 independent points in the same period, the team change is 42 − 50 = −8. A good personal score can cost the team. Show the opportunity cost and record whose decisions the reward actually reinforces.

Now suppose a failed capture adds ten seconds before the courier can resume escort. With no coverage, forgone escort output on failure rises by another 60. Let p be the capture probability and assume no extra delay on success. The expected net becomes `180p - 132 - 60(1 - p)`, or `240p - 192`. It crosses zero at 80%. A simple 73.3% threshold no longer applies. If that delay also overlaps a fixed respawn wave, model the real phase instead of applying a constant. Check whether the objective still makes sense as a denial action when the opponent would score.

### Test the shared map at decision speed

Make a timeline of first public announcement, first actionable sight, last departure, first possible contest, capture completion and reinforcement. A 12-second warning may look generous until an approach takes eight seconds and the team needs five to regroup. A faster role can arrive alone but may lack the ability to hold. Compare a nearby spawn, distant spawn, return after defeat and a team finishing another objective. Show the warning in a readable location even when the player is protecting the cart.

Use mirrored sides and role swaps. Count objective contests, unopposed captures, time to first useful contribution, periods with no viable recovery and outcomes after a teammate leaves. A dominant strategy can be hidden by two teams using the same dominant composition. Test a credible alternative, one role unavailable and a group that communicates only through supported signals. Check whether a free roster can actually interrupt a channel and survive the approach.

### Preserve a reason to queue again

Offer a short recap that makes escort, interruption, protection and timely retreat visible without creating a single score that rewards selfish behavior. Compare voluntary rematches with forced season tasks. Measure wait, party breakup, time after the last plausible comeback, reports and successful reentry separately. Make decline and exit behavior clear. A faster queue that regularly creates one-sided games can reduce the next night's population.

Premium groups can host a stable private ruleset or practice scenario. In F2P preserve objective timing, target recognition, map visibility and access to relevant counters. Before a new season, retest the strongest cosmetic overlaps in both lighting states. Keep the shared-pool and long-term roster economy outside the match unless a specific interaction and fairness rule justifies them.

## Working references

Use [matchmaking and fairness](../references/12-multiplayer-and-social.md), [analytics](../../game-business/references/09-analytics-and-ab-testing.md) and [live operations](../../game-business/references/04-live-ops.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

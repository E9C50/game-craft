# Fighting games and head-to-head frame strategy

Use when both opponents continually read each other's spacing, commitment, defensive choices and habits. For a primarily authored enemy encounter or groups of enemies start with [action combat](01-action-combat.md). For this track, a move's strength depends on the opponent's legal replies from the resulting state. Deliver a move table, response matrix, two test situations, training feedback and an online comparison when relevant.

## Prototype the neutral game

Give two original rivals identical movement before introducing asymmetry. Define walking speeds, backward movement, dash startup and recovery, jump arc, blocking direction, crossing rules, ground height, arena bounds and where the round resets. Distinguish the character's vulnerable region, attacking volume, body obstruction and any protected interval. A wide animated coat does not automatically extend a damaging move. Make the interaction readable at normal speed.

Begin with a fast close check, a longer commitment, a throw against passive defense and one way to evade a throw. Include a visible resource for a stronger escape if needed. Test each choice against a waiting opponent, someone moving into range, someone leaving and someone expecting the move. If holding guard and waiting always produces the best reply, introduce a real cost or different threat. If every commitment can be canceled to safety on reaction, the attacker may have too little to risk.

## Read exact timing and range together

Use 60 simulation ticks per second. Define the first accepted command as local tick 0. An attack with first active offset 5 can hit at tick 5, after five elapsed intervals. Intervals are half-open. The tables below give **elapsed offsets**, avoiding ambiguity about whether a published frame count includes the input tick. Block lock begins at contact. Exclude common freeze from both clocks in this exercise. Assume no cancel, movement, push during lock or additional protection unless specified.

| Move | Active offsets | Actionable again | Defender lock on block | Nominal reach |
|---|---|---:|---:|---:|
| Check | [5,7) | 15 | 8 ticks | 1.1 m |
| Sweep | [11,14) | 33 | 14 ticks | 1.8 m |
| Reach | [9,12) | 26 | 12 ticks | 1.6 m |

For the sweep blocked on tick 11 the defender is free at 25. The attacker is free at 33. Defender advantage is eight ticks. An immediate check first hits at 30, three ticks before recovery. Reach first hits at 34, one tick too late for this strict guarantee. If the sweep connects on its last active tick 13, the defender is free at 27 and the advantage shrinks to six ticks. A check can hit at 32. A one-tick delay puts contact at 33, where tie and guard rules matter.

Now add a separation of 1.35 m after block, measured between the reference points used to define these ranges. Check at 1.1 m falls short by 0.25 m. Moving forward at 0.05 m per tick requires five additional ticks before starting that move if movement and startup cannot overlap. Five movement ticks plus five startup ticks exceed the eight-tick opportunity. Reach is long enough but too slow. The defender may instead gain space, establish pressure or bait another commitment. A timing table alone cannot promise a punish.

### Build an answer matrix

| Situation | First replay | Change on the second replay | Learn from the difference |
|---|---|---|---|
| Long move misses | Defender approaches during recovery | Shorten the approach by one step | Identify the range in which a missed commitment is punishable |
| Close move blocked | Defender presses immediately | Defender waits and guards | Distinguish an actual gap from an apparent visual opening |
| Repeated throw | Defender stays grounded | Defender takes the specified escape | Verify escape timing, protection and throw recovery |
| Corner pressure | Try the cheapest available escape | Remove the shared resource | Check whether a resource-poor player still has a viable read |
| Wake-up | Record the final protected tick | Shift the attack one tick earlier and later | Verify first vulnerable tick and any side-switch ambiguity |
| Simultaneous hit | Resolve equal-priority attacks | Change one protected interval | Confirm trade, round end and visible explanation |

For combinations record hit lock, allowed links, cancel windows, stance requirements, distance after each contact, resource change, damage scaling and escape options. Repeat the cheapest loop near both boundaries. A sequence with falling damage can still keep someone unable to act indefinitely. Verify that the defender actually reaches an actionable state, pushback breaks the pattern or a clearly finite resource ends it. Test whether the route changes for different character sizes.

## Teach a decision and check delivery

Build training playback with an input history, current state, range, visible start and end of recovery, permitted response and ability to repeat a situation from either side. Show one failed reply with a specific reason such as “command accepted, out of range.” Let a new player practice the check, then randomize between the sweep and a shorter approach. Successful reproduction and choosing the reply under uncertainty are different skills.

For networked play compare the offline reference with representative delayed and variable delivery in a controlled test setup. If the game uses rollback, restore the relevant simulation state and replay the same input sequence. Compare final state, resolved hits, resource balances and round outcome. Separate provisional effects from confirmed effects. Check that a corrected frame does not replay a reward, duplicate a loud cue or leave an obsolete hit indicator. Test spectator and replay files against their recorded rule revision. For current implementation details use the [engine procedure](../../game-director/engine/engine-protocol.md).

## Retention and commercial fit

Replayable matchups, learning goals, practice feedback, fair matchmaking and an unpressured rematch can sustain mastery. Track usable replies attempted, repeated one-sided pressure, time without control, return after practice and match quality across experience bands. Overall win rate can hide a single oppressive matchup. Compare side, stage, skill, connection and patch.

**Premium** can support local play, a complete initial roster and clear additions. **F2P** can offer cosmetics or a transparent roster path with meaningful practice against every opponent and free access to needed counters. Never sell frame advantage or let a variant hide reach, facing or a start cue. Inspect competitive readability using the worst two costumes together.

## Working references

Use [responsive control](../references/07-game-feel.md), [animation clocks](../../game-art/references/07-animation.md), [balance](../references/05-numbers-and-balance.md) and [multiplayer](../references/12-multiplayer-and-social.md). All distances, rivals and timing exercises are original. [All genres](_index.md).

# Player Psychology for Designers

[Models](#choose-a-model) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Estimates](#numbers-and-rules-of-thumb) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

Use this module when a design choice depends on how real human brains perceive, attend to, remember, learn, want and feel. That covers HUD and feedback design, teaching a mechanic, choosing a reward schedule, reading playtest results, or making sure the game works for players unlike the team. Every concept below comes with a **design implication** and a **quick check** you can run on a build, mock-up or spec. The underlying model is a pipeline: sensation → perception → attention/working memory → long-term memory. Motivation and emotion modulate every stage (Hodent ch.2). The brain's scarce energy should go to the game's core challenge, never to decoding UI or controls (Hodent ch.1–2). Designs must be original. Other games are cited only to illustrate principles. Never copy their content.

---

## Key ideas

1. **The player experiences your system image, not your intent.** Players build mental models only from what they can see, hear and do. Your design doc doesn't count (Norman ch.1; Hodent ch.2). The game is a tool for producing an experience. It is not the experience itself (Schell ch.2).
2. **Perception is constructed.** Context, culture and expectation shape what players see. Contrast, grouping and silhouette decide what gets noticed at all (Hodent ch.3, ch.11).
3. **Attention is the bottleneck.** Players focused on a task miss obvious things. Splitting attention between two tasks degrades both. Fear narrows attention further (Hodent ch.5, ch.7; Csikszentmihalyi ch.2).
4. **Working memory holds about 3–4 items.** It holds less under stress or in young players. Anything you need players to remember should live in the world or the HUD, not in their heads (Hodent ch.4; Norman ch.3).
5. **Learning sticks through doing, meaning and spaced repetition.** Text read once is forgotten. Transfer to new contexts doesn't happen automatically (Hodent ch.4, ch.8).
6. **Intrinsic needs carry long-term engagement.** Those needs are competence, autonomy, relatedness and meaning. Extrinsic rewards help with onboarding and repetitive tasks, but controlling rewards can erode intrinsic drive (Hodent ch.6; Schell ch.11; Csikszentmihalyi ch.3).
7. **Reward schedules are powerful and morally loaded.** Variable-ratio rewards produce the most persistent behavior, and they are also the mechanism behind gambling. Pick schedules for the player's benefit, not just for retention (Hodent ch.6; Salen & Zimmerman ch.24).
8. **Emotion spills over.** Arousal from lag, ads or a bad menu gets blamed on the gameplay. A fair-feeling loss keeps players. An unfair one drives them away (Hodent ch.7; Crawford ch.6).
9. **Developers are the most biased testers.** The curse of knowledge, hindsight bias and confirmation bias make the team bad judges of clarity and fun. External observation is mandatory (Hodent ch.2, ch.10; Norman ch.5).
10. **Variation within any group is bigger than the differences between groups.** Player types and demographics are prompts for including people. They don't predict how an individual will play (Hodent ch.2, ch.6; Bartle 1996).
11. **Make your game hard only on purpose.** Challenge players on the intended mastery axis. Never challenge their comprehension of UI, controls or rules (Norman ch.6).

---

## Choose a model

[How players perceive, learn and choose](details/psychology-models.md) — Choose among perception, attention, memory, learning, motivation, rewards, emotion, bias and player differences. Start from a behavior you can observe.

## How to do it

### Procedure A: Psychology pass on a feature, screen or encounter
1. **State the intended player experience** in one sentence: emotion plus decision (Schell ch.2).
2. **Perception:** list every cue the player must notice. For each, note its channel, contrast, position (center or edge) and redundancy.
3. **Attention:** at the peak moment, count the simultaneous demands. Mark any new teaching that happens under threat.
4. **Memory:** list what the player must remember. Move every item you can from their head into the world.
5. **Learning:** for anything new, decide how it's introduced (doing in context), when it's repeated (spaced, in a new context) and what failure costs on the first try (nothing fatal).
6. **Motivation:** name which SDT need this serves and which reward contingency applies. Run the overjustification and wanna/hafta checks.
7. **Emotion:** check the three levels and any carryover irritants nearby.
8. **Differences:** run grayscale, muted, one-handed, low-vision and novice-vs-veteran passes.
9. **Deliverable:**

```markdown
## Psych pass: <feature>
Intended experience: <emotion + decision>
| Stage | Finding | Severity (Crit/Med/Low) | Fix | How we'll verify |
|---|---|---|---|---|
| Perception | ... | | | |
| Attention | ... | | | |
| Memory | ... | | | |
| Learning | ... | | | |
| Motivation | ... | | | |
| Emotion | ... | | | |
| Player differences | ... | | | |

Intentional difficulty (do not "fix"): <list>
```

### Procedure B: Cognitive load budget for a critical moment
1. Freeze the hardest five seconds of the encounter.
2. List streams: visual threats, HUD changes, text, VO, music cues, timers, inputs required.
3. Tag each one *essential* (the intended challenge) or *incidental* (overhead).
4. Cut or defer incidental streams. Move text into icons or audio. Hold tips until after the fight.
5. Keep working-memory items at 4 or fewer (heuristic). Make sure critical alerts use 2 or more channels.
6. Verify with external testers: can they report the critical state right after the moment?

### Procedure C: Reward schedule spec
1. Define the **target behavior** and whether it's intrinsically fun, a repetitive chore, or creative/social.
2. Choose the schedule from the [reward schedule table](details/psychology-models.md#6-reward-schedules), and the contingency (noncontingent, engagement, completion or performance).
3. Make sure the reward feeds the next goal, the world reacts, and the reward scales with effort.
4. Run the **ethics gate**: no punishment for missed intervals, no real-money variable ratio without the compliance review, no exploitation of loss aversion, and a protected safe frame.
5. **Deliverable:**

```markdown
| Behavior | Fun type | Schedule | Contingency | Reward type | Next goal it unlocks | Ethics gate (pass/notes) |
|---|---|---|---|---|---|---|

```

### Procedure D: Spaced teaching sketch (full method lives in the onboarding module)
Order mechanics so two difficult items never come back to back. Teach A, use A, teach B, then combine A and B. Reuse each mechanic in a new context after a gap, and add recaps for returning sessions (Hodent ch.4, ch.13). Keep the first attempt non-fatal (Hodent ch.8).

### Procedure E: Bias-resistant interpretation of a playtest
1. Before the test, write predictions and hypotheses to counter hindsight bias.
2. Code observed behavior only, not assumed intent (Hodent ch.14).
3. Treat any stumble seen twice as a design issue (Norman ch.5).
4. Separate what testers *said* from what they *did*. Weight behavior higher (Norman ch.2; Hodent ch.7).
5. Check the sample: does it include novices and the non-retained (Hodent ch.15)?
6. Report positives and negatives together, ranked by severity.

---

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Players miss an obvious prompt or pickup | Inattentional blindness, or a cue at the edge of vision during a task | Move the cue to where they're looking, add a second channel, or present it after the task (Hodent ch.5) |
| "I didn't know I could do that" | Missing or misleading signifier | Build the signifier into the art and remove false affordances (Norman ch.1) |
| Players misread an icon consistently | Multistable shape or wrong metaphor | Redo the form and function test. If testers are confidently wrong, scrap the icon (Hodent ch.11) |
| Stat or upgrade changes feel like nothing | Change below the noticeable threshold relative to the baseline | Use bigger jumps or explicit before/after comparisons (Hodent ch.3) |
| Players forget a mechanic taught earlier | Massed teaching, no spaced reuse, shallow encoding | Interleave reuse, teach through action, add persistent prompts and recaps (Hodent ch.4) |
| Players freeze in hectic moments | Working memory overload; dual task | Run the load budget (Procedure B). Cut incidental streams |
| Wrong button pressed in a new mode | Mode error, or a habit carried over (Stroop) | Reduce modes, mark the active mode across the whole frame, keep bindings consistent (Norman ch.5; Hodent ch.11) |
| Rage-quits after deaths | Perceived unfairness; player blames the game | Show the cause of death, forgiving hitboxes, quick retry (Crawford ch.6; Hodent ch.7) |
| Early players say "I'm bad at this" and leave | Fatal punishment while learning; taught helplessness | Safe first attempts, partial-credit feedback (Hodent ch.8; Norman ch.2) |
| Engagement collapses when an event's rewards end | Overjustification: the activity was propped up by controlling rewards | Rebuild intrinsic value: competence feedback, autonomy (Hodent ch.6) |
| Players say they play out of obligation | Wanna→hafta drift via streaks, timers, guilt | Remove streak penalties, add catch-up, make it skippable (Schell ch.11; Hodent ch.12) |
| Session ends right after a milestone | Pause after a fixed-ratio reward with no next goal visible | Reveal the next goal as the reward lands (Hodent ch.6, ch.12) |
| Players complain the RNG is rigged | Probability fallacies; clusters of bad luck | Tune to perceived odds and limit bad streaks (Schell ch.12) |
| Gameplay gets blamed for frustration | Carryover from lag, ads, loading, menus | Fix the non-gameplay irritants first (Hodent ch.7) |
| The team insists "it's obvious" | Curse of knowledge / hindsight bias | External target-audience test with predictions written beforehand (Hodent ch.2, ch.10) |
| Bored veterans, anxious novices | One difficulty for a wide skill spread | Difficulty options, skippable teaching, optional mastery layers (Schell ch.13) |

---

## Checklist

- [ ] Critical threats, loot and interactables pass the half-second glance test at peak chaos
- [ ] Red reserved for danger; no meaning coded by color alone
- [ ] Peripheral HUD is large, simple and iconic; detailed info isn't read mid-action
- [ ] Gestalt grouping matches functional grouping; no multistable icons
- [ ] Meaningful changes exceed the noticeable threshold for their baseline
- [ ] Critical alerts use 2 or more sensory channels; lethal threats are audible
- [ ] No new rule taught while the player is under threat or listening to competing VO
- [ ] Peak-moment working memory load is 4 items or fewer; rare facts live in the world
- [ ] Each new mechanic is taught by doing, reused soon, and reused later in a new context
- [ ] First attempt at any new mechanic is non-fatal
- [ ] Every death or loss shows its cause; players can name a correctable mistake
- [ ] Short, mid and long goals visible, each with a stated "why"
- [ ] Each reward has a deliberate schedule and contingency; next goal revealed on reward
- [ ] No punishment for missed daily or streak intervals; no monetized loss aversion
- [ ] Any paid random reward has passed the ethics/compliance review
- [ ] Non-gameplay irritants (lag, loads, ads, store friction) kept away from core play
- [ ] Loss screens reframe around improvement or contribution
- [ ] Team wrote predictions before the playtest; results include churned/novice players
- [ ] Tested in grayscale, muted, one-handed, at large UI scale, and with in-market players
- [ ] Intentional difficulty listed explicitly so it isn't "fixed" by UX passes

---

## Numbers and rules of thumb

All of these are heuristics from the sources. Verify them with your own audience.

| Figure | Use | Source |
|---|---|---|
| Working memory about 3–4 items (lower under stress, anxiety, youth) | Cap on simultaneous items to track | Hodent ch.4 |
| 3–5 items as a practical UI cap; 7±2 is the older passive-recall figure | Same; don't design to 7 | Norman ch.3; Hodent ch.4 |
| Meaningless material: about 40% forgotten in 20 min, about 70% in 24 h | Worst-case forgetting; justifies spacing and recaps | Hodent ch.4 |
| Deep processing gave roughly 4× better recognition in one classic study | Teach through meaning and action | Hodent ch.4 |
| Paired independent cues raised recall from near zero to near total in one demonstration | Combine two kinds of clue (e.g. shape + sound) for puzzles and reminders | Norman ch.3 |
| Feedback within about 100 ms | Input acknowledgment | Schell ch.15; Norman ch.1–2 |
| 2 or more sensory channels for critical alerts | Redundancy | Hodent ch.5 |
| Conscious bandwidth about 126 bits/s; one speaker about 40 bits/s (rough 1990 estimates) | Don't stack VO + text + reflex | Csikszentmihalyi ch.2 |
| Mental rotation: 180° takes about 2× as long as 90° | Player-up minimaps | Hodent ch.3 |
| Mapping errors spike at 3 or more identical-looking controls | Differentiate rows of slots or buttons | Norman ch.4 |
| Color-independent action identification | Match shape, value, labels and timing in grayscale and in play | Accessibility review |
| Repeated or high-impact input errors | Inspect the design and test recovery | Norman ch. 5 |
| Preference between a sure gain and a risky one | Verify in the actual choice context, including the displayed probabilities | Schell ch. 12 |
| Reward variance | Report the longest likely drought and a deterministic fallback. Never transfer a casino metric into a play target | Game-specific review |
| 3 or fewer simple tips per loading screen, with *why* before *how* | Loading-screen teaching | Hodent ch.13 |
| Repetitive tasks get salient extrinsic rewards; creative ones get non-salient | Reward matching | Hodent ch.6 |

---

## Genre notes

| Genre / context | Psychology guidance |
|---|---|
| **Shooters / action** | Strict signal detection: threat contrast, red reserved for threats, stable team colors (Stroop). Tune stick curves with Weber–Fechner in gym levels (Hodent ch.3, ch.11). |
| **Platformers** | Forgiving hitboxes and ledges; first fall non-fatal; failure clearly the player's own (Hodent ch.8, ch.11; Crawford ch.6). |
| **Competitive PvP** | Fair judgment is everything. Reframe losses with personal stats and highlights. Design out grief vectors (Hodent ch.7, ch.12). |
| **RPG / strategy / sim** | Chunk complexity with progressive disclosure. Show comparisons as bars and diffs. Make choices perceptibly consequential. Use logarithmic XP pacing (Hodent ch.3, ch.11; Norman ch.6). |
| **Horror / stealth** | Deliberately invert clarity on the *challenge* axis only (withheld radar, low visibility). Fear narrows attention, so keep critical cues central and audible (Norman ch.6; Hodent ch.7). |
| **Puzzle** | Combine two kinds of clue; parallel puzzles let stuck minds rest; misleading cues allowed only as the puzzle itself (Norman ch.3; Schell ch.14). |
| **F2P / live service** | Near-zero friction tolerance. Daily rewards must never punish missed days. Watch for wanna→hafta drift. Variable-ratio monetization needs the ethics gate (Hodent ch.12; Schell ch.11). |
| **Chance-heavy / casino-like** | Players fear rigging more than loss. Keep volatility in a tolerable band. High compulsion risk (Hodent ch.12; Csikszentmihalyi ch.3). |
| **Multiplayer worlds** | Serve power, achievement and affiliation motives. Bartle's type balance is ecological: Socializers collapse below critical mass and are highly sensitive to griefing (Bartle 1996). |
| **Mobile / interruptible** | Short sessions mean more forgetting between sessions. Use persistent prompts, recaps and large targets (Schell ch.3; Hodent ch.4). |
| **Kids** | Lower working memory and stress tolerance. Fewer simultaneous demands, gentler failure, strict safety (Hodent ch.4; Schell ch.9, ch.34). |
| **Educational / transformational** | Constructionist play for real transfer; don't just reskin quizzes (Hodent ch.8, ch.17). |

---

## Pitfalls

- **Neuro-hype recipes** ("dopamine loops," "use more of the brain"). Design from tested behavior instead (Hodent ch.1–2).
- **Text-wall tutorials** and tips shown during combat or over dialogue (Hodent ch.5, ch.8).
- **Vanishing critical info**, such as auto-expiring objectives or codes (Norman ch.3).
- **Equal-urgency alarm spam**, which trains players to ignore every alert (Norman ch.5).
- **Mistaking juice for depth**: pleasure isn't the same as growth-producing enjoyment (Csikszentmihalyi ch.3).
- **Gamifying with points and badges** dull tasks or activities already fun in themselves (Hodent ch.17; Schell ch.11).
- **Punishing streaks or using loss-aversion monetization**, which feels manipulative and drives churn (Hodent ch.7, ch.12).
- **Variable-ratio rewards as the reason the loop exists**, especially when paid for.
- **Assuming you are the player**, or assuming demographics predict individuals (Schell ch.2, ch.9; Hodent ch.2).
- **Treating player types as fixed boxes** or market segments (Bartle 1996; Hodent ch.6).
- **Asking "Was it fun/clear?"** Test comprehension objectively and observe behavior instead (Hodent ch.14).
- **Excusing UI confusion as "hardcore"**: difficulty belongs on the challenge axis (Norman ch.6).
- **Color-only coding and fixed UI scale** (Hodent ch.11; Norman ch.3).
- **Copying another game's look or loop** because "it worked for them." Extract the principle and build an original expression.

---

## A cue can fire without reaching the player

A turn marker produced a log event. One player still ran past it, another reached the goal without any event. Replay each route from the player's camera. Separate trigger entry, on-screen visibility, selection of a path and progress after the turn. A novice staring at the resource meter may never inspect the sign. Someone who saw it may read it as a decoration. A player who understood it may turn too late because the previous move locks steering.

Ask for a route prediction at a safe pause on a separate pass. Compare it with an uninterrupted attempt by another first-time player. Pausing can direct attention and alter the result. If the turn is understood but missed, move the warning earlier and keep the art. If the sign is seen and misread, keep its timing and try a different shape. Log crashes and missing triggers before comparing success. Use [the player research guide](14-playtesting.md) to choose observation and follow-up questions.

## Related modules

- [01-fun-and-motivation.md](01-fun-and-motivation.md): pleasures, player types, core fantasy
- [04-difficulty-and-pacing.md](04-difficulty-and-pacing.md): flow channel tuning, sawtooth pacing, difficulty options
- [10-onboarding-and-ux.md](10-onboarding-and-ux.md): onboarding plan spreadsheet, UX pillars, signifiers, error handling
- [11-retention-and-long-term-engagement.md](11-retention-and-long-term-engagement.md): long-term goals, social retention, reward economies
- [../../game-business/references/10-ethics-and-compliance.md](../../game-business/references/10-ethics-and-compliance.md): monetization ethics, loot-box rules, minors

---

## Sources

- Celia Hodent, *The Gamer's Brain: How Neuroscience and UX Can Impact Video Game Design* (CRC Press, 2018). Primary source.
- Jesse Schell, *The Art of Game Design: A Book of Lenses*, 3rd ed. (CRC Press, 2020).
- Don Norman, *The Design of Everyday Things*, revised and expanded ed. (Basic Books, 2013).
- Mihaly Csikszentmihalyi, *Flow: The Psychology of Optimal Experience* (Harper & Row, 1990).
- Chris Crawford, *The Art of Computer Game Design* (1984).
- Richard Bartle, "Hearts, Clubs, Diamonds, Spades: Players Who Suit MUDs" (1996).
- Katie Salen & Eric Zimmerman, *Rules of Play: Game Design Fundamentals* (MIT Press, 2004).

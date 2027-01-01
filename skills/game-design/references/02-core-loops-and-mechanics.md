# Core loops and mechanics

A useful loop shows what the player can perceive, choose and change, and why the changed state calls for another decision. Use this module to turn a target experience or genre pitch into a playable rule set, choose and shape the core verb, design decisions that stay interesting, generate emergence without chaos, reduce feature sprawl, or debug one move that solves everything. Deliver a [loop sheet](../templates/core-loop.md), state rules, a trace of representative turns, and a test that could disprove the design. Mechanics must be original. Cite existing games only to explain a principle.

Use the [three-layer diagram](#three-layer-loops) to map a pitch, [decision design](#decision-design) to check a dominant tactic and the [skiff example](#executable-paper-example) to trace the rules. For an existing build, start with the [choice audit](#procedure-5-choice-audit) or [decision arithmetic](#quantify-the-decision).

## Key ideas

- **Work backwards from the aesthetic.** Players meet the feeling first, then the behavior, then the rules. Designers choose a feeling, predict the dynamics that produce it, then write mechanics. Play forward to check what actually emerges (Hunicke et al., MDA; Sylvester ch.1).
- **A loop is a decision cycle, not an activity list.** "Explore, fight, loot, upgrade" names activities. It leaves out what makes the next encounter different.
- **Loops exist at three timescales.** Moment, session and meta loops each need their own decision. The meta layer is optional and must not be the only reason to play.
- **Meaningful play means discernable plus integrated.** The player perceives the result, and the result matters to later choices (Salen & Zimmerman ch.3).
- **Good decisions are partly predictable.** Too little information makes players flail. Too much makes the choice obvious (Sylvester ch.5).
- **Emergence comes from few, coupled, context-dependent rules.** Verbs multiply against objects and states. Adding features in a flat list does not create it (Salen & Zimmerman ch.14; Sylvester ch.2; Adams & Dormans ch.3).
- **Check for lost decisions.** Ask where the preferred action changes. A popular tactic may have an excellent counter which only a few players recognize.
- **Elegance: each element does several jobs.** It has many interactions and little to memorize (Schell ch.13; Sylvester ch.2).
- **Blend skill, chance and strategy on purpose.** Each one creates uncertainty differently, and the mix sets who wins and why (Schell ch.13; Adams & Dormans ch.1).
- **Feedback loops shape the arc.** Positive loops end games and magnify early leads. Negative loops prolong games and magnify late wins (LeBlanc via Salen & Zimmerman ch.18).
- **Consistency matters more than realism.** Stylized rules applied uniformly build trust. Arbitrary exceptions break expressive play (Adams & Dormans ch.3).

## Frameworks

### MDA chain and backward design

| Layer | What it is | Designer controls | Player perceives | Example (original) |
|---|---|---|---|---|
| **Mechanics** | Rules, data, inputs, content | Directly | Last, by inference | A lantern burns oil, and light drives moths away |
| **Dynamics** | Run-time behavior of the rules over time | Indirectly, by prediction | Through play patterns | Players ration light and herd moths away from exits |
| **Aesthetics** | Felt experience | Not at all; only hypothesized | First | Tension in the dark, relief in the light |

- **Sylvester's fuller chain:** mechanics and fiction produce events, events trigger emotions, and emotions add up to an experience. Fiction reframes abstract tension as a story about someone (Sylvester ch.1).
- **Known gap:** MDA has no explicit presentation or interface layer. A real dynamic can be invisible because of poor feedback, so check the "choice conveyed" and "result conveyed" stages below. Schell's elemental tetrad covers this by treating aesthetics, story and technology as peers of mechanics (Schell ch.5).
- **Dynamic models bridge the layers.** Use feedback-loop diagrams and probability curves to predict dynamics before building (MDA).

**Designing backwards:**
1. Rank aesthetics (from [fun and motivation](01-fun-and-motivation.md)).
2. For each aesthetic, list its **preconditions** as an aesthetic model. Competition, for instance, needs invested opponents, a clear win condition, legible standings and a plausible comeback (MDA).
3. Choose **dynamics** that meet those preconditions: time pressure, shared information, customization, rising-then-released tension, feedback loops (MDA).
4. Choose the **smallest mechanics** that produce those dynamics.
5. Play forward, watch for unintended dynamics, and tune.

### Three-layer loops

| Layer | Timescale | Question | Must contain | Failure if missing |
|---|---|---|---|---|
| **Moment-to-moment** | Seconds | What demands attention now? | A perceivable state, a verb choice, immediate feedback | Mushy, mindless input |
| **Session (core loop)** | Minutes to an hour | What makes stopping a real option, and what makes one more attempt tempting? | A goal, a risk, a payoff or loss, a clean exit | Activity without arc |
| **Meta (long-term)** | Days to weeks, optional | How does tomorrow's decision differ? | New options or information, not just bigger numbers | Repetition, or power creep erasing the core decision |

The session loop must stand on its own decisions. Test whether people still value the activity when attendance rewards disappear. Keep time pressure if it creates the decision itself (Sylvester ch.8; Schell ch.11). Daniel Cook's distinction helps here. **Loops** give functional feedback, repeat, and build skill chains. **Arcs** give evocative feedback once or twice, delivering mood and story at the cost of a content treadmill (Fullerton ch.5). Most games need both. Know which one each feature is.

**Template diagram**. Copy it and replace the labels:

```mermaid
flowchart LR
  subgraph MOMENT["Moment loop (seconds)"]
    m1["Read state and threat"] --> m2["Choose verb and target"]
    m2 --> m3["Rules resolve"]
    m3 --> m4["Immediate feedback"]
    m4 --> m1
  end
  subgraph SESSION["Session loop (minutes)"]
    s1["Set goal and accept risk"] --> s2["Chain many moments"]
    s2 --> s3{"Push on or bank?"}
    s3 -->|"push"| s2
    s3 -->|"bank or fail"| s4["Payoff, loss and story"]
  end
  subgraph META["Meta loop (days, optional)"]
    l1["Spend payoff on a new option or information"] --> l2["Changed starting state"]
  end
  m4 -->|"state accumulates"| s2
  s4 --> l1
  l2 -->|"new decision, not just bigger numbers"| s1
```

Salvage skiff example (original):

| Timescale | Question | Example | What crosses the boundary |
|---|---|---|---|
| Moment | What demands attention now? | Spend a pulse to reveal a wreck, or keep the charge to clear debris | Remaining charge and a revealed route |
| Outing | What makes stopping a real option? | Bank cargo at the quay, or risk one more search before high tide | Secured parts and a story about the route |
| Across outings | How does tomorrow's decision change? | Fit a wide sonar or a stronger winch to the same socket | Different information or recovery options, with no automatic winner |

The timescales are optional. A puzzle with a single satisfying answer may need a discovery arc and an ending. A sandbox may need expressive goals and reversible experimentation. Add persistent progression only when it improves repeat play. If an upgrade removes the only constraint, it can destroy the decision it was meant to reward.

### Types of mechanics

| Type (Adams & Dormans ch.1) | Governs | Precision | Design note |
|---|---|---|---|
| **Physics** | Motion, collision, timing | Continuous | Tests dexterity. Leaves little room for innovation when standardized. Tune feel in [game feel](07-game-feel.md) |
| **Internal economy** | Producing, consuming and trading countable resources | Discrete | The designer's unique craft. Model it in [economy design](06-economy-design.md) |
| **Progression** | Access to areas, tasks, story beats | Discrete (open or closed) | Authored sequence, locks and keys. See [level design](08-level-design.md) |
| **Tactical maneuvering** | Placement on a map for advantage | Discrete or continuous | Position as resource. Terrain must matter |
| **Social interaction** | Alliances, secrecy, gifting, negotiation | Discrete rules | Player choices create uncertainty without dice |

Discrete mechanics allow look-ahead planning and quick paper tests. Laying a discrete budget over a physics core (limited shots, a fuel cap) turns dexterity toward strategy (Adams & Dormans ch.1). As a coverage check, Schell's seven building blocks are space, time, objects with attributes and states, actions, rules and goals, skill, and chance (Schell ch.12). Fullerton's resource list covers lives, units, health, currency, actions, power-ups, inventory, special terrain and time. Each resource needs utility and scarcity (Fullerton ch.3).

### Meaningful play and the anatomy of a choice

A choice passes through five stages (Salen & Zimmerman ch.6):

| Stage | Internal or external | Question | Fix when broken |
|---|---|---|---|
| 1. Prior state | Internal | What is true before the choice? | Specify state in the rules |
| 2. Choice conveyed | External | Can the player see the options and what they afford? | Signifiers, affordances ("I didn't know I could") |
| 3. Choice executed | Internal | Did the input register and resolve as intended? | Input handling ("did it take?") |
| 4. Outcome and future impact | Internal | Does the result change later options? | Integration ("it felt arbitrary") |
| 5. Result conveyed | External | Can the player read what happened and why? | Feedback ("why did I die?") |

**Discernable** covers stages 2 and 5. **Integrated** covers stage 4. Delayed payoffs work if players trust that consequences accumulate (Salen & Zimmerman ch.3). Great games fold micro choices (tactics) and macro choices (strategy) into the same action (Salen & Zimmerman ch.6).

### Decision design

| Lever | Principle | Too little | Too much | Fix |
|---|---|---|---|---|
| **Information** | Decisions need partial predictability (Sylvester ch.5) | Starvation: flailing, safe defaults, wiki dependence | Glut: obvious pick, dead decision | Starvation: expose numbers, defer early lock-ins. Glut: throttle frequency, add counters, add time pressure |
| **Trade-off** | Every option costs something another option doesn't (Schell ch.13) | Free option wins | So many trade-offs nobody can compare them | One primary axis of cost per choice, with an occasional second |
| **Risk / reward** | Triangularity: a safe-small versus risky-big fork (Schell ch.13) | Only safe play | Pure gamble | Set expected value close to parity, then let goals or situation tip it |
| **Timing** | Decision scope: twitch under 1 s, tactical 1–5 s, profound 10 s or more (Sylvester ch.5) | Dead gaps | Overload, analysis paralysis | Mix scopes. Vary intensity and subject |
| **Commitment** | Irreversibility creates stakes (Koster ch.7) | Free undo kills learning | Permanent blind lock-ins breed safe defaults | Commit after the player has seen enough (Sylvester ch.5) |

**Where information can hide** (Sylvester ch.5): the incomplete present state, future chains of cause, opponents' minds, and speed. Information can also migrate between public, private, game-only and random over a session (Salen & Zimmerman ch.17).

**Decision quality** (Fullerton ch.11): remove **hollow** choices (no consequence), **obvious** ones (one right answer) and **uninformed** ones (a blind guess). Build **informed, dramatic, weighted, immediate and long-term** ones.

**Test for dominance before proposing a nerf.**

Write a matrix of outcomes for reachable situations, including costs. If one row beats another in every column it strictly dominates that row. At least one strict improvement with no loss gives weak dominance. A strategy that dominates every alternative can remove a decision. Check whether that is intentional, as in a tutorial. Pick rate alone tells you very little about these comparisons.

In a two-player zero-sum game the row player maximizes and the column player minimizes the row payoff. A **saddle point** is both its row minimum and its column maximum. For rows `[2, 3]` and `[1, 4]`, the top-left 2 is a saddle point even though neither row dominates. The first row secures 2, but a predictable second column invites the second row. In a finite simultaneous zero-sum game without a saddle point the players cannot both play pure equilibrium strategies. Check [mixed strategies and switching costs](05-numbers-and-balance.md#counterplay-and-mixed-strategies) before using this model for sequential, cooperative or multi-party play.

For the intended range of states, write one credible counter, who can perceive it and what they give up. Keep the tool's identity. Adjust the opportunity, cost, delay or availability of the counter. Re-test the states that formerly justified each option.

### Emergence versus progression

| Dimension | Emergence | Progression (authored sequence) |
|---|---|---|
| Rules | Few, densely coupled | Many special cases, weakly coupled |
| Possibility space | Wide | Narrow and deep |
| Authoring cost | Process-heavy, little content | Content-heavy |
| Replay | High | Low once solved |
| Story fit | Emergent anecdotes | Strong authored narrative |

Sources: Adams & Dormans ch.2, following Juul. Here *progression* means authored challenge sequences, not leveling up. Most games hybridize: teach ingredients through authored progression, then open an emergent space (Adams & Dormans ch.2).

**How to generate emergence:**
1. **Start with few object types and simple local rules** that are **coupled** (one's output is another's input) and **context-dependent** (the effect depends on state) (Salen & Zimmerman ch.14).
2. **Multiply instead of adding.** Possibility space grows roughly as subjects × verbs × objects (Schell ch.12). With N entities, one directed interaction per distinct ordered pair gives at most N × (N − 1) edges (Crawford ch.5). Verbs that act on many objects are the strongest lever (Schell ch.12).
3. **Make effects propagate and state change often.** Simple parts, long-range ripples and high activity are the structural qualities (Adams & Dormans ch.3).
4. **Aim for the complex band.** Behavior should be patterned yet unpredictable: not fixed, not periodic, not chaotic (Salen & Zimmerman ch.14; Adams & Dormans ch.3).
5. **Cross the complexity barrier with small rule changes.** Adding gravity and a larger grid to a solved three-in-a-row game makes it deep (Adams & Dormans ch.2).
6. **Simulate and hunt exploits.** Emergence only appears while running. Unplanned interactions produce exploits more often than depth (Koster ch.8). Test with dedicated and unsportsmanlike players (Salen & Zimmerman ch.21).

### Elegance heuristics

- **Interaction count.** The element interacts with many others and with itself (Sylvester ch.2).
- **Napkin simplicity.** It can be explained on a napkin (Sylvester ch.2).
- **Multi-role.** One tool serves attack and defense, which couples trade-offs (Sylvester ch.2). Cut or merge elements with fewer than two purposes (Schell ch.13).
- **No duplicate roles.** Two tools for one job double the learning cost (Sylvester ch.2). Keep one job per component at the balancing level (Fullerton ch.10, purity of purpose). This targets *redundancy*. It doesn't conflict with multi-role.
- **Reusable.** It produces fresh situations over a million repetitions. One-off gimmicks don't (Sylvester ch.2).
- **Matched scales.** Numbers convert cleanly across subsystems (Sylvester ch.2).
- **No hidden content tax.** A flashy verb that constrains every future level has a hidden cost (Sylvester ch.2).
- **Texture versus exceptions.** Keep the proportion of rich general rules high and narrow special cases low (Crawford ch.4).
- **Removal test.** Remove a rule and replay. If the game still works, leave it out (Fullerton ch.7).
- **Character versus elegance.** A deliberately quirky exception can give personality. Keep it if players love it (Schell ch.13).
- **Input forgiveness.** Buffering and coyote time can be complex internally. Test whether people can still predict the result, including on the last legal input (Sylvester ch.9).

### Skill, chance and strategy

| Source of uncertainty | Produced by | Good for | Risk |
|---|---|---|---|
| **Chance** | Dice, shuffles, RNG | Short games, softening dry competition, variety, letting weaker players win sometimes | Long strategic games where a late swing erases planning (Adams & Dormans ch.1) |
| **Player choice** | Hidden or simultaneous moves, bluffing, alliances | Mind games, social tension | Needs small groups. Mind-reading works best with 2–4 people (Sylvester ch.7) |
| **Complex deterministic rules** | Deep interactions | Analytical mastery | Solvable. Exposes the gap between veterans and novices |
| **Execution skill** | Dexterity, timing | Visceral mastery | Shuts out players with lower motor skill. Pair with assists |

- Alternate randomness with choice. Pre-decision randomness (a dealt hand) creates planning. Post-decision randomness (a to-hit roll) creates tension (Schell ch.13).
- Prefer frequent, low-impact randomness to rare swingy events (Adams & Dormans ch.6).
- The feeling of randomness can come from many agents or social complexity without any dice (Salen & Zimmerman ch.15).
- Be honest about the head-versus-hands split (Schell ch.13).
- Separate **real skill** (player mastery) from **virtual skill** (character stats) (Schell ch.12).
- Map the design on a skill ↔ chance × mental ↔ physical grid to see the mix (Fullerton ch.9).
- Without a preparation phase, outcomes feel like pure chance (Koster ch.7).

### Core verb design

- **Primary verb.** This is the one action repeated most, anchoring moment-to-moment play (Salen & Zimmerman ch.23). Crawford's "key element" test asks whether it is expressive, concise, meaningful and focused (Crawford ch.5).
- **Underlying puzzle.** Koster names five archetypes: estimating a curve, optimizing, matching, balancing, classifying. Know which one your verb exercises (Koster ch.7).
- **Supporting verbs.** Two to four actions that create trade-offs *around* the primary verb, such as positioning, resource spending and information gathering. Reuse the primary verb for other purposes where possible, as when a jump doubles as an attack (Adams & Dormans ch.12 on symbolic reuse).
- **Verb × object matrix.** Emergence lives in the cells (Schell ch.12 levers).
- **Rule of restraint.** Before adding a verb, try making an existing verb affect more object types or change constraints as a side effect (Schell ch.12).

### Feedback loops at loop level

| Loop | Effect on arc | Use for | Guard with |
|---|---|---|---|
| **Positive (reinforcing)** | Amplifies a lead, ends games, magnifies early wins | Decisive endings, engine-building joy | Caps, counter-loops, a parallel race. Let scales tip near the climax only (Fullerton ch.10) |
| **Negative (balancing)** | Stabilizes, prolongs, magnifies late wins | Close races, comeback tension | Limit rubber-banding so skill still pays (Salen & Zimmerman ch.18) |

- Separate **type** (positive or negative) from **effect** (constructive or destructive). Losing pieces that weakens you further is a positive destructive spiral. Extra healing drops at low health is a negative destructive comeback aid (Adams & Dormans ch.6).
- Audit speed, range, investment, return and durability. A slow, indirect, durable loop destabilizes more than it looks (Adams & Dormans ch.6).
- Loops emerge by accident, so hunt for them. Loops can also steal control, so protect *perceived* control (LeBlanc via Salen & Zimmerman ch.18).
- Keep catch-up math legible. Opaque taxes kill competitive investment (MDA).

## How to do it

### Procedure 1: From aesthetic target to loop sheet

1. Paste the experience statement and ranked aesthetics from [fun and motivation](01-fun-and-motivation.md).
2. Write the aesthetic model: the conditions each feeling needs (MDA).
3. Pick 2–3 dynamics that satisfy those conditions.
4. Choose the primary verb and its underlying puzzle. Draft supporting verbs.
5. Find the decision inside the verb. Pick a concrete situation and freeze just before commitment. Write what the player knows, can influence and knowingly gives up. Ask which piece of feedback will let them plan better next time.
6. Fill the three-layer table and the Mermaid template. For each boundary, state what crosses it.
7. Write the smallest executable rule (Procedure 2) and trace it on paper.
8. Run the choice audit (Procedure 5) and the failure table below. Revise.

**Deliverable: loop sheet.** Use the [core-loop template](../templates/core-loop.md): experience, repeated decision, reason to stop or try again, the three-scale table, the turn-resolution table, and the "try to break it" traces. Add the verb × object matrix and the feedback-loop list.

### Procedure 2: Specify the smallest executable rule

Separate the operational rule the player learns, the formal rule that decides outcomes, and the social convention that makes play possible (Salen & Zimmerman ch.12 on constitutive, operational and implicit rules). "Crew members share fuel" needs answers for contention over the last unit and for disconnected players. A social promise alone can't settle simultaneous actions.

1. **State.** List stocks, positions, clocks, flags, ownership and bounds, with units. Keep hidden and observable information separate. State what is saved, reset or lost.
2. **Legal actions.** Give preconditions and cancellation windows. Say how the player learns an action is unavailable without paying a cost.
3. **Resolution.** Specify the order of costs, movement, effects, random draws and end checks. Write down ties, thresholds and idempotency, meaning that retrying one event can't pay twice.
4. **Feedback.** Identify the immediate acknowledgement and the later consequence. Make rare failures explainable. A cause can stay mysterious in fiction while its practical risk is visible.
5. **Next decision.** Show the new viable actions. If every outcome returns the same state plus points, specify what the points enable, or why score mastery alone is satisfying.

#### Executable paper example

The skiff starts away from home with 5 beats of safe tide, 2 battery units, 0 cargo and a hold of 2. The visible shoal has two search sites, one rich and one empty, assigned before play. The player knows this distribution. The route home costs 2 beats, or 1 beat with one charge. All actions are discrete. No action may overspend. At exactly zero beats, resolve the return before testing for stranding.

| Action | Preconditions | Cost | Effect |
|---|---|---|---|
| Scan | An unknown site, battery ≥ 1 | 1 beat and 1 battery | Reveal the contents of both sites without consuming them |
| Search | Unsearched site, hold has space | 2 beats | Mark site spent. Gain 2 cargo if rich, otherwise 0. Reveal the other site by elimination |
| Return | Can pay chosen route | 2 beats, or 1 beat and 1 battery | Bank current cargo once and end |
| Abandon | Away | None | End with no banked cargo and immediately offer a new outing |

**Trace.** Scan → search rich → normal return consumes 1 + 2 + 2 = 5 beats and always banks 2. Blind search → empty → search rich → boosted return also consumes 2 + 2 + 1 = 5 beats and always banks 2. The first version sounds risky but makes the outcomes equivalent, so a player can ignore the information system. Adding 12 site skins would hide the problem only briefly.

**Revision.** For a high-tide variant, start with 4 beats and 1 battery. Allow a quick, certain shore haul for 1 cargo that costs 2 beats and excludes site searches. Blind search followed by a normal return now yields 0 or 2 equally often. A shore haul then return always banks 1. Both average 1, but only the safer choice reliably meets a one-part repair target, and only the risky choice can meet a two-part target in one trip. This is triangularity with parity in expected value (Schell ch.13). A scan in this variant would strand a player who then searches. Disable it with a visible explanation, or move the scan choice to a **different** variant where knowing the site matters. Don't sell a useless action as depth.

**A variant where scan matters.** Give 5 beats and 1 battery. Close the second site as soon as either is searched. Offer a bonus of 1 for bringing back a charged battery **with cargo**. A scan plus a search plus a normal return guarantees 2. A blind search plus a normal return yields 3 or 0 with equal probability. A two-part quota favors scanning. Only a blind search can hit a three-part stretch goal. Remove the site closure as a control. Now the blind policy can search twice after a miss, boost home and secure 2 or 3. That policy weakly dominates scanning on cargo plus bonus alone. This is why the closure and the displayed goal matter.

### Procedure 3: Design the core verb with a verb × object matrix

1. Write the primary verb as a present-tense player action, such as "cast light". Avoid system nouns like "lighting system".
2. List 4–6 object types or states in the world, including one that can be another player or agent.
3. Fill the grid. Each cell is expected change, forbidden (and how it is signaled), or deliberate surprise.
4. Circle cells where a player reasonably predicts a response and receives none. Test the signifier or the rule. A specialized key can have one useful interaction and still be clear.
5. For a repeated choice, find a situation in which each of two competing verbs is preferable. For a one-shot puzzle, trace the deduction that rules out alternatives.
6. Test the surprises with real players. Keep the ones with a readable cost.

Original example, a lamplighter in a moth-haunted town. The primary verb is *cast light*. Supporting verbs are *carry oil*, *douse* and *angle mirror*.

| Verb ↓ / Object → | Moth swarm | Frozen gate | Mirror | Oil cask | Rival keeper |
|---|---|---|---|---|---|
| Cast light | Drives swarm away for 3 beats | Slowly thaws the hinge | Bounces the beam around corners | Surprise: ignites, a big area burst that costs the cask | Reveals their route |
| Carry oil | Slows you, and moths follow the scent | None (forbidden, signaled by a frost icon) | None | Refills the lamp | Can trade or steal |
| Douse | Swarm returns, but you are hidden | Refreezes | Stops the beam | Makes it safe to move | Hides you from them |
| Angle mirror | Splits the swarm between two beams | Thaws from a distance | Chains to a second mirror | Surprise: a lit beam ignites it remotely | Dazzles them briefly |

Here the beam is one rule applied everywhere, so players can predict new combinations. This applies the consistency principle (Adams & Dormans ch.3). Light used as defense, tool and information makes the primary verb multi-role (Sylvester ch.2).

### Procedure 4: Emergence and progression pass

Use **authored progression** for a reveal, a dependency or a carefully staged teaching moment. Use **emergence** when simple interacting rules should produce varied outcomes. Combine them by teaching the ingredients separately, then arranging a space where several interactions succeed.

- Build the interaction matrix from Procedure 3. Mark expected change, forbidden behavior and a deliberate surprise. Example: a gust moves loose sails, turns a mill and clears steam. A bolted sail stays put and signals why.
- Trace reinforcing and balancing loops with signs and delays. Winning grants more range → more safe wins → more range is reinforcing. Extra cargo increases drag → fewer safe searches is balancing. A delayed response can overshoot, oscillate or punish the next player unfairly.
- Try repeated actions, hoarding, waiting, resource-free cycles, map exits and load/retry. Record a reproducible state. A surprising tactic is worth keeping if it has a readable cost, doesn't erase other viable choices and can't corrupt progress.
- For generated content, vary layouts by what players must decide. Test extremes, unreachable objectives, missing keys, forced damage, resets and recovery from a poor start. A generator needs a fallback when validation fails.

### Procedure 5: Choice audit

| Symptom | Probe | Repair |
|---|---|---|
| One option wins everywhere | Compare outcomes for at least two states and two player goals | Add an opportunity cost, change timing or remove the redundant option |
| Players pick randomly | Ask for a prediction before revealing the result in a dedicated comprehension trial | Reveal a useful signal or reduce hidden dependencies |
| Everyone computes a fixed answer | Change one visible constraint and see whether the best action switches | Change the state distribution or reward a different kind of skill |
| Players understand yet delay | Measure information search and reversibility | Improve comparison, preview a consequence, or let them undo a low-stakes choice |
| A choice feels cosmetic | Follow the changed variable to a future action or expressive outcome | Carry it forward, acknowledge expression honestly, or simplify |
| Optimal play feels like work | Give a tester permission to optimize and watch the repetition | Limit the loop, automate mastered chores, or make the enjoyable action productive |

An equal pick rate is weak evidence. Half the audience may choose a clearly dominant move while the other half never learns it exists. Compare state-conditioned choices, outcomes, explanations and change from novice to expert. A fully solved puzzle can still be an excellent authored discovery once.

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Loop described only as activities | No decision identified | Freeze before commitment. Name what is known, influenced and given up |
| Session feels like a treadmill | The session decision repeats an identical state plus points | Make outcomes change the next situation. Add push-or-bank tension |
| Players play only for unlocks | Meta loop carries the game, and the core is weak | Toy test the moment loop. Make meta add options, not just numbers |
| Upgrade trivializes play | Upgrade removed the only constraint | Make upgrades sideways (new option plus new cost) |
| Early leader always wins | Unchecked positive loop | Dynamic friction, diminishing returns, trade, legible catch-up (Adams & Dormans ch.7) |
| Endless stalemate or dragging endgame | Balancing loop too strong, or no escalation | Escalation, a rising clock, or a positive loop near the climax (Adams & Dormans ch.7; Fullerton ch.11) |
| Economy freezes | Mutual dependency with zero stock (deadlock) | A small guaranteed trickle or a renewable source (Adams & Dormans ch.4) |
| Dozens of features, little depth | Added rather than coupled; duplicate roles | Cut duplicates. Make remaining verbs hit more objects |
| Emergent exploit dominates | Coupling without cost | Add a readable cost or counter, or keep it if healthy (Salen & Zimmerman ch.14) |
| Chance feels unfair | Rare, high-impact, post-decision randomness | Smaller, more frequent rolls. Move randomness before the decision |
| Players flail | Information starvation | Expose the numbers. Defer commitments (Sylvester ch.5) |
| Choices feel obvious | Information glut | Hide future chains or opponent intent. Add counters (Sylvester ch.5) |
| "Why did I lose?" | Stage 5 feedback broken, or opaque automation | Show cause in the result. Avoid black-box math (Salen & Zimmerman ch.8) |
| Players ignore an action | Stage 2 signifier, or no unique niche | Signal it, or give it a situation where it is best |
| Rule exceptions pile up | Patching symptoms | Replace with one general rule, or cut the darling (Sylvester ch.6) |
| Sequel or variant feels the same | Same spatial graph and core verb with a new skin | Add an orthogonal dimension (Koster ch.4) |

## Checklist

- [ ] The aesthetic target and its preconditions are written before mechanics.
- [ ] The primary verb is named, its underlying puzzle identified, with 2–4 supporting verbs.
- [ ] The verb × object matrix distinguishes deliberate limits from missing responses. Any required surprise is readable after one demonstration.
- [ ] Moment, session and (if used) meta loops each contain a decision, and the boundary crossings are stated.
- [ ] The session loop survives with timers, streaks and login rewards removed.
- [ ] A second person can resolve one normal turn, a tie, a failure and a restart using the spec alone.
- [ ] At least two plausible priorities produce distinct decisions, or the intended one-shot solution is explicit.
- [ ] Every choice passes all five anatomy stages.
- [ ] Trace the best response in each meaningful state. Explain intended one-answer states, counters and any unreachable counter.
- [ ] Information balance has been checked for starvation and glut.
- [ ] The skill/chance/strategy mix is stated, and randomness timing (before or after the decision) is deliberate.
- [ ] Try removing overlapping rules. Keep specialized rules that earn their cost through readability, access, expression or a needed exception.
- [ ] Feedback loops are listed with type, effect, speed and guard. Catch-up math is legible.
- [ ] Immediate feedback and a later consequence can both be named. The player can stop without an accidental penalty.
- [ ] The prototype preserves the uncertain part. A simulated opponent may suffice for arithmetic but fail for social tension.
- [ ] Add [balance checks](05-numbers-and-balance.md), an [economy ledger](06-economy-design.md) or [multiplayer ownership](12-multiplayer-and-social.md) where the loop needs them.

## Quantify the decision

- **Interaction count.** With N entities and one directed interaction per distinct ordered pair there are at most N × (N − 1) edges. With eight entities that gives 56 directed or 28 undirected pairs. Count legal interactions and their consequences. Many pairs can be equivalent to a player.
- **Action count.** A verb by object grid bounds candidate actions for one actor. Remove impossible pairs, then group equivalent outcomes. If three switches open the same door at the same cost, distinguish their spatial risks before calling this a three-way decision.
- **Information value.** For each possible signal choose the action with the highest expected payoff conditional on that signal. Average over signals. Subtract the best single action’s expected payoff without a signal and the cost of observing. For a noisy signal, conditioning on the actual hidden state would overstate its value. Verify that the information arrives before commitment. The skiff shows how a fallback can erase that value.
- **Risk.** A 20% chance of 100 and a 10% chance of 200 both average 20 if everything else pays zero. Only the latter can clear a one-turn gate of 150. A hard storage cap of 100 reverses the value of the bigger prize.
- **Press your luck.** With an independent one-in-six bust per attempt, survival through N attempts is (5/6)^N. If a bust loses everything and stopping banks B, another try for a fixed additional g gives (5/6)(B+g) when banking immediately after success. For a player maximizing expected bank, continue when B < 5g, tie at 5g. Re-evaluate for changing odds, goals or partial insurance.
- **Attention.** Log when a decision becomes legible, when it closes and what occupies the gap. Test a tense pause and a forced wait separately. Use rhythm, intention and observed mistakes to decide what to cut.

## Genre notes

Starting hypotheses for original designs. See the playbooks in [genres](../genres/_index.md).

| Genre | Moment loop | Session loop | Meta loop | Key decision to protect |
|---|---|---|---|---|
| Action / combat | Read tell → commit attack, dodge or block | Clear encounter → recover → next | New moves or gear that open options | Commitment under uncertainty |
| Platformer | Judge gap → jump → land | Reach checkpoint or goal | New traversal verbs, secrets | Route and timing, with fast respawn |
| Shooter | Look, move, shoot | Round or objective won or lost | Loadouts (sidegrades) | Positioning and information before the fight (Sylvester ch.5) |
| Roguelite | Fight or route choice | Run: push deeper or cash out | Unlocks that widen options | Build trade-offs under a risk clock |
| RPG | Tactical action or dialogue choice | Quest or dungeon | Character build | Build identity versus flexibility (Adams & Dormans ch.6) |
| Turn-based tactics | Position unit → act | Mission | Roster growth and loss | Positioning, information, irreversibility |
| Strategy / RTS / 4X | Allocate, produce, scout | Match or era | Campaign, tech | Invest now or act now (Adams & Dormans ch.4) |
| Tower defense | Place or upgrade under pressure | Wave set | New towers, maps | Coverage versus economy |
| Deckbuilder | Play hand | Combat → draft | Card pool unlocks | Deck thinning versus power |
| Puzzle | Hypothesize → act → observe | Solve level | New rule introduced | Insight. Avoid brute-forceable spaces |
| Management / automation | Place or route building | Hit target or milestone | New blocks, tiers | Throughput versus flexibility. Automate mastered chores |
| Life / farming | Tend, gather, talk | Day cycle | Relationships, home | Time allocation without guilt |
| Survival / crafting | Gather, fight, craft | Day/night or expedition | Base, tech | Risk versus preparation |
| Racing / sports | Steer, brake, boost | Race or match | Vehicles, skills | Line, risk, subtle catch-up (Adams & Dormans ch.6) |
| Rhythm | Hit on beat | Song | Songs, difficulty tiers | Accuracy versus ambition |
| Party | Quick contest or social act | Round | Rarely needed | Readability, comeback, conversation |
| Idle / incremental | Occasional spend choice | Return visit | Prestige resets | Reinvest versus cash out. Keep it respectful of time |

## Pitfalls

- **Feature-first design.** Mechanics chosen before the experience, then justified afterwards (MDA).
- **Activity lists posing as loops.** No decision is named.
- **Meta carrying a dead core.** Unlocks hide a moment loop nobody enjoys.
- **Fake choices.** Reskins, equal outcomes sold as risk (see the skiff trace), or information nobody needs.
- **Isolated tool balancing.** Fixing a weapon's numbers without the situations it lives in (Sylvester ch.6).
- **Exception patches.** "Unless" and "except" rules piling up instead of one general rule (Schell ch.13).
- **Emergence as a cure-all.** Unplanned interactions spawn exploits. Simulate and test (Koster ch.8).
- **Black-box automation.** Hidden math that hides why players won or lost (Salen & Zimmerman ch.8).
- **Smart but opaque AI.** Unpredictable opponents steal planning agency from strategy players (Sylvester ch.5).
- **Runaway positive loops, or rubber-banding that erases skill** (Salen & Zimmerman ch.18).
- **Hidden content tax.** A spectacular verb that constrains every level for years (Sylvester ch.2).
- **Copying a hit's loop wholesale.** Use it to understand a principle, then design an original structure.

## Related modules

- [Fun and motivation](01-fun-and-motivation.md): experience target, aesthetics, diagnosing boredom.
- [Player psychology](03-player-psychology.md): attention, cognitive load, reward schedules.
- [Difficulty and pacing](04-difficulty-and-pacing.md): challenge curves, failure design.
- [Numbers and balance](05-numbers-and-balance.md): cost curves, probability, tuning sheets, `scripts/balance.py`.
- [Economy design](06-economy-design.md): sources, sinks, feedback modeling.
- [Game feel](07-game-feel.md): physics verbs and responsiveness.
- [Level design](08-level-design.md): progression, locks and keys, mission versus space.
- [Multiplayer and social](12-multiplayer-and-social.md): strategic interaction, ownership, griefing.
- [Design process](13-design-process-and-prototyping.md) and [playtesting](14-playtesting.md): prototype and test the loop.
- [Design lenses](15-design-lenses.md): CL, DS, CS and BF lens sets.
- Templates and checklists: [core loop](../templates/core-loop.md), [design review](../checklists/design-review.md).

## Sources

- Hunicke, LeBlanc and Zubek, *MDA*: layers, backward design, aesthetic and dynamic models, feedback.
- Salen and Zimmerman, *Rules of Play*: chs.3, 6, 8, 12, 14–15, 17–19, 21, 23, 27 (meaningful play, anatomy of a choice, rule levels, emergence, uncertainty, information, cybernetics, game theory, core mechanic).
- Adams and Dormans, *Game Mechanics*: chs.1–4, 6–7, 9, 12 (mechanic types, emergence versus progression, complex systems, economy shapes, feedback characteristics, patterns, symbolic reuse).
- Sylvester, *Designing Games*: chs.1–2, 5–9, 13 (experience chain, elegance, decisions and information, balance, game theory, rewards, control feel, core gameplay).
- Schell, *The Art of Game Design*, 3rd ed.: chs.5, 11–13 (tetrad, motivation, core mechanics, balance types, triangularity, elegance).
- Fullerton, *Game Design Workshop*, 5th ed.: chs.3, 5, 7, 9–11 (formal elements, resources, system dynamics, loops and arcs, removal test, play matrix, balance, decision types).
- Crawford, *The Art of Computer Game Design*: chs.4–5 (cleanliness, webwork, key element).
- Koster, *A Theory of Fun for Game Design*, 2nd ed.: chs.4, 7–8 (topology, ludemes and core puzzle archetypes, emergence risks).
- The skiff, lamplighter and gust examples are original audit exercises.

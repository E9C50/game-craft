# How players perceive, learn and choose

[Perception](#1-perception) · [Attention](#2-attention) · [Memory](#3-memory) · [Learning](#4-learning) · [Motivation](#5-motivation) · [Reward schedules](#6-reward-schedules) · [Emotion](#7-emotion) · [Cognitive biases](#8-cognitive-biases-team-and-players) · [Player differences](#9-player-differences)

Use these models to propose an explanation and a competing interpretation. Test in context before treating either as a finding. Each recommendation needs a concrete cue, action or recovery path. Return to [the main guide](../03-player-psychology.md) for the working steps, checklist and chapter references.

## 1. Perception

| Concept | What it says | Design implication | Quick check |
|---|---|---|---|
| **Constructive perception** (Hodent ch.3) | Players interpret stimuli by combining raw input with prior knowledge, culture and context. Under speed pressure the brain prefers false alarms to misses. | Lean on genre and platform conventions so expectations help you. Test icons with your target audience, not the team. | Show an unlabeled icon to an outsider. Ask what it looks like, then what it does (Hodent ch.11). |
| **Gestalt grouping** (Hodent ch.3) | Figure/ground, closure, symmetry, similarity and proximity drive grouping. Multistable images flip between readings, and once misread they stay misread. | Spacing implies order and belonging. Shared shape or color implies the same category. Remove any icon that can be read two ways. | Squint at the screen. Do the groups you see match the functional groups? |
| **Foveal vs. peripheral vision** (Hodent ch.3) | Sharp detail exists only at the center of gaze. Peripheral vision sees motion and big shapes. | HUD elements at the edges must be large, simple and iconic. Fine detail at the edge forces players to look away from the action. | Can you read critical status without moving your eyes from the crosshair or character? |
| **Signal detection** (Hodent ch.11) | Picking a signal out of noise produces hits, misses and false alarms. Contrast cuts misses. Camouflage deliberately raises false alarms. | Threats, loot and interactables need strong figure/ground contrast. Reserve red for danger, because red overload hides real threats. Use low contrast only where hiding things is the intended challenge. | In a half-second glance at peak chaos, does the most important threat pop out first? |
| **Weber–Fechner (contrast and change thresholds)** (Hodent ch.3) | Perceived change scales with the size of the change relative to the baseline, roughly on a log curve. | The larger the baseline, the bigger a difference must be to be noticed. That applies to stick sensitivity curves, damage numbers, XP and level-up jumps, and audio levels. Small buffs to large stats go unnoticed. | Will players notice a +5% change on this stat? If not, make it bigger or show it explicitly. |
| **Mental rotation** (Hodent ch.3) | Rotation time grows with the angle. | In first- and third-person games, default minimaps to player-facing-up. | Time how long testers take to orient with a north-up vs. player-up map. |
| **Signifiers vs. affordances** (Norman ch.1, ch.4) | An affordance is what an action makes possible. A signifier is the perceivable cue that tells players where and how to act. | Build signifiers into the art: ledge trim, cracked walls, hover glow. Make anti-affordances visible: no invisible walls, no false affordances. | With all text hidden, what do new players think each object does? |
| **Multi-feature coding** (Norman ch.3–4; Hodent ch.11) | Coding by hue alone fails color-blind players and fast scanning. Errors spike once three or more controls or slots look alike. | Code with shape + color + value, and add sound or haptics for urgent cues. | Does the screen still work in grayscale or with a color-blind filter? |
| **Sound as signifier** (Norman ch.4; Hodent ch.11) | Natural-sounding audio carries material, distance and state while the eyes are busy. Generic beeps irritate and say little. | Give hit types, footsteps and overheat states distinct timbres. Rank sounds by importance and duck the lower tiers. Never let a lethal threat be silent. | Play muted, then audio-only. Which critical information is lost? |

> Contrast numbers: the source books give principles, not specific contrast ratios. Check text and HUD legibility against current accessibility guidelines (WCAG-style contrast checks and platform accessibility guidance) (industry practice).

## 2. Attention

| Concept | Design implication | Quick check |
|---|---|---|
| **Selective vs. divided attention** (Hodent ch.5). What looks like multitasking is actually rapid switching, and it's inefficient. Expertise improves filtering. | Never teach something new while the player is doing something hard: no text tips mid-combat and none over competing dialogue. | Is there any moment where a new rule appears while the player is under threat? |
| **Cognitive load and dual-task cost** (Hodent ch.5). Coordinating two tasks eats capacity before either task gets done. Csikszentmihalyi estimates conscious bandwidth at roughly 126 bits/sec, and one speaker uses about 40 (Csikszentmihalyi ch.2). | Don't stack voice-over, dense text and reflex demands at the same time. Treat critical-moment bandwidth like a budget. | Count the simultaneous streams: VO, subtitles, HUD changes, enemies, timers. More than about 3 competing streams is a red flag (heuristic). |
| **Inattentional blindness** (Hodent ch.5). Focused players miss unexpected, obvious events, and load makes it worse. **Change blindness** (Hodent ch.4): changes across cuts, flickers or occlusion go unseen. | Don't put a critical cue somewhere the player isn't looking during a task. Redesigned HUDs, new store tabs and patch changes won't be noticed unless you signal them. | Did testers notice the new element without being prompted? Assume they didn't until you've seen them notice (Hodent ch.4). |
| **Stroop interference** (Hodent ch.5, ch.11). Overriding a learned habit costs time and causes errors. | Keep color and team meanings stable. Don't let a color that meant "enemy" last match mean "ally" now. | Are there any color/meaning or button/meaning reversals between modes? |
| **Fear and tunnel vision** (Hodent ch.7). Negative affect sharpens and narrows focus, while positive affect widens exploration (Norman ch.2). | Use calm spaces for exploration, crafting and lore. Use tense spaces for execution. Peripheral cues fail under fear. | Is anything needed during a high-threat moment placed at the edge of the screen? |
| **Fatigue** (Hodent ch.5). Sustained focus drains people. | Put breathers *after* intense sequences, not before them. Mute non-essential toasts and invites during bosses ("sterile periods") (Norman ch.5). | Do notifications or popups ever fire during peak-intensity moments? |
| **Redundant channels** (Hodent ch.5). | Deliver critical alerts through at least 2 senses, for example visual plus audio, and haptics where available. | Does each critical alert survive one missing sense? |

## 3. Memory

| Concept | Design implication | Quick check |
|---|---|---|
| **Working memory: about 3–4 items** (Hodent ch.4). Norman gives 3–5 as a practical UI cap (Norman ch.3). The older figure of 7±2 chunks applies to passive short-term recall, which rarely matches active play (Hodent ch.4). | Limit how many things the player must juggle at once: buffs, clues, combo steps, objectives. | List everything the player must hold in mind at the hardest moment. Is it more than 4? |
| **Chunking** (Hodent ch.4; Norman ch.3). Meaningful structure lets several items be held as one. Rough mental models are easier to remember than exact math. | Group related information visually (Gestalt) and conceptually. Show rounded ratings, arrows or stars first, with exact formulas in tooltips. | Can a tester say the rule as one idea ("fire beats ice") instead of a table? |
| **Knowledge in the head vs. in the world** (Norman ch.3) | Keep rare or complex facts in the world: quest logs, pinned recipes, contextual prompts. Let frequent verbs become muscle memory. Reminders need both a *signal* and a *message* at the point of action. | Could someone returning after a week continue without a wiki? |
| **Forgetting curve and spacing** (Hodent ch.4). Meaningless material decays steeply. Each spaced repetition flattens the curve. | Space and interleave teaching: introduce A, then B, then combine them. Don't mass tutorials together. Add recaps when players resume. | Is each new mechanic used again soon after it's taught, and again later in a new context? |
| **Levels of processing** (Hodent ch.4). Deep, meaningful, action-based encoding beats acknowledging text. | Teach by having players *do* the thing in a context where it matters. | Is the mechanic first met as a situation, or as a text box? |
| **Three failure points** (Hodent ch.4). These are encoding, storage and recall. | Encoding failure: grab attention and make them do it. Storage failure: spaced, multi-context repetition plus recaps. Recall failure: persistent recognition cues such as button prompts. | When a player forgets, which of the three stages failed? |
| **Reconstructive memory** (Hodent ch.4, ch.7). Memory is rebuilt each time and can be distorted by leading words. Strong emotion raises confidence, not accuracy. | Players' after-the-fact accounts are unreliable. Ask neutral questions and trust observed behavior over recollection. | Do your survey questions contain loaded verbs? |
| **Primacy and recency** (Hodent ch.4). | People remember starts and ends best. Use that for loading tips, trailers and session openers and closers. | Is the most important message first or last? |

## 4. Learning

| Paradigm | Use it for | Limit |
|---|---|---|
| **Behavioral (conditioning)** (Hodent ch.8; Salen & Zimmerman ch.24) | Conditioned cues such as an alert sound before danger, and reinforcement of desired actions. | Ignores understanding. Punishing learners early hurts retention, because stress impairs motor learning (Hodent ch.8). |
| **Cognitive** (Hodent ch.8) | Respecting working memory limits and checking that learning transfers. | Transfer is rarely automatic. Test it, don't assume it. |
| **Constructivist/constructionist** (Hodent ch.8, ch.17) | Learning by doing, in context, with a purpose, with immediate feedback. This is the most reliable route to real transfer. | Hand-crafted teaching spaces cost more. |

Additional learning principles:

- **Play is a learning drive.** Crawford names learning as the primary motivation behind play (Crawford ch.2). Schell describes players building simplified mental models of systems (Schell ch.10). *Implication:* give players a model they can build, and keep it honest across the game. *Check:* can a tester explain why they won or lost?
- **Zone of proximal development ≈ flow channel.** Tasks that are just achievable with support teach best (Hodent ch.17). *Check:* is the next challenge reachable with what the player has just learned?
- **Slips vs. mistakes.** Experts *slip*: right goal, wrong execution. Novices make *mistakes*: wrong goal or wrong model (Norman ch.5). *Implication:* fix slips with constraints, distinct shapes and undo. Fix mistakes with a clearer model and guidance that doesn't blame the player.
- **Failure attribution.** Players stay only when they blame their own correctable mistake. They leave when they blame the controls or impossible demands (Crawford ch.6). Repeated early failures can teach helplessness (Norman ch.2). *Check:* after a death, can the player say what they'd do differently?
- **Terminology trap:** "positive" and "negative" reinforcement mean adding vs. removing a stimulus. In feedback loops, "positive" and "negative" mean amplifying vs. damping. Don't mix the two up (Salen & Zimmerman ch.18, ch.24).

## 5. Motivation

**Competing models. Use both, knowing when each applies:**
- **Maslow's hierarchy** (Schell ch.11): multiplayer and community reach lower, "stickier" needs such as belonging and esteem. It's useful as a coverage audit.
- **Hodent's non-hierarchical four types** (Hodent ch.6): she rejects the rigid pyramid because flow or ideals can override even basic needs. Her four types are (1) implicit/biological drives, including the social motives **power, achievement and affiliation**, (2) learned drives (reinforcement), (3) intrinsic needs (SDT, flow) and (4) individual differences. *When to use which:* Maslow for "does this game touch belonging/esteem at all?", Hodent's model for "which drive does this feature engage, and does it crowd out another?"

| Concept | Design implication | Quick check |
|---|---|---|
| **Self-Determination Theory**: competence, autonomy, relatedness (Hodent ch.6, ch.12; Schell ch.11) | *Competence:* visible short, mid and long goals, progress feedback, fair challenge. *Autonomy:* meaningful choices with visible consequences, and customization that shows up in play. *Relatedness:* distinct co-op roles, prosocial tools, low-toxicity design. | Can a novice name their next short, mid and long goal *and* say why each matters? |
| **Meaning** (Hodent ch.6) | Explain *why* before *what* and *how*. Purposes bigger than the self (a faction, guild or community goal) deepen commitment. Players should meet the lock before they get the key. | Does every unlock answer "why should I care now?" |
| **Overjustification** (Hodent ch.6; Schell ch.11) | Expected, controlling rewards for activities that are already fun can kill intrinsic drive once the rewards stop. Surprising rewards, or rewards that confirm competence, avoid this. | Would players still do this activity if the reward were removed? |
| **Incentive types** (Hodent ch.6) | From least to most controlling: *noncontingent* (surprise gift) → *engagement* (for starting) → *completion* (for finishing; a weak competence signal) → *performance* (for excellence; controlling unless paired with mastery feedback). | Is each reward's contingency deliberate? |
| **Wanting vs. liking; Hull's law** (Hodent ch.6) | Drive depends on need and on the value and probability of reinforcement. Craving isn't the same as enjoying. A missing expected reward feels like punishment. | Do players keep doing this while saying they don't enjoy it? That's a wanting-without-liking warning. |
| **Wanna vs. hafta** (Schell ch.11) | Pleasure-seeking and pain-avoiding motives use separate circuits. Streaks, timers and social guilt slide play toward obligation, and players eventually "divorce" the game. | Plot each retention hook on two axes: internal↔external and wanna↔hafta. |
| **Flow** (Csikszentmihalyi ch.3–4; Schell ch.10; Salen & Zimmerman ch.24) | Flow needs challenge matched to skill, clear goals, immediate feedback, and control under uncertainty. Challenge above skill causes anxiety. Skill above challenge causes boredom. Both low causes apathy. Balance depends on *perceived* challenge and skill. | Where exactly do long-session testers drop out of focus: a distraction, slow feedback, or a spike? |
| **Pleasure vs. enjoyment** (Csikszentmihalyi ch.3) | "Juice" and loot hits give homeostatic pleasure. Lasting enjoyment comes from growing mastery. Use extrinsic hooks only to get players into the autotelic loop. | Remove the rewards. Is there still a skill worth growing? |
| **Fair judgment** (Schell ch.11; Hodent ch.7) | Players accept losses but reject verdicts that feel unfair, even at a cost to themselves. Unexplained deaths, perceived rigging and pay-to-win cause rage-quits. | Can players see why they lost? |
| **Novelty** (Schell ch.11; Hodent ch.12) | Periodic twists break habituation after mastery. Novelty grounded in a new mental model lasts longer than cosmetic novelty. | What is new for the player after hour 5? |

Mindset theory (fixed vs. growth) is academically debated. Use effort-praising feedback without leaning on it as settled science (Hodent ch.6).

## 6. Reward schedules

| Schedule | Behavior it produces | Appropriate for | Caution |
|---|---|---|---|
| **Continuous** (every time) | Fast learning, fast extinction (Hodent ch.6) | Teaching a new verb; core-action feedback | Gets boring as a long-term reward |
| **Fixed ratio** (every N actions) | Steady work, with a pause after each reward (Hodent ch.6) | XP bars, skill unlocks, crafting; goals players can plan around | The post-reward pause is a natural quit point. Have the next goal ready |
| **Fixed interval** (after time T) | Low activity, then a spurt near the deadline (Hodent ch.6) | Daily rewards, build timers, habits | Never punish a missed interval (Hodent ch.12). Streak loss triggers loss aversion and churn (Hodent ch.7) |
| **Variable interval** | Steady checking (Hodent ch.6) | World events, rare spawns, ambient surprises | Can feel unfair if the variance is extreme |
| **Variable ratio** | Outcomes depend on an unpredictable number of attempts (Hodent ch. 6) | Optional variety over a dependable skill loop | Check unlucky tails, offer deterministic progress and flag payment links for review |

**Where sources differ:** Schell recommends variable rewards to fight habituation (Schell ch.13). Hodent describes their power alongside the gambling risk and prefers fixed schedules for habits and strategy, saving variable ones for bonuses outside the main goals (Hodent ch.6, ch.12). *Resolution:* variable *content* inside a skill loop is healthy, like a varied drop in a fight you chose and won. Variable reward as the *reason* for the loop, especially when paid for, is what to avoid. Salen & Zimmerman add a rule: keep punishments on *fixed*, predictable schedules and put rewards on variable ones (Salen & Zimmerman ch.24).

**Matching reward to task** (Hodent ch.6, heuristic): for repetitive or simple tasks, use salient extrinsic rewards that scale with effort. For creative, team or quality-driven tasks, use non-salient rewards and lean on intrinsic drivers. Make rewards launch the next goal and have the world react to them (Hodent ch.12). Reward vocabularies for variety: Glory, Sustenance, Access, Facility (Salen & Zimmerman ch.24), plus Schell's ten reward types (Schell ch.13).

**Ethical limits:**
- Flow and chance can turn compulsive. Bounded systems that replace real life are a harm, not a success metric (Csikszentmihalyi ch.3–4; Salen & Zimmerman ch.24).
- At scale, rare harms happen to real people every day. A one-in-a-million harm hits many players in a large audience (Schell ch.34).
- Don't monetize loss aversion: paid continues to save loot, or streak recovery fees (illustrated in Schell ch.12).
- Paid random rewards: disclose odds, add spending protections, respect age-gating, and follow current regional rules (industry practice). See [ethics and compliance](../../../game-business/references/10-ethics-and-compliance.md).
- The test: would you be comfortable explaining this schedule, and why you chose it, to the player?

## 7. Emotion

| Concept | Design implication | Quick check |
|---|---|---|
| **Arousal + labeling** (Hodent ch.7) | Emotion is bodily arousal interpreted by thought. Context decides whether a racing heart reads as thrill or anxiety. Use framing to steer the label. | Does the audio, art and UI framing match the intended emotion at this beat? |
| **Carryover misattribution** (Hodent ch.7) | Frustration from lag, ads, load stalls or a clunky store spreads to the whole game. | Are there non-gameplay irritants right before or after core play? |
| **Somatic markers** (Hodent ch.7) | Gut feelings tag past outcomes and speed up decisions under uncertainty. They're reliable in experts and noisy in novices. | Give consistent outcome cues so the right gut feelings can form. |
| **Appraisal/reappraisal** (Hodent ch.7) | Framing a loss around personal bests, team contribution or highlights softens it. | Does the loss screen show something the player did well or can improve? |
| **Visceral / behavioral / reflective levels** (Norman ch.2; Hodent ch.12) | Visceral: immediate aesthetic and startle reactions. Behavioral: feel, control, flow. Reflective: meaning, pride, blame. Attractive presentation raises perceived quality but never fixes bad controls. | Rate the feature at all three levels. Which one is weak? |
| **Loss aversion** (Hodent ch.7; Schell ch.12) | Losses hurt more than equal gains please. Players avoid risk on gains and seek risk to avoid a loss. | Is any cost framed as a loss when it could be framed as a gain? |
| **Protected danger / metacommunication** (Salen & Zimmerman ch.9, ch.24–25; Crawford ch.1; Schell ch.9) | A clearly marked frame signaling "this is play" lets players enjoy fear, conflict and taboo safely (Schell: thrill is fear minus actual death). | Is the safe frame clear? Is anything able to escape it, such as real money, real harassment, or real data loss? |
| **Psychic entropy** (Csikszentmihalyi ch.2) | Information that conflicts with the player's goals hijacks attention: confusion, unfairness, worry. | What makes players anxious that isn't the intended challenge? |

## 8. Cognitive biases: team and players

| Bias | Who | Effect | Countermeasure |
|---|---|---|---|
| **Curse of knowledge** (Hodent ch.2) | Team | You can't un-know how your game works | External tests with target players, never with devs, friends or family (Hodent ch.14) |
| **Hindsight bias** (Hodent ch.10; Norman ch.5) | Team | Test findings look obvious afterwards and get dismissed | Write predictions *before* the test |
| **Confirmation bias / ostrich effect** (Hodent ch.2, ch.15) | Team | Cherry-picking praise, avoiding bad metrics | Pre-registered hypotheses; report negatives first |
| **Self-fulfilling sampling** (Hodent ch.15) | Team | Surveying only retained fans hides why others quit | Include churned and non-engaged players |
| **Change-blindness blindness** (Hodent ch.4) | Team | Assuming changes get noticed | Verify noticing behaviorally |
| **Pygmalion effect** (Hodent ch.14) | Moderator | Expectations skew how testers perform | Neutral scripts; record behavior only |
| **Assuming others share your taste** (Schell ch.2) | Team | Building for yourself | Personas, and at least one anti-persona |
| **Explaining away anomalies** (Norman ch. 5) | Team | A repeated stumble gets blamed on the user | Check the cue, mapping and recovery cost. Reproduce serious issues even when they occur once |
| **Cognitive dissonance** (Hodent ch.6) | Both | Failing players blame the game. Devs blame testers | Observe the root cause before judging |
| **Framing/presentation** (Hodent ch.3) | Players | Polish and labels change perceived mechanic quality | Compare the same mechanic with placeholder vs. final presentation |
| **Anchoring / decoy** (Hodent ch.2, ch.15) | Players | Reference prices steer choices | Business use is governed by the ethics module |
| **IKEA effect** (Hodent ch.12) | Players | Things players make themselves feel more valuable | Make customizations visible during play |
| **Probability fallacies** (Schell ch.12; Salen & Zimmerman ch.15) | Players | Illusory streaks, gambler's fallacy, illusory control | Tune to *perceived* odds. Avoid streaks of bad luck that look like rigging |
| **Self-blame silence** (Norman ch.2) | Players | Players who blame themselves don't report problems | Don't rely on self-reports. Watch |

Hodent warns not to read testers' faces as a fun gauge, because cultural display rules mask expressions (Hodent ch.7). Schell recommends watching faces first during playtests (Schell ch.28). *Resolution:* treat faces as clues for *where* to look (confusion, frustration), then confirm with behavior, timing and neutral surveys.

## 9. Player differences

- **Skill:** experts filter attention better (Hodent ch.5), slip rather than make mistakes (Norman ch.5), and have reliable gut feelings (Hodent ch.7). *Implication:* tune for the target audience's skill ceiling, offer difficulty options, and let experts skip early teaching (Schell ch.13). *Check:* test separately with novices and veterans (Salen & Zimmerman ch.2).
- **Motivational profiles:** Bartle's Achievers, Explorers, Socializers and Killers (Bartle 1996), LeBlanc's 8 pleasures (Schell ch.9), Yee's clusters and the Big Five (Hodent ch.6). Hodent cautions that none reliably predicts behavior in a particular game (Hodent ch.6). Bartle himself treats types as primary leanings that shift, not fixed boxes (Bartle 1996). *Use:* as a coverage checklist for implicit motives (power, achievement, affiliation). Don't use them to segment individuals.
- **Age and access.** Test comprehension, reading, recovery time, text settings and precision with the intended audience. Avoid assigning a fixed capability from age.
- **Gender:** Schell lists statistical leanings as an *inclusion* tool (Schell ch.9). Hodent stresses that variation within a sex exceeds the difference between sexes, and that gaps reflect practice and culture (Hodent ch.2). *Rule:* never assume an individual's skill or genre taste from gender. Use the lists only to check you haven't excluded anyone.
- **Myths to reject:** matching "learning styles," brain-hemisphere sorting, and the idea that younger players multitask better. Attention demands differ with the person, situation and task.
- **Culture:** perception and meaning are top-down and shaped by culture (Hodent ch.3). Facial display rules vary (Hodent ch.7). Directions, timelines, color meanings and confirm/back conventions vary by locale, including right-to-left languages (Norman ch.3–4). *Check:* test icons and flows with in-market players.
- **Accessibility.** Review motor, hearing, speech, vision and cognitive demands. Provide alternative controls and equivalent cues. Invite people with relevant access needs and verify whether they can complete the intended action (Hodent chs. 3 and 11).

## Sources

Hodent, *The Gamer's Brain*, chs. 2–5, 7–8 and 11–14. Schell, *The Art of Game Design*, chapters on audience, motivation and challenge. Norman, *The Design of Everyday Things*, chs. 3–4. See the [reading map](../../SOURCES.md) and [player psychology](../03-player-psychology.md) for application and scope. Treat historical estimates and categories as hypotheses to check in context.

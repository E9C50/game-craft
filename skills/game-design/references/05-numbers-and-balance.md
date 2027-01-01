# Numbers, progression and balance

For a tuning request, keep the supplied table intact, make a revised table, and show exactly which decisions or outcomes changed. Use the [balance sheet](../templates/balance-sheet.md) for a reproducible CSV and the [calculation helper](../scripts/balance.py) for simple combat, drop and ledger models. A working formula can still encode the wrong game. Check resolution order against the build first.

Jump to [hits and time](#encounter-arithmetic), [pricing abilities](#build-a-cost-curve-from-comparable-objects), [counterplay](#counterplay-and-mixed-strategies), [growth](#choose-a-progression-curve-from-the-desired-pace), [drop probability](#randomness-and-the-unlucky-tail) or [matching](#pvp-tuning-and-fair-matching). For an unexplained live result, [check the observations](#interpret-observed-balance) first.

## Establish the target before fitting numbers

1. **State the intended trade.** Examples include a heavy strike that wins against armor but is unsafe on a miss, or an upgrade earned after three ordinary runs. Choose a context and tolerance. Differentiate equally viable, deliberately asymmetric, and optional challenge content.
2. **Choose an anchor.** Fix a representative enemy, a typical loadout and one clear pacing target. Normalize costs to a shared unit such as turns, useful damage, seconds of vulnerability or minutes of gathering. Keep incomparable benefits visible instead of hiding them in a score.
3. **Recover the implementation.** Trace the order of additive and multiplicative bonuses, mitigation, rounding, caps, cooldown start, simultaneous events, immunity, aim, reload and resource exhaustion. Use the real game formula if supplied. Label a substitute model and list excluded factors.
4. **Compare at least two states.** Include the weakest legal build and a strong optimized pairing, short and long fights, single and grouped targets, novices and practiced players as appropriate. Test previous content after changing an early anchor.
5. **Change the smallest lever.** Keep a before/after output and reason. If the goal is timing, a damage increase may achieve nothing until a hit breakpoint. If the goal is variety, a new situation may outperform a stat increase.

## Encounter arithmetic

Assume deterministic hits, flat armor, no healing and the first hit at time f. Let H be target health, d raw damage, a armor and t the time between successful hits. All times use seconds.

| Quantity | Definition | Use and limit |
|---|---|---|
| Applied damage | h = max(0, d − a) | Zero means immune in this model. Apply any game-specific minimum explicitly |
| Hits to kill | k = ceil(H / h) for h > 0 | A discontinuous step. Rounding occurs after calculating applied damage |
| Time to kill | f + (k − 1) × t | The last hit requires no following recovery to kill. Recovery still matters before the next target |
| Sustained damage per second | h / t | Approximation for uninterrupted fire. A short fight may reverse the ranking |
| Waste at death | k × h − H | Large overkill may mask the value of further upgrades |
| Effective health under fractional mitigation m | H / (1 − m), for 0 ≤ m < 1 | Applies to a constant proportional reduction. Flat armor depends on hit size |

To reach at most k hits with integer raw damage and fixed integer armor, target d ≥ a + ceil(H/k). Verify exactly k by checking that k−1 hits still do less than H. With a magazine of b shots and an **extra** delay r per reload beyond the usual interval, add floor((k−1)/b) × r. If reload replaces the interval, add only the difference. Simulate the schedule for burst fire, interruption and resource-limited abilities.

### Worked change · a small buff with no visible payoff

| Variant | Raw / armor | HP | First / interval | Applied | Hits | Time | Sustained DPS |
|---|---|---:|---|---:|---:|---:|---:|
| Baseline | 24 / 4 | 100 | 0.2 / 0.5 | 20 | 5 | 2.2 s | 40 |
| Light buff | 25 / 4 | 100 | 0.2 / 0.5 | 21 | 5 | 2.2 s | 42 |
| Breakpoint | 29 / 4 | 100 | 0.2 / 0.5 | 25 | 4 | 1.7 s | 50 |

If the request is “make this one enemy take four hits,” setting its HP to 80 at the original damage achieves that result for this weapon. Increasing the weapon to 29 affects the whole roster. Compare both changes against other weapons and enemy types before choosing. At 81 HP the original attack is back to five hits. Run [combat.csv](../examples/combat.csv) and add the 80/81 pair. For an action game also check whether either change skips a teachable enemy move.

## Price abilities by opportunity cost

List direct resources, occupied action time, slot cost, exposure during recovery, range, number of likely targets and control value. A raw damage budget cannot price a stun if it cancels a lethal attack. Use an outcome table by context before translating benefits into damage equivalents.

| Ability | Time locked | Energy | Against one unarmored target | Against three clustered targets | Liability |
|---|---:|---:|---:|---:|---|
| Needle | 0.4 s | 2 | 18 | 18 total | Poor area coverage |
| Arc | 1.0 s | 5 | 24 | 72 total | Requires a cluster and a longer safe window |

Needle produces 9 damage per energy. Arc produces 4.8 per hit target per energy and overtakes Needle at two targets. At two targets Arc deals 48 per occupied second versus Needle's 45. Check actual cluster frequency, interruption and whether the second target is already nearly dead. Making sparse encounters the norm changes balance even when the table stays fixed.

For a larger roster, fit a baseline cost curve to **comparable** actions. Plot observed power against cost. Investigate residuals, then separate intended niches from accidental outliers. A mechanic that scales with allies should be tested in a full team. If two multipliers of +50% stack independently, the result is 2.25×, versus 2× for an additive pool. Write down the stacking rule. Check zero, one, maximum, duplicate and cap-adjacent sources.

## Build a cost curve from comparable objects

Start with a table the team can challenge. A **cost curve** predicts a fair cost for a bundle of benefits under specific conditions. A **power curve** asks what an extra unit of budget buys. Either direction may have steps, caps, minimum prices or multiple effects at a price. Do not invert a staircase and expect a unique answer.

### Worked fit · beacons on the night ferry

An escort boat must pass two reefs before fog closes the channel. One crew action installs a beacon. Light reveals hazards and shielding absorbs damage. In this prototype a point of light and a point of shield have consistent definitions, and all placements take the same action. Work in brass tokens. Keep the actual prices in a read-only column.

| Beacon | Light | Shield | Special | Listed price | Baseline prediction | Residual, listed minus prediction |
|---|---:|---:|---|---:|---:|---:|
| Wick | 1 | 0 | None | 4 | 4 | 0 |
| Double wick | 2 | 0 | None | 6 | 6 | 0 |
| Cage | 1 | 1 | None | 7 | 7 | 0 |
| Harbor | 2 | 1 | None | 9 | 9 | 0 |
| Bell | 1 | 1 | Warns a second boat | 9 | 7 | +2 |
| Shell | 1 | 2 | None | 9 | 10 | −1 |

1. **Fix the anchor.** Set one token as the accounting unit, one escort as the horizon, one slot and an ordinary route as the common context. State the intended role of a starting allowance. Compare the prices of units that players can actually afford at that time.
2. **Pick vanilla objects.** Compare Wick to Double wick. One more light costs 2. Compare Wick to Cage. One shield costs 3. Wick implies a base of 2. The provisional model is `2 + 2 × light + 3 × shield`. Hold Harbor out of the fit, then check its price. If all objects have twice as much light as shield the data cannot separate the two effects. Ask for an independent comparison or leave both values unresolved.
3. **Value differences.** The Bell buys its warning for a listed premium of 2. Estimate actual benefit from paired routes. Suppose it saves a 6-token rescue in half the two-boat trips and only half the trips have a partner. Under these assumptions its expected avoided expense is 1.5. A crew choosing after seeing a partner can obtain an expected 3 on those trips. If warning a friend is intrinsically satisfying, list that gain separately.
4. **Add costs outside the sticker.** An exclusive bracket kit costs 6 and serves three installs. Allocate 2 per install when evaluating whether to research the kit. For a captain who already bought it, the next install faces no extra kit purchase. Also check the value of the displaced slot and the time exposed while building. Avoid charging twice for the same lost opportunity. At one use or ten uses, show how the recommendation changes.
5. **Verify residuals.** Shell sits one token under the model. A fragile introductory escort might intentionally subsidize defense. Test the last hit absorbed, build timing, storage cap and the alternative bought with the saved token. If the free token buys a decisive repair, moving from 9 to 10 may change the whole trip. Change the offending context or price and re-check all earlier missions.
6. **Diagnose model failure.** Group residuals by tier, resource color, faction and pairings. If every dual-purpose beacon is cheaper, examine a shared setup cost or diminishing returns. If shield matters only above a threshold, add a breakpoint or a separate table per threat class. A good launch-day fit can fail after players discover a new combination. Preserve exceptions with a reason, owner and re-test condition.

### Price the option to change your mind

Use two states, clear with probability 0.75 and fog with probability 0.25. A generalist produces 8 useful points in either. A specialist scores 4 in clear, 16 in fog. Locked before the forecast, the specialist averages 7 against 8. With a perfect forecast and free swapping, taking the best of the two each time yields 10. The option is worth 2 over the generalist if both are owned.

Suppose changing from the generalist costs 3 useful points per switch and the choice resets freely after each trip. Switch only in fog. Expected output becomes 0.75 × 8 + 0.25 × (16 − 3) = 9.25. A 3-point **upfront** slot reservation paid on every trip instead gives 10 − 3 = 7. The difference is when information arrives and how often the cost is paid. For persistent loadouts count switches on actual sequences. For partial forecasts use conditional probabilities for each signal and compare legal actions at the moment of choice.

## Counterplay and mixed strategies

**Transitive** comparisons ask how much more an upgrade buys in a shared role. **Intransitive** comparisons ask which opponent or context makes the lower-ranked tool preferable. Use a transitive backbone for growth and explicit counters for horizontal variety if both serve the game. A cycle on paper needs accessible counters, readable commitments and enough time or information to act.

Two crews simultaneously choose a maneuver. Payoffs below are points to the row crew, with equal losses to the column crew. A win with Rush over Brace is worth two points. The other wins are worth one. Ties award zero. This fictitious scoring system is symmetric between crews.

| Row versus column | Rush | Brace | Feint |
|---|---:|---:|---:|
| Rush | 0 | 2 | −1 |
| Brace | −2 | 0 | 1 |
| Feint | 1 | −1 | 0 |

For an opponent using probabilities r, b, f, the three pure payoffs are `2b − f`, `−2r + f` and `r − b`. A full-support equilibrium must make these equal. In this symmetric zero-sum case the common value is zero. Solve `f = 2b`, `f = 2r`, `r + b + f = 1`. The result is Rush 25%, Brace 25%, Feint 50%. Substitution gives zero in every row. Against an even one-third mixture Rush instead earns one-third of a point per exchange. Equal pick share is a poor target for this payoff table.

For a small asymmetric table choose candidate active rows and columns. Set active actions indifferent against the other side's mixture, include the probability sums, reject negative weights, and verify that no excluded row earns more and no excluded column lets the minimizer pay less. A zero-probability action can still tie. A pure equilibrium, if it exists, may be an intentional lesson. Verify with a hand calculation and a best response.

The result assumes one simultaneous choice, equal execution, no visible windup and the stated utility. In an action game a readable start converts the decision into a sequence. Build a response tree with reaction window, input buffer, costs on miss, network delay and recovery. If Brace cannot be selected after seeing Rush, counterplay may involve anticipation or positioning. Check [decision design](02-core-loops-and-mechanics.md) and [contact timing](../../game-art/references/details/code-pixel-motion.md) before changing damage.

### Encounter pacing beyond sustained DPS

Draw the event timeline. For the baseline above, contacts occur at 0.2, 0.7, 1.2, 1.7 and 2.2 s. With a four-shot magazine and an extra 0.8 s reload, the fifth moves to 3.0 s. A four-hit kill at 1.7 s now saves 1.3 s. Test switching targets with the magazine still empty. A benefit in a duel can vanish over two consecutive waves.

For independent hits with constant accuracy u and fixed required hits k, mean shots to finish is k/u for u > 0. With unlimited shots at fixed intervals the mean final contact time is `f + (k/u − 1)t`. A reload introduces a discontinuity. For 4 required hits and 80% accuracy, the chance of killing before a four-round reload is 0.8⁴ = 40.96%. Using the average shot count inside a floor operation loses that distribution. Enumerate outcomes or simulate the actual firing sequence, including early death, empty magazines and missed weak points.

For groups, trace damage **taken** too. Two enemies each hit for 6 at 1, 2 and 3 s while alive. Killing one at 1.7 s and the second at 3.4 s gives 12 + 6 + 6 = 24 damage. Spreading damage so both survive all three pulses gives 36. Healing, stagger, target selection and simultaneous event order can reverse priorities. Verify whether eliminating an attacker protects the player more effectively than an armor upgrade.

## Choose a progression curve from the desired pace

Let i start at 0. Keep the **cost of the next level** separate from the **total needed so far**. Compute earning rate in the same units and estimate time for each step. A player who earns more per fight may level faster even as nominal costs rise.

| Aim | Candidate curve | Calibration and danger |
|---|---|---|
| Predictable steps | c(i) = a + b i | Total for n steps = n a + b n(n−1)/2. Fixed increments shrink in relative importance |
| Constant proportional growth | c(i) = a r^i | For positive a and n intervals to target z, r = (z/a)^(1/n). Total = a(r^n−1)/(r−1) or n a at r = 1. Long tails grow quickly |
| Diminishing marginal gain | benefit(x) = M x/(K+x), K > 0 | At x = K the player has half of M. A hidden cap can turn late choices into traps |
| Hand-authored gates | Set a few target times, interpolate between, then round | Inspect every step after rounding and sum the entire path. A new tier can make a sharp discontinuity |

Illustration with 3 steps costing 100, 150, 200 XP and earnings of 25, 30, 50 XP/min gives 4, 5, 4 minutes, 450 XP total. If the middle step should last 4 minutes, test 120 XP there. Check carry-over XP, finite encounter counts and whether an earned unlock still has time to teach its use before the next step.

### Match shape to perception

Declare the independent variable first. A curve of cumulative unlocks over time and a curve of price per unlock over level answer different questions. For each option plot the value, the change per step, the relative change where defined, and the time at the intended earning rate.

| Shape | Example with x ≥ 0 | Use | What the player can feel or miss |
|---|---|---|---|
| Identity | y = x | Convert one shard to one progress mark | Transparent, easy to budget. An extra exchange screen may be redundant |
| Linear or affine | y = a + bx | Fixed damage per rank, constant increase in price | Predictable absolute gain, declining percentage gain for a rising positive stat |
| Triangular | y = x(x+1)/2 for integer x | Total cost of ranks priced 1, 2, 3 and so on | Gentle start, increasingly long saving at fixed income. Check the last rank |
| Exponential | y = a r^x, r > 1 | Preserve a proportional difference over bounded tiers | Growth can swamp fixed bonuses. Evaluate maximum storage, readable digits and lower-tier viability |
| Logarithmic | y = a log(1+x/k), k > 0, a > 0 | Compress long tails while always allowing growth | Early choices feel large, later points can disappear under rounding. The function has no finite ceiling |
| Saturating | y = Mx/(K+x), K > 0 | Approach a finite limit on mitigation or convenience | State the ceiling and preview the next gain. Avoid a hidden near-worthless upgrade |
| Piecewise | Connect authored anchor pairs, interpolate inside each interval | Tutorial, new mechanic or endgame transition | Preserves intentional spikes. Inspect continuity at both sides of every knot and behavior outside the domain |
| S-curve | y = M/(1+exp(−k(x−c))), k > 0 | Gradual start, fast middle and mature plateau | The midpoint at c is half of M. First and last rewards may feel inert. Normalize endpoints when exact start and end matter |

**Fit power against challenge.** Across three tiers let target health be 100, 130, 169. Applied damage of 20, 25, 31 yields 5, 6, 6 hits. The player sees an upgrade yet loses tempo. For exactly five hits against the last target, integer damage must be at least 34 and at most 42. Test 33, 34, 42 and 43. A deliberate sixth hit can make space for a second enemy pattern. Record that goal. Raising enemy health and weapon power in lockstep while also raising defense, enemy count and incoming pressure can secretly steepen the curve.

**Fit the journey, then the rates.** For each transition record guaranteed XP, optional XP, encounters per minute, travel, fixed cutscenes and carried surplus. A 120 XP step at 30 XP per fight needs four fights from empty. Three fights suffice with 30 carried in. If fights last 45 seconds with 15 seconds of travel only between fights, the paths take 225 and 165 seconds. A repeatable average per minute may include a final walk the player never takes. Use discrete encounters for short chapters. Include the next place to apply the skill and a release valve if the earnable supply is finite.

## Randomness and the unlucky tail

For independent attempts with probability p, the chance of at least one success by n is 1−(1−p)^n. Mean attempts to the first success is 1/p when p > 0. For 0 < p < 1 and target coverage 0 < q < 1, required attempts are ceil(log(1−q)/log(1−p)). Avoid interpreting an average as a promise.

- At 5% independent chance, about 35.85% still miss after 20 attempts. At least 59 attempts are needed for 95% coverage. A guaranteed success on attempt G changes survival to zero at G and the mean to [1−(1−p)^G]/p for p > 0. At p = 0 a finite guarantee gives a mean of G. Without one the item is unreachable.
- If the chance changes with each failed attempt, multiply conditional failure probabilities along the failure path. For a finite bag sampled without replacement, update counts each draw. Correlated bonuses and duplicate protection require explicit states. Do not use the independent formula for them.
- A 50% chance of 0 and 50% chance of 20 has mean 10 and standard deviation 10. A fixed 10 has the same mean but cannot leave a player below a 5-unit gate. Compare the lower tail and time lost. For essential progression give a reliable route.
- For nontrivial systems, enumerate small states exactly or simulate with recorded seeds and assumptions. Compare against a hand-computed case, repeat with independent seeds and report uncertainty and unsuccessful runs. Sampling cannot prove that no impossible state exists. Paid randomness needs a separate [ethics review](../../game-business/checklists/monetization-ethics.md).

### Build a probability model before simulating

Write the sample space and whether events exclude each other. For a weighted table, normalize by the total **eligible** weight at that stage, then multiply conditional probabilities down each branch and add disjoint paths to the same result. A 20% roll into a rare pool with eligible weights 1, 2, 7 makes the weight-2 target a 4% drop overall. If only the weight-7 item becomes ineligible and the pool remains at 20%, the target moves to 0.2 × 2/3, about 13.33%. If the game grants a duplicate currency instead of rerolling, its probability remains 4%. Define the empty-pool case.

For rewards x with probabilities w, compute `E[X] = Σ wx` and `Var(X) = Σ wx² − E[X]²`. Variance uses squared units. Standard deviation uses the original units. Means add across attempts even when correlated. Variances add only when covariance terms vanish. Compare likely streaks, shortfalls at the gate and the fraction with no meaningful choice before the session ends. A distribution that improves average income can strand more newcomers.

| Mechanism | Calculation | Failure to check |
|---|---|---|
| Independent fixed rolls | At p = 0.2, three misses have probability 0.8³ = 0.512 | A past miss does not raise the next chance |
| Bag without replacement | One marked token in five. Three misses have probability (4/5)(3/4)(2/3) = 0.4 | State when the bag refills and what a reconnect restores |
| One escalating counter | Conditional chances 10%, 20%, 40%, then 100%. First-success probabilities are 0.1, 0.18, 0.288, 0.432 | Reset on the specified result. A guaranteed rarity may still miss the target item |
| Independent extra slot | Two independent 10% slots give 1 − 0.9² = 19% for at least one | Expected count 0.2 differs from the chance of getting at least one |
| Shared roll | One 10% party roll grants everyone the item or nobody | Individual rate stays 10%. Four members do not get four independent chances |

For the escalating counter, expected attempts are `1 + 0.9 + 0.72 + 0.432 = 3.052`. The long-run success fraction per trial under identical completed reset cycles approaches 1/3.052, about 32.8%. That is different from the next trial's conditional chance. Some games call a failure-dependent schedule a “pseudo-random distribution.” Distinguish the authored schedule from the random number generator implementing it. Show the current odds, guarantee scope and reset conditions. If a player can leave, change pools or switch devices, specify persistence and test each transition.

**Collection tail.** For m equally likely distinct items, one independent item per draw, duplicates retained and no trading, with j already owned the next new item has probability (m−j)/m. The expected total draws for the full set are m × (1 + 1/2 + … + 1/m). Four items take 4 + 4/3 + 2 + 4 = 8⅓ draws on average. The last missing item alone takes four. If the item pool triggers with independent probability p per attempt, divide expected draws by p for p > 0. Weighting, choice boxes and duplicate exchanges change the states. For a must-have ability offer a visible deterministic route and compare worst-case effort.

**Perception and honesty.** A bad run can look like a broken promise. Ask for the actual history, displayed rule, eligibility and counter state. Players may expect a small sample to look balanced, remember a loss more clearly than a routine success, or expect a miss to make a hit due. A 75% success still permits two independent failures in succession with probability 6.25% from a specified start. The chance of seeing such a pair somewhere in a long session is different. Verify the telemetry before assigning a bias. Give exact terms, separate per-attempt odds from cumulative odds, and show progress toward a genuine fallback. Avoid deceptive near misses and undisclosed changes.

## A workbook the team can maintain

Keep raw exports immutable. Give each table a stable key, a version and units. Use named inputs, explicit lookup failures, inexpensive sanity checks and charts of residuals. If the user needs a CSV, export the specific changed rows with both the result and its reason. Do not substitute a workbook for an in-project change the user requested.

| Table and row grain | Main columns | Derived checks |
|---|---|---|
| Anchors, one per scenario | Scenario ID, target, tolerances, device, skill bracket, rules revision | Flag missing reference, invalid unit and duplicate ID |
| Ability costs, one per variant | Ability ID, base, benefit vector, prerequisite allocation, context and price | Predicted = base + sum of products, residual = price − predicted. Sort residuals by tier |
| Combat grid, one per attacker × defender | Version, gear, HP, mitigation, startup, interval, magazine, reload | Applied damage, hits, reloads, kill time and enemy actions survived. Report immune separately |
| Progression, one per step | Rank, input XP, award source, fight seconds, travel, carry, next price | Whole encounters, carry out, step time and cumulative time. Flag tiers without enough available XP |
| Drop states, one per counter × pool | Counter, eligibility, conditional hit chance, survival entering step | First success mass = survival × chance. Carry failure mass forward and check the sum including the tail |
| Stock ledger, one per event | Transaction, owner, unit, timestamp, opening, sources, sinks, transfers and loss | Reconcile closing to next opening. Distinguish stock from flow and compare to [economy](06-economy-design.md) |
| Matchups, one per context × pair | Map, patch, skill, choices available, picks, wins, draws, losses | Denominators, expected score, uncertainty and mirror policy. Compare both sides |
| Candidate patch, one per changed field | ID, old, proposed, reason, affected threshold, reference scenario, owner | Signed change, out-of-tolerance neighbors, regression and reversal instructions |

Lock the imported revision while comparing scenarios. Round at the same step as the game. Test the exported values after import. An integer column that truncates 0.95 or a percent entered as 5 instead of 0.05 can invalidate an entire sheet.

## Interpret observed balance

A 55% win rate for a specialist can reflect skilled players picking it. Split by skill, mode, map, equipment, party size, version and matchup before making a recommendation. Use uncertainty intervals and occurrence counts. A common action can be convenient or easy to discover. A rare tactic can still dominate tournament play. Look for a credible counter, its cost and how the opponent learns it.

**Deliver** the original and proposed values, units, anchors, computed consequences, reason, side effects, test and rollback. Flag missing inputs. Never silently replace a real formula with this helper's approximation. Run the [balance review](../checklists/balance-review.md) and use [economy design](06-economy-design.md) for resources across sessions.

### PvE tuning pass

1. Select a teaching encounter, a pressure test and a later combination. State what the player must have a chance to learn in each. Give the designer control over one variable for the comparison.
2. Run the intended build, plausible low-income build and strongest accessible synergy. Record initial geometry, seed if used, time to first threat, meaningful choices, hits before the first interrupt, resources at exit and time back to the decision on failure. Separate avoidable damage from unavoidable costs.
3. Test intentional failure. Miss the first weak point, enter with an empty magazine, spend the optional currency and carry a previous injury. A compulsory gate needs an achievable path after any permitted spending sequence. Document a recovery route or protect required resources.
4. Change one rule at the failed step. An extra turn before a storm tests planning. A clearer tell tests perception. A larger resource grant tests scarcity. Retest the next encounter and inspect whether the added benefit silently removes its lesson. Use the [difficulty chart](04-difficulty-and-pacing.md) for transfer.

### PvP tuning and fair matching

Separate **balance of options**, **quality of opponents** and **progress on a ranked ladder**. A matchmaker can make outcomes close while a single loadout crowds out all alternatives. A reward ladder may rise with participation even if estimated ability is stable. Report each separately.

For an illustrative two-player Elo convention, expected score `E = 1/(1+10^((opponent−self)/400))`. Update the rating by `K × (actual score − E)` where a draw scores 0.5. With equal ratings and K = 24, a win adds 12 and a loss subtracts 12. At a 200 point advantage E is about 0.76. That is an expected **score**, equal to win probability only in a no-draw model. Scale and K are design choices. Test how fast provisional players settle and how a returning expert is handled.

Glicko adds uncertainty to the estimate. A new or long-absent competitor may warrant more uncertainty than an established one. Use the [author's rating model](https://www.glicko.net/glicko/glicko2.html) when implementing it. Team composition, cooperative roles, free-for-all placement and asymmetric maps need separate modeling and validation. Do not feed a four-player team result into six invented independent duels.

- **Before queueing**, specify acceptable skill spread, party balance, latency, input constraints, expected wait and which constraints may relax with time. Measure the tails for low-population regions, unpopular roles and very high skill. Offer a visible choice to wait longer when widening a search has a large cost.
- **At match start**, record a minimized match ID, version, map, sides, relevant rating bucket and uncertainty, roles, premade size, choices actually available, picks and bans, predicted score, latency band and queue time. Capture draws, early exits, disconnects and rule exceptions. Use a fixed policy for incomplete matches and report how exclusions affect results.
- **Afterward**, compare predicted-score bins to observed scores with counts. Stratify by side and skill. Inspect counters, time to respond and first-mover advantage. Compare pick share among eligible opportunities with performance when picked. Include blind and counter-picks separately. A mirrored match supplies no win-rate contrast between identical choices.
- **Before a patch**, reproduce the disputed interaction, run the revised table against the same legal states and test the counter with someone who knows it. Monitor old and new cohorts after deployment only when authorized. Never target losses to stimulate purchases or force a winning streak.

**A misleading aggregate.** In a synthetic comparison, experts win 72/90 with Beacon A and 9/10 with B. Learners win 2/10 with A and 27/90 with B. Pooled A wins 74/100 to B's 36/100, yet B leads in both groups. Standardizing to equal expert and learner weights gives A 50% and B 60%. The small cells still carry substantial uncertainty and selection can persist inside a group. Inspect counter-picks, map mix and exposure. These counts motivate a test, not a causal buff.

### Where to look first by genre

| Context | First comparison | Boundary to probe |
|---|---|---|
| Action, fighting | Active frames versus recovery and range | Last safe cancel, trade, whiff and buffered reply |
| Tactics, strategy | Value per activation, territory and production time | First-mover reach, queue overflow, loss of worker |
| Deckbuilder | Draft opportunity, draw consistency and deck size | Combo assembled early, depleted deck and tutor effects |
| Loot RPG | Time to a usable build and value of the last missing piece | Dry streaks, repeated duplicate, respec cost and guaranteed path |
| Platformer | Reachable landing interval across permitted speeds | Earliest, latest and assisted input on actual surfaces |
| Builder or survival | Throughput, consumption and stock buffer | Shutdown and achievable restart at zero income |
| Puzzle | Information needed to distinguish solutions | Accidental bypass, ambiguous rule, forced reset and hint cost |

The pairing of numbers and scenarios is the deliverable. A new stat table should identify what changed for the player and what could still disprove the choice in a build.

## Produce an importable revision

For an exported flat-armor table, run the [constrained change and forward check](../templates/balance-sheet.md#change-the-smallest-shared-value-that-works). The feasible damage interval for a requested hit count is a half-open range. Intersect all protected matchup ranges **before** writing a shared change. If the intersection is empty, report both edges and the reason. Do not silently break a counter. For a reward change, compare [whole sessions and a changing inventory](../templates/balance-sheet.md#check-the-time-to-a-reward-and-the-actual-remaining-pool). Restoring a counter and removing copies from a real pool require different state transitions.

## Sources

Schreiber and Romero, *Game Balance*, chs. 1–5 (anchors and curves), 8–12 (costs, builds, combat and progression), 13–15 and 17–21 (analysis and luck). Adams and Dormans, *Game Mechanics*, chs. 4–8 on feedback and modeling. Schell, *The Art of Game Design*, 3rd ed., chs. 12–13. The formulas above are explicit mathematical models with original values. The code is an independent implementation.

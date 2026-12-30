# Numbers, progression and balance

For a tuning request, keep the supplied table intact, make a revised table, and show exactly which decisions or outcomes changed. Use the [balance sheet](../templates/balance-sheet.md) for a reproducible CSV and the [calculation helper](../scripts/balance.py) for simple combat, drop and ledger models. A working formula can still encode the wrong game. Check resolution order against the build first.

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

## Choose a progression curve from the desired pace

Let i start at 0. Keep the **cost of the next level** separate from the **total needed so far**. Compute earning rate in the same units and estimate time for each step. A player who earns more per fight may level faster even as nominal costs rise.

| Aim | Candidate curve | Calibration and danger |
|---|---|---|
| Predictable steps | c(i) = a + b i | Total for n steps = n a + b n(n−1)/2. Fixed increments shrink in relative importance |
| Constant proportional growth | c(i) = a r^i | For positive a and n intervals to target z, r = (z/a)^(1/n). Total = a(r^n−1)/(r−1) or n a at r = 1. Long tails grow quickly |
| Diminishing marginal gain | benefit(x) = M x/(K+x), K > 0 | At x = K the player has half of M. A hidden cap can turn late choices into traps |
| Hand-authored gates | Set a few target times, interpolate between, then round | Inspect every step after rounding and sum the entire path. A new tier can make a sharp discontinuity |

Illustration with 3 steps costing 100, 150, 200 XP and earnings of 25, 30, 50 XP/min gives 4, 5, 4 minutes, 450 XP total. If the middle step should last 4 minutes, test 120 XP there. Check carry-over XP, finite encounter counts and whether an earned unlock still has time to teach its use before the next step.

## Randomness and the unlucky tail

For independent attempts with probability p, the chance of at least one success by n is 1−(1−p)^n. Mean attempts to the first success is 1/p when p > 0. For 0 < p < 1 and target coverage 0 < q < 1, required attempts are ceil(log(1−q)/log(1−p)). Avoid interpreting an average as a promise.

- At 5% independent chance, about 35.85% still miss after 20 attempts. At least 59 attempts are needed for 95% coverage. A guaranteed success on attempt G changes survival to zero at G and the mean to [1−(1−p)^G]/p for p > 0. At p = 0 a finite guarantee gives a mean of G. Without one the item is unreachable.
- If the chance changes with each failed attempt, multiply conditional failure probabilities along the failure path. For a finite bag sampled without replacement, update counts each draw. Correlated bonuses and duplicate protection require explicit states. Do not use the independent formula for them.
- A 50% chance of 0 and 50% chance of 20 has mean 10 and standard deviation 10. A fixed 10 has the same mean but cannot leave a player below a 5-unit gate. Compare the lower tail and time lost. For essential progression give a reliable route.
- For nontrivial systems, enumerate small states exactly or simulate with recorded seeds and assumptions. Compare against a hand-computed case, repeat with independent seeds and report uncertainty and unsuccessful runs. Sampling cannot prove that no impossible state exists. Paid randomness needs a separate [ethics review](../../game-business/checklists/monetization-ethics.md).

## Interpret observed balance

A 55% win rate for a specialist can reflect skilled players picking it. Split by skill, mode, map, equipment, party size, version and matchup before making a recommendation. Use uncertainty intervals and occurrence counts. A common action can be convenient or easy to discover. A rare tactic can still dominate tournament play. Look for a credible counter, its cost and how the opponent learns it.

**Deliver** the original and proposed values, units, anchors, computed consequences, reason, side effects, test and rollback. Flag missing inputs. Never silently replace a real formula with this helper's approximation. Run the [balance review](../checklists/balance-review.md) and use [economy design](06-economy-design.md) for resources across sessions.

## Sources

Schreiber and Romero, *Game Balance*, chs. 1–5 (anchors and curves), 8–12 (costs, builds, combat and progression), 13–15 and 17–21 (analysis and luck). Adams and Dormans, *Game Mechanics*, chs. 4–8 on feedback and modeling. Schell, *The Art of Game Design*, 3rd ed., chs. 12–13. The formulas above are explicit mathematical models with original values. The code is an independent implementation.

# Reproducible balance sheet

Keep the user's source data unchanged. Deliver a copy with changed rows identified, an export with units, and a short explanation of the intended behavior. If the game's formulas differ from these models, implement or trace the actual rules instead.

## Inputs and assumptions

| Build, scenario and segment | Source or assumed value | Unit, precision and valid range | Order of operations | Design target and tolerance |
|---|---|---|---|---|
| | | | | |

Keep raw inputs, calculations, scenario comparisons and recommendations separate. For a workbook, reference inputs by cell or named range and verify the exported results against a hand-worked row. In CSV use stable IDs, decimal points and UTF-8. A missing value needs an explicit decision before doing arithmetic.

## Optional local calculator

Run from the game-design skill directory using Python 3.10+ and its standard library. The [helper](../scripts/balance.py) reads one independent case per row and prints CSV. Add `-o result.csv` to create a **new** file. Existing files are protected. A rejected input stops the run before any output rows are written.

```sh
python scripts/balance.py combat examples/combat.csv
python scripts/balance.py economy examples/economy.csv
python scripts/balance.py loot examples/loot.csv
```

| Input | Exact meaning | Output interpretation |
|---|---|---|
| [combat.csv](../examples/combat.csv) | `target_hp` positive, `damage` positive, `flat_armor` nonnegative, `first_hit_s` time from start to first contact, `interval_s` positive gap between hits | Repeated guaranteed hits. Timing excludes recovery after kill. Immunity gives empty hit/time fields and zero DPS. No criticals, misses, reloads, rounding or healing |
| [economy.csv](../examples/economy.csv) | `opening` + `earned`, apply optional `cap`, then `required`, then one `optional_price` if `reserve` survives. Blank cap means unlimited. Zero optional price means no optional purchase | `blocked` leaves required unpaid, `below_reserve` means required was paid but the buffer did not survive, `deferred` means the optional purchase was skipped. Carry balances forward explicitly |
| [loot.csv](../examples/loot.csv) | `chance` is a decimal from 0 to 1. `attempts` is a nonnegative integer. Optional `guarantee_on` is the positive attempt number guaranteeing the first success | Independent fixed probability from a fresh counter until the guarantee. The mean includes trials beyond the displayed horizon. No soft pity, draws without replacement or duplicate rules |

Each input has a unique plain-text `id`. Use the exact example headers, in any order. Numbers must be nonnegative with up to 16 significant digits, absolute decimal exponent up to 12 and value at most 10¹². Trial counts are capped at 10 million. Results use high-precision decimal arithmetic with finite rounding. The miss probability remains available in scientific notation for tiny nonzero tails even when the displayed success probability rounds to one. Round only for display. The tool is optional. If unavailable use [the formulas](../references/05-numbers-and-balance.md) and [ledger order](../references/06-economy-design.md) manually.

## First affordable upgrade over several periods

Use [progression.py](../scripts/progression.py) with [salvage.json](../examples/salvage.json) for a finite, independent income table. Run from game-design. These commands leave the inputs untouched.

```sh
python scripts/progression.py examples/salvage.json
python scripts/progression.py examples/salvage.json --free-job 8
python scripts/progression.py examples/salvage.json --cap 16
```

One period starts with a job. Credit income, discard overflow, try one compulsory payment, then buy the first upgrade if the reserve survives. The first opportunity is after period one, even for a rich starter. Stop each path when the upgrade is bought, when payment fails without recovery, or at the horizon. No optional early spending, correlated income, skill changes, trading or player attrition are modeled.

- Supply integer units from 0 through 1,000,000. Use `periods` from 1 to 120, `opening` no greater than `cap`, positive `price` and `cap`, nonnegative `reserve` and `required`. A reserve or bill that cannot fit is a design finding. The command-line cap replaces the input cap for one comparison.
- `income` consists of 1–24 distinct `[amount, weight]` pairs. Positive integer weights up to 1,000 are normalized each ordinary period. Here 2 occurs one quarter of the time and 12 three quarters.
- With `free_job` set to `null`, a shortfall ends that path as blocked. A positive value supplies a recovery job instead of an ordinary job on the next period. It adds that much to retained stock before the same cap and bill. Repeat recovery only while short. No partial payment, extra debt or forced purchase. The override `--free-job 8` selects this policy.
- The tool merges equivalent states with integer weights. It stops above a million transitions. `first_purchase` is the unconditional share buying in that period. Cumulative purchased, blocked and still pending sum to one. `ever_short` counts each path at most once, even after recovery. Mean jobs and overflow use all initial paths through their stopping periods.
- Quantile periods use the entire starting cohort. A null p90 means fewer than 90% have purchased within the horizon. The final fractions are exact. Decimal views are approximate and extremely small probabilities can underflow. A cap below `required + price + reserve` proves impossibility for this order. Passing that check alone cannot prove reachability.

Check the [worked policies](../references/06-economy-design.md#compare-progress-across-periods) before applying results to a different game.

## Change the smallest shared value that works

When asked to change a combat table, read the project's formula and identify the actual source field first. If these rows are an exported matchup table, find out which matchups truly share one weapon value. Matching numbers do not prove a shared field. Preserve unrelated rows and supply an importable candidate when requested.

Run [combat_tune.py](../scripts/combat_tune.py) from game-design with the existing combat CSV schema. The following commands preview a local change and then a shared-value sensitivity check. Neither writes a file.

```sh
python scripts/combat_tune.py examples/combat.csv --row baseline --hits 4
python scripts/combat_tune.py examples/combat.csv --row baseline --hits 4 --share armored
```

For H health, A flat armor and n desired hits, raw damage must be at least `A + H/n`. For n greater than one it must be **strictly below** `A + H/(n−1)`. At exactly the upper endpoint the target already dies one hit earlier. The helper intersects this interval with positive multiples of `--step`, default 1, anchored at zero. It chooses the closest legal value to the current damage. Ties go to the lower one. A smaller change can be a nerf when the current fight ends too soon.

The fixture's baseline has 100 HP and 4 armor. For exactly four hits, the integer range is **29–37**. Damage 28 still needs five hits and 2.2 s. Damage 29 needs four and 1.7 s. Damage 38 would give three hits. A 24-armor target previously immune at 24 becomes killable in 20 hits at 29 if the weapon change is shared. Prefer a local encounter adjustment if armor is intended as a hard counter.

- Repeat `--share ID` only for confirmed links to the same starting damage. The report lists untouched IDs that happen to share the old value for review. It never silently edits them. Add `--protect ID` for any explicitly shared row that must keep its exact hit count or immunity. For the second command, appending `--protect armored` gives an empty intersection, exit 1 and no file. Explain the conflict. Change another lever only within scope.
- For an approved candidate append `--output proposed.csv` to the feasible command. The tool creates a new UTF-8 CSV in the **input schema**, preserving source field order, data-row order and unrelated cell values. Quoting, blank lines, byte order mark and line endings can be normalized. Existing files are protected. Run the forward combat calculator against the new file before importing. Recheck IDs and row counts, then compare actual game events around the breakpoint. Retain a rollback copy.
- The model requires the existing numeric bounds, a 16 MiB input or smaller and 1 to 10¹² requested hits. Exit 0 indicates a feasible calculation. The `written` flag indicates whether an output file was produced. Exit 1 means no solution on that grid under the requested protections. Exit 2 means invalid input or a file error. Use a different calculation for critical hits, hit-location multipliers, fractional carry or per-stage rounding.

## Check the time to a reward and the actual remaining pool

Use [reward_odds.py](../scripts/reward_odds.py) for two distinct free-play models. Both report exact fractions and rounded decimal strings. Compare any random route with a transparent, deterministic earned alternative.

```sh
python scripts/reward_odds.py guarantee 0.2 --guarantee-on 6 --per-session 2
python scripts/reward_odds.py guarantee 0.1 --guarantee-on 10 --per-session 2 --misses 8
python scripts/reward_odds.py pool --copies 50 --targets 10 --draws 5
python scripts/reward_odds.py pool --copies 50 --targets 10 --draws 5 --removed-targets 5
```

**Selected character.** With fixed 20% success on each of the first five free contracts and a certain target on the sixth, the expected effort is `1 + 0.8 + ... + 0.8^5 = 3.68928` contracts. At two contracts per visit, the chance of needing another visit is the probability of still missing after each complete pair. The mean is `1 + 0.8^2 + 0.8^4 = 2.0496` sessions. Half finish by attempt four, 90% by six. Session counts are neither calendar days nor observed player retention. With 10% and a guarantee on ten, a fresh start averages 6.513215599 attempts and 3.42800821 sessions. Restoring eight misses at a fresh session leaves at most two attempts and exactly one session in that model.

The guarantee must award the chosen target. Use 1–256 for its inclusive attempt, an existing miss count below it, and 1–10,000 available attempts per fresh session. A constant probability applies until success or the guarantee. The output gives remaining attempts and sessions, the probability of reaching the guarantee and the full session distribution from the stated starting point. Conditional rate changes, duplicate conversion or interrupted sessions need a different state model. Review [collection RPGs](../genres/25-collection-rpg.md) and [player protection](../../game-business/checklists/monetization-ethics.md).

**Shared shop.** One uniformly sampled hand of five distinct copies from 50 with ten desired gives **68.94%** for at least one. If a rival actually removes five targets, the pool has 45 total and five desired, giving **46.14%**. Replacing five targets with other copies while retaining 50 total instead gives **42.34%**. Track both inventories. Use `--removed-others` for held non-target copies and `--at-least 2` to ask for a pair. The complete distribution counts equal-probability hands by the number of targets. It supports up to one million copies and a hand of 1–200, no larger than the remaining supply. Check [auto battlers](../genres/26-auto-battler.md) before applying this to tier rolls, locked or returned offers and evolving inventories.

## Decision output

| Row and field | Before → proposed with units | Outcome before → after | Why this change | Neighbor or tail risk | Retest and rollback |
|---|---|---|---|---|---|
| baseline / damage, example | 24 → 29 per hit | 5 → 4 hits on 100 HP, 4 armor | Test a shorter duel | Other targets may skip a phase | Compare every armor tier, restore 24 if needed |

Run the [balance review](../checklists/balance-review.md). State which results were computed, which were observed in the build, and which require player evidence.

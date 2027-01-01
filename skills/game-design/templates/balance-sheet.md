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

## Decision output

| Row and field | Before → proposed with units | Outcome before → after | Why this change | Neighbor or tail risk | Retest and rollback |
|---|---|---|---|---|---|
| baseline / damage, example | 24 → 29 per hit | 5 → 4 hits on 100 HP, 4 armor | Test a shorter duel | Other targets may skip a phase | Compare every armor tier, restore 24 if needed |

Run the [balance review](../checklists/balance-review.md). State which results were computed, which were observed in the build, and which require player evidence.

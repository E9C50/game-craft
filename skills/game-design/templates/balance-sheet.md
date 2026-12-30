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

## Decision output

| Row and field | Before → proposed with units | Outcome before → after | Why this change | Neighbor or tail risk | Retest and rollback |
|---|---|---|---|---|---|
| baseline / damage, example | 24 → 29 per hit | 5 → 4 hits on 100 HP, 4 armor | Test a shorter duel | Other targets may skip a phase | Compare every armor tier, restore 24 if needed |

Run the [balance review](../checklists/balance-review.md). State which results were computed, which were observed in the build, and which require player evidence.

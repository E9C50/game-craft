# Idle and incremental games

The useful decision is how to allocate future production. Give the player a reason to inspect the system, make a change and leave comfortably. Deliver a production ledger, upgrade comparison, offline policy, reset preview and a test for long gaps.

## Price by a stated horizon

Start with one producer, one resource and one upgrade. Define tick order, whether production continues while a purchase is pending, cost rounding and whether rates compound. Show the current rate, marginal improvement, next milestone and what automation will do.

**Example.** A pump costs 120 and adds 3 units/s, so simple payback is 40 s after purchase. A valve costs 180 and increases the existing rate by 20%. At 10 units/s it adds 2 and needs 90 s. At 30 units/s it adds 6 and needs 30 s. The two paybacks tie at 22.5 units/s. For an actual decision, include time to afford, the horizon until reset and whether the multiplier also applies to future pumps. If a reset comes in 25 s, neither option necessarily repays in time.

For repeated upgrades with current price C and ratio r, the unrounded sum for k purchases is C(r^k−1)/(r−1) for r ≠ 1, or kC for r = 1. If each step rounds up, sum those rounded costs and verify the next purchase individually. A bulk purchase must match sequential purchases for equal rules. Check large displayed numbers, precision loss, zero production and a price advancing beyond the supported range.

## Define absence and reset

- Show what accrues while away, how long, when it stops and how the player can resume. At 12 units/s for a three-hour absence with a disclosed two-hour cap the credited amount is 86,400 before storage limits. Test a zero gap, clock changes, return at the cap, large gaps, interruption during claim and reloading after receipt. Record a settled interval once.
- A prestige reset trades present progress for a changed future. Preview exactly what remains, what is lost, the new options and estimated time back to the last decision. A multiplier that repeats the same waiting without changing a decision is weak renewal. Allow cancellation before committing and protect paid entitlements.
- Increase depth by unlocking automation policies, parallel goals or new production links. Retire routine clicking once the player has mastered the choice. Offer a compact explanation of what changed since the last visit and a clear way to stop again.

## Verify and choose a business model

Simulate frequent checks, a twice-daily player, a week away, an early reset, a hoarder and a non-paying path. Report time between decisions, time to recover after reset, stranded balances and when a single purchase dominates. Inspect frustration and return intentions directly. Longer absence can mean a successful idle design.

Premium supports a self-contained optimization puzzle with a satisfying end. F2P may support optional visual customization or genuinely optional extras. Avoid loss of earned progress for absence, forced ad chains, paid relief from deliberately inflated waits and impossible completion without purchases.

## Working references

Use [cost curves](../references/05-numbers-and-balance.md), [economy design](../references/06-economy-design.md) and [ethics](../../game-business/checklists/monetization-ethics.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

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

## Compare the next two decisions

Return to the pump and valve. Start with 180 currency, a base rate of 10 per second and no existing modifier. The pump costs 120 and leaves 60, with output of 13 per second. It takes 120/13, about 9.23 seconds, to afford the valve. The valve first leaves zero and produces 12 per second, taking ten seconds to afford the pump. If the multiplier applies to future pumps too, both routes reach `(10 + 3) × 1.2 = 15.6` per second after both purchases. Pump first reaches that state about 0.77 seconds earlier in continuous time. If the valve affects only devices present at purchase, the two final states differ. Specify the stacking rule in the preview.

Use a second starting balance below both prices. Starting at zero takes 12 seconds to reach the pump or 18 seconds to reach the valve at the unmodified rate. A comparison of post-purchase payback alone omits that six-second difference. For a timed order, compute the currency available at its actual deadline, subtracting purchases that have already occurred. The best long-run rate can lose a short challenge. Let the player inspect both outcomes.

### Prevent bulk and absence surprises

A first upgrade costs 10 and each later exact price multiplies by 1.15. If the shop rounds each unrounded term upward at checkout, four purchases cost 10 + 12 + 14 + 16 = 52. Rounding only the total of the exact geometric sequence gives 50 after rounding upward. Multiplying the previously rounded price creates yet another sequence. Choose one rule, then verify buy-one, buy-four and buy-maximum against the same starting balance. A displayed total of 50 must not commit a spend of 52.

If two hours of offline production at 12 units per second would generate 86,400, but only 30,000 storage remains, define whether production stops, overflow becomes another good or the remaining credit can be collected later. Show elapsed time, eligible time, actual quantity and the binding limit. Test an interrupted return at the exact cap and a second reopening. A delayed presentation should not duplicate the credit or erase it.

### Make the next cycle differ

A reset can introduce a configurable routing decision between two storage systems, preserve a chosen machine or open a different objective. Demonstrate the time to recover the last meaningful choice under the new rule. A loop that returns the same chores faster offers little durable learning. Compare voluntary resets, time to automation, return after a normal stop and time spent waiting with nothing to decide.

For premium, consider a finite optimization finale and an optional open workshop. For F2P ensure the calculated progression, truthful absence summary and ability to stop are usable without paid skips. If a player must collect every few minutes to avoid losing most output, reconsider capacity and the promised pace before offering extra storage.

## Working references

Use [cost curves](../references/05-numbers-and-balance.md), [economy design](../references/06-economy-design.md) and [ethics](../../game-business/checklists/monetization-ethics.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

# Balance review

Record the decision, input table version, target scenario and a known baseline before editing.

## Model integrity

- [ ] Preserve source data. Check units, percentages versus fractions, level indexing, integer rounding and whether cost is incremental or cumulative.
- [ ] Verify order of buffs, armor, caps, crits, recovery, cooldown and simultaneous effects against actual rules.
- [ ] Independently calculate a typical row, the row just below a threshold and the row exactly at it. Treat immunity, zero denominator and unreachable goals explicitly.
- [ ] Identify every linked change. An edit to a shared weapon can change earlier enemies, tutorials, rewards and multiplayer.

## Behavior under pressure

- [ ] Compare weak, expected and optimized builds. Check a short burst, long engagement, miss, interrupt, single target and group where relevant.
- [ ] Every intended niche has a reachable situation. A low pick rate may reflect poor discovery. Segment by opportunity and skill.
- [ ] Check ledger conservation, full inventory, one unit short, retry, duplicate grant, conversion loops and interrupted saves.
- [ ] Compare expected values with unlucky tails, guarantee boundaries and any missing deterministic path. Simulations state seed, policy and limitations.
- [ ] Include a low-income non-paying path. Review [monetization ethics](../../game-business/checklists/monetization-ethics.md) for changes that affect purchases.

## Comparability and value

Use the applicable rows only. Attach the failed example to a proposed change.

- [ ] Name the decision, the player group, the anchor object and its intended advantage.
- [ ] Use comparable vanilla objects. Check the fit on a separate object.
- [ ] Show unexplained residuals and intentional exceptions with a reason.
- [ ] Price scarce actions, slot, prerequisite and opportunity costs without double counting.
- [ ] Evaluate a locked loadout, a choice after information, and a costly switch where supported.
- [ ] Recompute compound upgrades for additive, multiplicative, capped and duplicate paths using the real rule.
- [ ] Compare usable benefit after overkill, wasted healing, range and target availability.
- [ ] Identify where each best response is legal, legible, affordable and executable.
- [ ] Verify payoff signs, mixtures, excluded strategies and simultaneous versus sequential timing.

## Time and uncertainty

- [ ] Include first contact, reload boundary, target change, cooldown and at least one simulated miss in the relevant timing traces.
- [ ] Check the hit before death, simultaneous kill, zero damage and phase changes.
- [ ] Compare power and challenge across tiers. Confirm the intended lesson survives the upgrade.
- [ ] Track incremental costs, totals, carry and whole encounters at different earning rates.
- [ ] Check the last possible reward source and use of the final unlock.
- [ ] Normalize eligible pools and define independent slots, replacement, duplicate and empty-pool handling.
- [ ] Verify the exact roll before, on and after a guarantee, including restore and counter resets.
- [ ] Check that the user-facing probability matches what can actually occur at this state.
- [ ] Show unresolved outcomes in the denominator. A missing percentile needs an explanation.

## Long-run effects and evidence

- [ ] Reconcile each currency by owner, stock, fee, overflow, expiration and transfers across the system boundary.
- [ ] Compare nominal affordability with the maximum reachable post-bill stock.
- [ ] Verify a recovery route without payment, assistance from a friend or an unavailable resource.
- [ ] Test a delayed feedback loop after a shock, an early lead and a long absence.
- [ ] Inspect market volume, quality, comparable basket and time to earn before diagnosing broad inflation.
- [ ] Preserve purchased value and explain any conversion or migration. Verify replay-safe settlement.
- [ ] Compare pick opportunities and outcomes across skill, mode, map, version, role and side. Record sample sizes.
- [ ] Separate match quality from ladder progress. Check queue and latency tails for uneven parties.
- [ ] Test predicted and observed score calibration. Account for draws, mirrored picks, disconnects and repeat players.
- [ ] Identify the observation that reverses the recommendation and a way to restore the original values.

- [ ] For [table revisions](../templates/balance-sheet.md#change-the-smallest-shared-value-that-works) reload the new CSV. Verify protected hit counts, immunity and unrelated cells. Compare whole visits and remaining inventory when auditing rewards.

## Return the change

List before → after, player consequence, downside, evidence, rollback and the build test that could disprove the recommendation. Link [reproducible inputs and formulas](../templates/balance-sheet.md). Clarify whether the result was calculated, simulated, played or observed with participants.

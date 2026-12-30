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

## Return the change

List before → after, player consequence, downside, evidence, rollback and the build test that could disprove the recommendation. Link [reproducible inputs and formulas](../templates/balance-sheet.md). Clarify whether the result was calculated, simulated, played or observed with participants.

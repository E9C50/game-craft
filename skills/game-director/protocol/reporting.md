# Report a result in the user's language

Lead with what changed for the player or what the user can use now. Link the deliverable and state how to inspect it. Keep large tables and technical details in the actual files.

- **Result** — what was made or recommended, the strongest reason and the player consequence.
- **Evidence** — which checks ran, what they showed, and what remains unverified. Separate observed behavior, a calculated example and a prediction.
- **Decisions** — assumptions made for the user, their trade-offs and any choice that is still expensive to reverse.
- **Next decision** — include it only if useful. Give a recommendation and why. For longer efforts use the [status template](../templates/status-report.md).

Example for a tuning request

> The test weapon now needs four hits instead of five against the armored guard. In the supplied combat model that shortens the fight from 2.2 to 1.7 seconds. I changed the weapon because the goal covered the whole weapon tier. I verified the table and the neighboring armor values. The animation timing and player response still need a build test.

Avoid unmeasurable claims like “40% easier.” Specify the actual variable, its unit, the baseline and the remaining uncertainty.

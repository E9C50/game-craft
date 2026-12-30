# Feature brief · [feature] · [revision]

**Player outcome** — [who can do what, why it matters, what currently goes wrong]. **Owner** — [one decision maker]. **Build** — [baseline].

## Smallest complete experience

[Entry condition] → [decision] → [feedback] → [new state] → [exit or retry]. List exclusions and the behavior that must stay unchanged. Compare the proposed fix against the cheapest alternative.

| Current state | Event and guard | Change in data with units | Feedback | Next state | Failure or cancellation |
|---|---|---|---|---|---|
| | | | | | |

List priority when events coincide. State which clock or subsystem owns the result, how to restore it after interruption, and the source of tuning values.

## Integration

| Area | Input or dependency | Output and owner | Evidence of acceptance |
|---|---|---|---|
| Design and implementation | | | |
| Presentation and accessibility | | | |
| Progress, save and analytics if needed | | | |
| Commercial, localization and support if affected | | | |

## Decision and verification

- Given [setup], when [action], then [observable result]. Repeat for invalid input, interrupted play and previous behavior.
- Measure [primary signal] against [baseline] while protecting [adverse signal]. If evidence is inconclusive, [next discriminating test].
- Estimate [remaining effort range, bottleneck, calendar wait]. Cut [variant] first. Revert via [safe path preserving player state].
- Record only unresolved choices that materially change scope. Link the [decision log](decision-log.md).

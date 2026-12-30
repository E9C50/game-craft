# From a reference brief to a playable slice

Use this sheet for an implementation that depends on a design decision or an external input. Read the actual request for sequence and scope. If the reference is optional or already supplied, keep moving. If a user wants to create the reference before development, deliver the brief and prompts and identify what to send back. Keep the dependent build on hold until it arrives or the user changes the instruction.

## Agree on one trace

Write a short path from first control to a meaningful ending, one failure and recovery, an optional detour and the state saved at exit. Include the smallest action that expresses the game's distinctive idea. Name the first cut if capacity runs short. Keep mechanics, art and measurement IDs consistent so each claim can be inspected in one place.

| Decision | Artifact to keep | Check before calling it done |
|---|---|---|
| Route and recovery | Named entry, gates, grants, checkpoint rules, optional rooms and goal | For permanent unlocks run the [route audit](../../game-design/genres/23-metroidvania.md). Try each return, a death and a cold load in the actual build. |
| Combat | Move data, authoritative tick rate, threat cue, contact, payoff and interruption | Run the [motion audit](../../game-art/references/details/code-pixel-motion.md). Trace a hit, miss, late defense, interrupted attack, tie and two simultaneous targets at gameplay speed. |
| Visual direction | Gameplay anchor, proportion sheet, environment rhythm, effects grammar, allowed sources | Compare key poses and a crowded frame at native scale. For code-only production inspect the dependencies, disable network and remove access to the concepts during the clean build test. |
| Retention | A completed ending with a fair exit, a meaningful optional return and one rival explanation | Use [observation windows](../../game-business/templates/demo-observation.md). Show opportunities, voluntary decisions, faults and missing observations separately. |
| Distribution | Requested platform, reproducible start, save location, input and recovery help | Start from the delivered copy in a clean profile, test focus loss, resize, restart and exit. Verify persistence on the actual delivery scheme or document its limits. |

## Respect the reference boundary

Make each [prompt](../../game-art/templates/image-gen-prompt-guide.md) self-contained or clearly identify the single anchor it needs. Ask for stable camera, scale, functional silhouette, scene lighting, gestures and visible support. Prefer a few legible sheets over an atlas of tiny panels. Give a fallback when only one reference can be made. Keep the prompt language and file labels easy for the user to reuse. Do not invoke an image service when the requested handoff is text only.

When the reference arrives, extract specific invariants at native scale. Record what to keep, simplify or reject, with practical reasons. A readable travel corridor takes priority over decorative clutter. Keep reference-only material outside the runtime and the plugin repository. Use the user's requested source method for all shipped art. If development is already authorized and the needed inputs are here, start with one representative scene and a real action before extending the route.

## Keep evidence proportional

- A passing graph proves the modeled room and flag relations. It cannot establish that a jump is feasible. Compare actual exits, saved flags and spawn coordinates with the graph and test every gate with and without its prerequisite.
- A valid timing sheet gives the intended contact window. Confirm animation, damage, recovery and controls with a frame trace. Log input edges once, evaluate state by fixed ticks, emit contact once per action and target, and render without advancing combat. Clear held inputs on focus loss and return through a deliberate resume.
- A completed route driven by a test proves reachability under those inputs. A voluntary return needs an unprompted player opportunity. Keep automated traces, synthetic data and observations in separate reports.
- For an existing project follow its build and save conventions. For an unfamiliar engine use the [official documentation procedure](../engine/engine-protocol.md). Preserve working saves and make changes reversible during testing.

Report the actual playable path or current design deliverable, how to inspect it, assumptions, failed or unobserved checks and any remaining input. A request to publish a plugin update does not establish a destination for a separate game or private reference images.

# UI art that survives real play

Design for the decision a player is making at that moment. Return a hierarchy, layout constraints, component states, input behavior and an acceptance matrix. For a requested working screen, implement and exercise the actual flow when possible. A static mockup establishes appearance only.

## Choose what belongs on screen

| Question | Likely home | Reason to change it |
|---|---|---|
| Can I survive the next hit? | Persistent, stable HUD element close enough for a glance | An in-world display may become occluded or too small |
| What can I do here? | Context cue anchored near the action with a screen-edge fallback | Several prompts overlap or the nearest target changes unpredictably |
| What did I earn? | Brief confirmation plus accessible history | A transient message is the only proof of a purchase or quest change |
| Which tool should I equip? | Paused or protected comparison surface with differences aligned | Information is spread across multiple screens or hidden behind hover |
| What will this purchase do? | Explicit item, amount, price, eligibility and confirmation in one flow | A currency icon hides full cost or cancel is visually suppressed |

For every persistent element, document the action it changes and the cost of missing it. If it rarely matters, consider showing it on demand. If it is critical, give it a stable place, a consistent name and a redundant channel. A clean screen can still be unusable when necessary status is hidden.

## From hierarchy to layout

1. Write the reading order as ordinary sentences. For example, “Which item is equipped? What changes if I swap? Can I apply the change? How do I cancel?” Start with labeled blocks before designing ornamental frames.
2. Group by purpose and proximity. Align labels consistently and align comparable numbers by unit or decimal place. Make price, quantity and scope adjacent. Keep irreversible actions visually distinct from repeated navigation.
3. Define an anchor, minimum size, wrapping or scrolling rule and priority for every region. Reserve space for subtitles, platform insets, touch occlusion and the action itself. Treat ultrawide, split screen, portrait, keyboard visibility and scaled UI as distinct cases where supported.
4. Use a small type hierarchy with readable numerals, distinct ambiguous characters, robust weights and fallback fonts. Measure actual glyph bounds at the intended viewing distance. A nominal font size does not predict the height of every script. Avoid baking translatable text into artwork.
5. Define the smallest icon at final size in one color first. Use a consistent silhouette, interior opening, stroke and baseline. Add labels for unfamiliar actions, irreversible choices, status and prices. Check icons as a family: a bag, a locked bag and a full bag need more than hue changes.
6. Add decorative material and motion last. Preserve quiet space around text. Avoid layouts that shift under the pointer as values change. Tie direction of motion to navigation and provide a reduced-motion state with equivalent information.

### Contrast and legibility

For an SDR sRGB pair, convert each normalized color channel c to linear light using c/12.92 when c ≤ 0.04045, otherwise ((c+0.055)/1.055)^2.4. Relative luminance is 0.2126 R + 0.7152 G + 0.0722 B using these linear values. Contrast ratio is (lighter luminance + 0.05)/(darker luminance + 0.05). Test the **composited background at the text**, including moving scenery, gradients and changing overlays. A translucent panel over a night scene may fail in daylight.

For web text, [W3C's WCAG contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) describes 4.5:1 for ordinary text and 3:1 for qualifying large text with defined exceptions. Use those as an initial engineering screen for an SDR game UI if appropriate. Never round a failing ratio up. Verify the applicable platform guidance and the actual play context separately. Check thin strokes, display scaling, viewing distance, backgrounds and HDR rendering on target devices. Offer a more opaque plate, outline, scalable type and contrast choices where appropriate.

## Define the state family before painting variants

| State | Visual and semantic contract | Input and recovery |
|---|---|---|
| Rest | Recognizable action, label and current value | A control can be located before hover |
| Focus and hover | Visible focus shape survives the world behind it. Hover is supplementary | Digital navigation scrolls focus into view. Pointer entry cannot trigger activation |
| Selected or equipped | Persistent icon and words distinct from focus | Move focus elsewhere and verify the selection remains legible |
| Pressed or pending | Show intent, progress and whether cancel is safe | Suppress duplicate activation while preserving a way back or an explicit wait state |
| Unavailable | Reason and path to availability remain accessible | Support discovery of the reason without requiring a pointer |
| Error or offline | Explain what failed, whether the change applied and what can be tried next | Preserve the selection, reconcile a pending transaction before offering a repeat |
| Completed | State the new result and any consequence | Restore focus to a sensible control, provide undo for reversible actions |

Build a focus graph. Name where focus starts, where each direction moves, which layer handles Back, where focus returns after a dialog and what happens when a selected item disappears. Ensure keyboard, controller and touch can complete and exit the supported flow independently. Keep binding prompts synchronized with remapping. A focus outline, a selected check and a disabled treatment must be distinguishable together. For assistive output expose label, role, state, value and reading order where supported.

## Worked example · replacing a repair tool

At 1280 × 720 output the illustrative layout uses 48 px outer margins, a 24 px gap, a 440 px item list and a 720 px detail region. The widths sum to 1280. A 72 px bottom action area is reserved separately from the list. If the panel no longer fits when text scales, switch to a single-column list and detail flow. Do not shrink the text to keep two columns.

The selected row reads “Copper crank · equipped.” The focus ring can move to “Long handle,” showing “Reach 2.0 → 2.5 m” and “Reset 0.4 → 0.7 s.” Plus signs alone would imply that a longer reset is better. The detail view adds “Reaches farther, recovers more slowly.” Apply and Back are both visible. On cancel, the original row and scroll position return. If the last item is lost during an update, choose the nearest surviving item and announce the change without applying it.

## Acceptance matrix

- [ ] Run first launch → access settings → main task → cancel → return with each supported input. Test an unplugged controller and a changed binding.
- [ ] Use minimum viewport, maximum supported text size, long localized names, non-Latin glyphs, right-to-left navigation where supported and extreme values. Check mixed numerals and units.
- [ ] Run brightness extremes and a crowded moving scene. Test mute, no hue, reduced motion, alternate contrast and captions alongside the HUD.
- [ ] Test empty, one item, many items, unavailable, slow network, failure, recovery, repeated confirmation and return from a modal. Check scrolling, clipped focus and vanishing targets.
- [ ] Verify only intended purchases can proceed. Use the [ethics review](../../game-business/checklists/monetization-ethics.md). Pair the visual pass with [onboarding and UX](../../game-design/references/10-onboarding-and-ux.md), [readability](04-gameplay-readability.md) and the [art checklist](../checklists/art-review.md).

## Sources

Norman, *The Design of Everyday Things*, revised edition, chs. 1–2, 4–5 on signifiers, mapping, feedback, constraints and errors. Hodent, *The Gamer's Brain*, chs. 11–12 on usability and engagement. Block, *The Visual Story*, chs. 4–6 on shape, tone and color. Non-book sources include the linked W3C criterion and [relative luminance definition](https://www.w3.org/TR/WCAG22/#dfn-relative-luminance). Check current platform requirements before reporting compliance. Layout values are examples.

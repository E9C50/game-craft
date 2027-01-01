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

## Make a HUD agreement before drawing panels

Watch one minute of representative play with all interface layers available. Mark each fact the player needs, the decision it changes, the earliest useful moment, the latest useful moment and what the player is already watching. A proximity indicator can live near a tool. A permanent objective log in the same position can cover the interaction it describes. Keep different priority levels separate so a low-value collection notice cannot displace an imminent danger cue.

| Information | Location and persistence | Update rule | Crowded fallback |
|---|---|---|---|
| Immediate danger | Near the threatened edge or actual contact region until the threat resolves | Update position and time coherently with the hazard | Preserve direction and timing. Suppress decorative notices |
| Held tool | Near a stable peripheral anchor with a brief confirmation beside the actor | Change on committed equip, show pending separately | Keep identity and availability with a compact label |
| Recovery | Near the action control while another use is relevant | Follow the rule clock, including pause and cancellation | A distinct ready shape plus optional text or sound |
| Objective | Stable location at a decision, recoverable from the log | Update after a confirmed state change | Condense to the next meaningful verb without hiding the full record |
| Transient reward | Outside the action and subtitle regions | Combine repeated low-priority awards with a readable total | Queue or summarize without losing the record |
| Dialogue | Player-configurable safe region associated with the speaker where feasible | Follow speech or pacing controls and respect reading time | Reflow, preserve context and avoid hiding play-critical information |

Inspect an overlay stack with danger, dialogue, tool recovery, a party invitation and an item gained simultaneously. Specify priority, how long each can be deferred, whether it can be replayed and where it goes if displaced. Use separate channels for world-attached and screen-fixed marks. A marker behind a wall should respect the game's information rules. A player should not gain hidden tactical knowledge simply by enabling large text or changing a display option.

### Allocate space with a worked collapse rule

For the repair-tool layout above, suppose 440 px for the list and 720 px for details are tested minimum widths at the base type size. At 1280 px the usable horizontal span after 48 px margins on both sides is 1184 px. After the gap, 1160 px remain for content. There is no spare width. A designer cannot reserve a new 100 px vertical party rail without reflowing something.

If the two content minima grow by 25% after actual text measurement, the new widths become 550 and 900 px. With the same gap and margins, the horizontal requirement becomes 1570 px. A 1440 px viewport would be 130 px short. Switch to a list and a detail page, or stack a summary with an expandable comparison. Keep the selected row, scroll position and focus as the layout changes. Recompute height with wrapped text, action area, device insets and an on-screen keyboard. A layout that fits the width can still hide Apply below the fold.

Never assume font scaling means every region scales linearly. Measure the actual localized labels, glyph extents, padding and shapes at each supported setting. Reserve a maximum practical width for changing amounts, including signs, decimals, currency position, grouping and localized digits. When a number grows from 999 to 1,000, the adjacent purchase action must not slide under a resting pointer.

## Build an icon family with testable meanings

Start with actions and states that players actually confuse. Draw a repair kit, a kit needing material, a temporarily unusable kit, an empty slot and a locked slot. Use a consistent outer silhouette for the family and a controlled secondary position for a status badge. If the badge is the only place showing a consequential difference, provide an explicit label in the focused or expanded state and an appropriate accessible name.

1. **Choose optical bounds.** In an illustrative 24 × 24 source cell, place the main shape inside a 20 × 20 working area with two units around it. A circle can need a slightly different visual extent from a square. Compare apparent weight and baseline by eye in a row, then check actual clipping.
2. **Preserve the hole.** A three-unit opening at that source size projects to 1.5 output pixels when the cell is displayed at 12 px. It may close after filtering. Redraw the smallest variant with a larger gap or fewer interior marks. Test a white cutout on dark and the inverse, at rest and under scaling.
3. **Coordinate stroke and fill.** Use a consistent stroke family, corner behavior, perspective, cut direction and fill balance. Align straight edges to the final raster where appropriate. Test thin diagonal strokes separately. Color can reinforce status. A lock shape, missing-segment shape and check remain distinguishable without it.
4. **Deliver states together.** Show default, hover, keyboard or controller focus, pressed, pending, selected, equipped, unavailable and failed. The same icon may be focused and equipped simultaneously. A disabled control can still have an accessible explanation. Use consistent badge ordering and a clear maximum before switching to a text list.
5. **Test comprehension both ways.** Present the control in context and ask what activating it would do. Then give a goal and ask which control the player would choose. Record reversals, near-misses and confusion with neighboring icons. Players may recognize a wrench and still misunderstand whether it repairs, equips or opens details.

Separate visible glyph size from interaction target. A small symbol can sit in a generous hit region. Verify that neighboring targets do not overlap and gestures have cancellation behavior. Test the bottom corners under a thumb, the first row after a scroll, a controller with rapid repeat and a mouse release outside the pressed region. Check current target-platform guidance for physical reach and minimum sizes before specifying a product requirement.

## Establish a type and localization specimen

Define roles for page heading, section, control, body, caption, number and urgent notice. Give each an actual font file and fallback chain, rights status, weight, measured line metrics, intended viewing distance, maximum lines, overflow rule and baseline alignment. Compare text at the smallest supported screen and the farthest intended viewing position. A type choice that works in a desktop capture can fail in a living room.

| Specimen | What to inspect | Typical remedy |
|---|---|---|
| Dense inventory with narrow numerals | Ambiguous digits, decimals, plus and minus, changing widths | Tabular digits where supported, aligned units, reserve space |
| Long translated verbs | Truncation removes the difference between two actions | Use a wider layout or shorter reviewed wording with the full meaning available |
| CJK and mixed Latin names | Fallback glyph coverage, punctuation, baseline, line breaks and atlas updates | Pair compatible fonts, use language-aware breaking and test the real text path |
| Arabic or other right-to-left interface | Shaping, bidirectional names and numbers, reading order and mirrored navigation | Use a suitable shaping and layout system, verify with a fluent reviewer |
| Diacritics and combining sequences | Clipped marks, broken selection and mid-character truncation | Measure complete shaped runs and truncate at a valid text boundary |
| Captions with speaker and sound information | Meaning, speaker change, background contrast, duration and interference with play | Provide a stable plate, appropriate size controls and alternative placement |

Preserve full sentences for translation and mark variable meanings, plural rules and maximum practical space. A translated sentence can put the object before the quantity. Avoid baking that order into separate visual widgets unless the format itself expresses the relationship. Pseudo-localization with expanded strings and unusual glyphs can reveal clipping early. It cannot verify meaning, cultural usage, shaping in the real language or a natural reading rhythm.

### A focus graph for the repair tool

Write the graph as actions a tester can follow. On entry, focus the currently equipped item or a documented fallback. Vertical input moves among eligible rows and scrolls the focused item into view. Select opens detail without committing the swap. A visible summary states the consequences. Back returns to the originating row. Apply commits once. If the result is pending, show the pending state and prevent a second commit. On success, preserve an understandable focus destination. On failure, retain the comparison and explain whether a retry is safe.

Now perturb the graph. Remove the focused item while details are open, switch input devices during the dialog, make the last surviving item unavailable, increase text size, lose connection and resume after the result arrived elsewhere. Trace where focus goes, which action is now default and what the player is told. A modal must not leave background actions reachable or steal focus from a confirmation because a timer updated. A vanishing target must never convert the next ordinary press into an unintended transaction.

### Verify final output and operational cost

Inspect contrast at the actual contact between text and its moving backdrop. A neutral plate often solves more cases than an elaborate shadow. Compare focus outline, selected marker and text independently. Sample dark, bright, patterned and transition backgrounds. Use a reduced-effects setting and verify that an animated progress ring still communicates remaining state when stopped. Keep critical text stable through camera shake, lens blur and post-processing unless deliberately integrated and still usable.

Check rendering and logic costs separately. A changing timer can cause a larger layout to rebuild, an unbounded log can create thousands of hidden controls, and a new localization can force additional font-atlas updates. Compare a cold menu open, a warm reopen, a long list scroll and a mass reward event. Verify cached icons, dynamic text, focus restoration and missing glyph behavior on the lowest device. Do not optimize away the labels or state changes needed for independent navigation.

For a UI handoff, include a state grid, interaction and reading order, safe-area layout, text roles and actual localization specimens, icon variants, focus transitions, error recovery and a short recording of the supported input methods where available. Compare with [text display](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101), [contrast](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102) and [navigation](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112) guidance for an example platform. Confirm the applicable rules for the actual target. A checklist alone cannot establish usability or certification.

## Sources

Norman, *The Design of Everyday Things*, revised edition, chs. 1–2, 4–5 on signifiers, mapping, feedback, constraints and errors. Hodent, *The Gamer's Brain*, chs. 11–12 on usability and engagement. Block, *The Visual Story*, chs. 4–6 on shape, tone and color. Non-book sources include the linked W3C criterion and [relative luminance definition](https://www.w3.org/TR/WCAG22/#dfn-relative-luminance). Check current platform requirements before reporting compliance. Layout values are examples.

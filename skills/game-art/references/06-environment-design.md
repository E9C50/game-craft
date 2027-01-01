# Environment design for play, place and production

Turn a setting into a route people can understand and a kit the team can actually build. Deliver an [environment brief](../templates/environment-brief.md) with a blockout plan, gameplay clearances, landmarks, kit inventory, lighting states and a repeatable review path. If the user requests a scene and tools are available, build the representative area and verify it from the gameplay camera.

## Make the fiction do work

Start with three cause-and-effect chains. Where does water, energy, food or material come from? Who maintains the place and how do they move? What changed most recently? Choose one trace of each cause that affects a player's route or decision. A cliff settlement might use roof gutters to feed cisterns, a freight hoist to connect tiers and fresh flood marks to indicate which lower paths become unsafe. Repeated details should belong to that logic.

Reference by **problem**. Study how a hinge carries a load, how a wet floor reflects a window, how daylight reaches a narrow alley, or how a crowded market handles deliveries. Combine observations into original structures. Record rights for any images or assets intended for distribution. Use a model, floor plan, section or simple prop to verify an invented mechanism before polishing a view.

## Work from circulation to a single playable cell

1. **Define the verbs and metrics.** Obtain the actual avatar width and height, turning radius, stopping distance, climb and jump ranges, camera collision volume, targeting distance, minimum interaction range and supported input. Mark uncertain values as provisional. A jump's maximum in a perfect run is a poor default for a required gap.
2. **Map the topology.** Draw nodes for arrival, orientation, encounter, recovery, reward and return. Label each edge with time, cost, prerequisites, one-way status and a route back. Mark where a person can miss a clue and still recover. Use a section view for multi-floor spaces.
3. **Make a blank blockout.** Use primitives at world scale. Run entry, shortest route, deliberate wrong turn, retreat and checkpoint reload. Test the camera alongside the player's collision shape. Measure time to notice a landmark, time travelling after the choice and length of repeated travel after a failure.
4. **Assign landmarks at three scales.** A skyline shape helps orient across the district, a unique junction cue confirms the current choice, and a close detail confirms interaction. Each needs a distinctive silhouette or relationship. Repeating the same special tower everywhere destroys its navigational value.
5. **Compose the approach and return.** Test a narrow entrance against an opening, a glimpse before access, a path seen from above before crossing it, or an occluded destination reappearing after a turn. Keep a useful alternative for freely moving cameras. See [composition](02-composition-and-eye-flow.md).
6. **Replace one difficult cell with final art.** Use the most demanding corner, with collision, lighting, occlusion, effects and UI present. Re-run the blockout path and measure cost. Decide what can become a kit and what must remain unique.

### Example · a flooded instrument workshop

**Promise.** Read a machine's history to restart a lift. An upper pipe organ is the global landmark. Brass drainage arrows distinguish working conduit from decorative pipe. A worn handwheel identifies the local control. The newly drained shaft reveals a shortcut to the arrival landing.

```text
Entry overlook → split stair → workshop floor → wheel → lift
                      |                ↑               |
                      └─ quiet gallery ┘               |
Entry landing ←──────────── drained return hatch ──────┘
```

| Beat | Visual evidence | Interaction and recovery | Stress case |
|---|---|---|---|
| Overlook | Open upper pipes and a broken waterline | See both stair arms before the choice | Low ceiling or wide crop hides the pipes |
| Stair | Warm handrail and a gap framing the wheel | Upper gallery avoids the moving belt | Player reverses, sees an equally bright false route |
| Workshop | Worn path stops at a deep pool | A gauge and wet marks show the lower route is closed | Reflection looks like a second floor |
| Wheel | Clear silhouette and visible connection to the drain | Turning the wheel lowers water and holds state through reload | Camera looks away during the change |
| Lift and return | Lift shadow rises, hatch frame becomes reachable | Return route avoids replaying the belt | Restoring the save leaves a closed hatch with no wheel |

Give the change persistent evidence, such as an exposed rust band and a rerouted flow. A short shot of water falling cannot be the only proof. The repeated route should still work after a player returns hours later.

## Build a kit without making a maze of identical rooms

Pick a base grid from movement and construction. A **hypothetical** 1 m grid might use walls 2 m and 4 m long, a 1 m corner filler, a 2 m opening module, and a half-step trim set. These are assembly dimensions. Measure the actual clear opening after trim and collision. A 2 m nominal module with 0.20 m jambs on each side leaves 1.60 m. If two characters of 0.70 m width need 0.15 m clearance on each outside edge, they need at least 1.70 m even before a center gap. Widen the module or make the passage intentionally single-file.

| Asset family | Lock early | Vary economically | Verify |
|---|---|---|---|
| Structural | Unit, pivot, snap increment, floor datum, inner/outer corner, collision | Span, opening, height and planned damage | Close a complete loop without a gap or overlapping surfaces |
| Surface | Texture scale, material response, seam location | Wear near use, waterline, decals and trim | Lighting discontinuities, repeated stains and shimmer |
| Navigation | Door shape, traversable edge, climb marks and interactive signal | Local materials within the grammar | Inert scenery never uses the same actionable signal |
| Hero landmark | Silhouette, approach views and purpose | A few unique focal pieces | Visible when needed without overwhelming combat |
| Dressing | Clear path volume, contact and density zones | Cluster by activity and history | No invisible collision, false pickup, aiming interference or blocked subtitle |

Test a straight run, a convex and concave corner, a T-junction, a height change, a mirrored connection and the transition between lit regions. Give modular pieces stable names, pivots, collision and source/runtime pairs. Handle negative scale, flipped normals and tangent conventions in the approved pipeline. Profile actual batches and visibility. A shared material alone never guarantees a single draw.

## History through changed states

For each narrative detail write fact → visible evidence → alternate interpretation → gameplay consequence. Scattered tools may mean a hurried evacuation or simply a messy artist. An unfinished repair, an open safety valve and water pouring from that valve together support a stronger inference. Let the curious player inspect the story. Keep a required navigation clue readable without optional lore or culturally specific assumptions.

## Review route

- [ ] Play as a first-time visitor, an experienced runner and someone lost on the way back. Recheck arrival after loading at each changed world state.
- [ ] Test minimum clearance, maximum traversal, edge collision, camera recovery and all valid sequence breaks. Distinguish the artist's visible surface from the collision surface.
- [ ] At real screen size, compare the blockout with the finished cell in grayscale, motion, alternate lighting and the heaviest encounter. Check audio landmarks with an alternate visual cue.
- [ ] Capture memory, frame time, streaming transition, overdraw and visible seams on the intended device. Document the first elements that can be cut while preserving the route.
- [ ] Link the [level beat chart](../../game-design/templates/level-beat-chart.md), [asset spec](../templates/asset-spec-sheet.md), [lighting](10-lighting-and-mood.md) and [art review](../checklists/art-review.md).

## Invent the workshop from its daily operation

Choose an everyday process, then break one part of it. The flooded workshop once repaired instruments driven by air from a wheel-powered pump. A raised service gallery let workers reach the pipes while the floor was busy. A new flood has stopped the belt and blocked an older return hatch. The player can infer where stored energy, maintenance access and water travel by following physical connections. This exercise supplies a logic for the fictional space without requiring an exposition panel.

### A practical research board

Organize reference by function. Find evidence for the dimensions of hand-operated controls, how a belt clears a doorway, where a repairer would stand, how long pipes might be supported, how water leaves a wall, and how visitors distinguish a public path from a maintenance route. Record the relevant observation, where it can be used and where the invention deliberately differs. Use original or appropriately authorized material. A reference for weathering is not automatically a licensed texture.

Draw the section before dressing the plan. Show the water at high and low states, the wheel axis, accessible landings, the lowest reachable rung, the belt path, the return hatch and the organ pipes in the far silhouette. Trace the pump inlet and outlet until each has a destination. A door opening into the descending lift, a pipe disappearing into a walkable stair and a rail cutting across the control's sweep are cheap to fix here. A steep staircase can be visually plausible yet impossible for the intended camera to follow.

| System | Evidence of former use | Evidence of the failure | Evidence after intervention |
|---|---|---|---|
| Water | Drain grates, sloping grooves and a gauge | Floating debris, tide line and a silent outlet | Exposed wet edge, moving outlet and a stable new gauge |
| Power | Axle bearings, aligned belt and maintenance access | Slack line and interrupted motion | Moving belt or a visible alternate power path where chosen |
| Craft | Sorting trays, drying racks and labeled stations | Materials moved above the water | A repaired workbench becomes reachable |
| Movement | Worn stair, rail gaps and crate ramp | Lower hatch and floor inaccessible | Shortcut and lift remain accessible on return |
| Community | Visitor barrier, service entrance and improvised resting place | A trail of hurried relocation | A visible route opens back toward the inhabited landing |

Pick two traces visible from the main route and one optional discovery. Giving every prop an equally dramatic backstory can destroy the hierarchy. Let the organ pipes establish location, the belt explain immediate danger and a rescued instrument suggest who worked there. The person in a hurry should still understand how to operate the wheel.

## Take a graybox through five passes

**Pass 1, travel.** Use large solids, a player proxy, actual movement ranges and collision, a reversible spawn and a measurable path. Mark floor changes, slopes, required stops and bypasses. Record shortest path, intended first-use path and return after activation. Measure time in motion and time looking separately. A long search and a slow traversal may need entirely different edits.

For example, assume a 36 m main walk at 4 m/s, a 6 m climb at 1.5 m/s and an interaction with a 2 s required hold. Ignoring acceleration and decisions, a traversal takes 9 + 4 + 2 = 15 s. A 20 m return shortcut at the same walking speed takes 5 s before any reveal or interaction. The ten-second difference describes a geometric opportunity. Real players may stop to inspect the new room. Test whether the shortcut is seen and chosen before reporting saved time.

**Pass 2, information.** Place a single large landmark and one local marker at each decision. Draw rays from a standing viewpoint, a low or seated viewpoint if supported, and the allowed camera extremes. Identify where the player first sees the control, where they lose it and which stable feature carries orientation across the gap. Stand at the exit looking backward. The landmark's least attractive side may be the only view after a failed attempt.

**Pass 3, action.** Fit the largest required motion rather than only the resting body. Include a door swing, a crouch, a carried object, two approaching actors, a tool arc, interaction reach, turn in place, impact and recovery. Separate clearance for the controller, motion, camera and companions. A player who fits through the opening might still lose the target because the camera retracts into the back of their head. Check collision against visible trim after art replacement.

**Pass 4, state.** Build high-water and drained versions using the same camera and entry. Change physical access, surface appearance and environmental feedback together. Test operating the wheel twice, interruption during the transition, leaving before the water settles, saving during the operation and entering from the shortcut. The lift and route should agree with the persisted rule. Use [level design](../../game-design/references/08-level-design.md) to resolve any new dependency or accidental bypass.

**Pass 5, cost and repetition.** Replace a single representative cell with final materials, lights, effects, collision, sound and the target detail ladder. Include a doorway, exterior view, wet floor and one moving mechanism. Build a second cell from the kit. Record their differences, time and rework. A single polished cell can hide a need for unique geometry on every wall. A second cell exposes whether the kit is useful.

### Make the route readable without an arrow

Use the organ's vertical bundle from outside, the distinctive grouping of pipe mouths indoors and the reflected silhouette in a drained pool. These are three views of a consistent landmark. Avoid placing identical landmark copies around unrelated junctions. In intermediate rooms let the changing angle of the same object confirm movement. A consistent maintenance stripe and a working gauge can provide local confidence when the global form is occluded.

A branching point deserves three beats. Before it, the player can perceive at least one difference between options. At it, both entrances are visible from a recoverable position. After it, a confirming feature shows what kind of route was selected. If a wrong turn is allowed, provide an economical correction or a compensating discovery. If two arms merge immediately, show why choosing an arm matters, such as a quieter approach or an early view of the mechanism.

## Specify a kit that can survive revision

A test kit needs joint conventions in addition to dimensions. Mark unit scale, forward and up directions, insertion point, grid pitch, connection sockets, permitted rotations, interior and exterior faces, layer ownership, material slots, UV density, trim width, expected collider, shadow state, detail transition and who owns the interface. A kit that only connects in the artist's original orientation is not ready.

| Piece | Connection agreement | Try to break it | Economical variation |
|---|---|---|---|
| Straight wall | Start and end pivots on the structural grid, defined interior offset | Join 2 m + 2 m against a 4 m return and rotate the corner | Swappable infill, staining with a clear cause |
| Inner and outer corner | Explicit thickness and finish ownership | Mirror the direction and inspect normals, trim and collision | Corner supports, maintenance tags |
| Door frame | Declared clear rectangle, approach and swing envelope | Enter diagonally with the largest carried prop | Change header or door fill while retaining access grammar |
| Stair and landing | Matched rise, run, headroom and connection to rail ends | Connect a half landing and reverse direction with camera collision | Vary balusters above the protected sight gap |
| Pipe and cable | Socket direction, bend clearance, slope and material class | Turn through a wall, a ceiling and a streaming boundary | Valves and repairs tied to use |
| Interactive wheel | Ground origin, axis, hand markers, occupied sector and stable state | Reload at both ends of travel and swap a left-handed approach | Replace housing around unchanged contact anchors |

Test a closed rectangular loop and a deliberately awkward junction. Use four 4 m sides and substitute two 2 m sections on one side. If each short section carries an extra 0.02 m lip beyond the intended joint and the long section does not, a naive assembly gains 0.04 m on one side. Correct the socket rule or the lip overlap rather than moving the last corner by eye. Then inspect light leaks, mip seams, normal discontinuity, collision shelves and displaced navigation. A closed loop can be dimensionally correct and still show dark seams in a baked lightmap.

### Distinguish landmarks from variation

Create three levels of uniqueness. Skyline and major route decisions get a memorable silhouette. Repeated rooms receive differences in function, proportion, lighting or occupancy. Near inspection gets signs of use. Reserve unique texture memory for a clue or close-up that survives the expected distance. Shared trim, vertex variation, decals and instanced pieces are options with their own costs. A different material instance per plank can undo the benefit of a modular kit. Verify draw submission, visibility, overdraw, memory and streaming in a representative build.

Protect a quiet area for the player and interface. A wall behind the wheel can retain structural logic while losing small high-contrast pipes. Simplify reflections near the floor marker before brightening the marker. Make the working conduit traceable by width and routing when color is absent. A collectible placed beside every small prop teaches players to search clutter even when the story calls for urgency.

### Build and break an environmental story

Choose an event with at least two plausible interpretations. A line of dry cases on the gallery could mean a planned move or a hurried rescue. Add a dropped packing cloth and a half-finished relocation route if urgency matters. Let the viewer draw a conclusion. If the truth is required for progress, provide an independent confirmation such as the live gauge and an operable control. A player should never need to recognize a niche historical reference to use a required door.

Test first visit, return from the lift, return after a long absence and a route skipped through an alternate entrance. Ask which evidence shows the old and new states. Temporarily remove text, mute the machine and use the lowest effect tier. If the water is now cheaper to render but the boundary looks like a floor, restore the visual difference through shape, reflection breakup, edge foam or a visible obstruction. If a story prop is read as usable, support the expectation or change its presentation.

Deliver the [environment brief](../templates/environment-brief.md), marked plan and section, two-state route sheet, movement and sightline cases, kit interface table, representative cell, known assembly defect and an evidence plan for the final build. When a project is available, include the actual changed scene and tests. When only a planning document is requested, keep proposed timings and hypothetical captures clearly identified.

## Sources

Gurney, *Imaginative Realism*, chs. 3–4, 8–9 and 12 on research, built worlds and mechanical credibility. Bacher, *Dream Worlds*, chs. 6, 8 and 10 on staging, value and layout. Totten, *An Architectural Approach to Level Design*, 2nd ed., sections on spatial experience, navigation and environmental storytelling. Robertson and Bertling, *How to Draw*, chs. 3, 6 and 8. The workshop, dimensions and kit tests are original examples.

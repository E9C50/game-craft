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

## Sources

Gurney, *Imaginative Realism*, chs. 3–4, 8–9 and 12 on research, built worlds and mechanical credibility. Bacher, *Dream Worlds*, chs. 6, 8 and 10 on staging, value and layout. Totten, *An Architectural Approach to Level Design*, 2nd ed., sections on spatial experience, navigation and environmental storytelling. Robertson and Bertling, *How to Draw*, chs. 3, 6 and 8. The workshop, dimensions and kit tests are original examples.

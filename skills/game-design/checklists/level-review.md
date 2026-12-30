# Level Review Checklist

Run on a level brief, graybox or finished level. Mark each item pass / fail / n.a. and rank failures by impact on clarity, fairness and fun. Background: [references/08-level-design.md](../references/08-level-design.md). Brief and beat chart format: [templates/level-beat-chart.md](../templates/level-beat-chart.md).

## A. Purpose and plan
- [ ] The brief states what the player does, learns and feels here, in one sentence each.
- [ ] There is one dominant goal (escape, explore, educate, moral choice) and one signature moment.
- [ ] The level introduces 1–3 new elements at most; everything else is practice or recombination.
- [ ] Mission graph and spatial layout were designed separately, then mapped onto each other.
- [ ] The layout and set pieces are original; other games were used for principles only.

## B. Metrics and geometry
- [ ] All doors, corridors, gaps, ledges and cover heights match the metrics sheet.
- [ ] 3D levels have both plans and vertical sections; height is used for gameplay.
- [ ] Every jump target is visible before the jump; anything that looks reachable can be reached, and anything that looks dangerous is dangerous.
- [ ] No invisible walls; boundaries read as boundaries (rubble, railings, cliffs, water).
- [ ] No camera-snagging corners or ceilings in traversal or combat spaces.

## C. Wayfinding and signposting
- [ ] A landmark is visible from the start and from each major decision point.
- [ ] The main path passes the squint test (brightest, highest-contrast route).
- [ ] Every junction hints at what lies down each branch; no featureless forks.
- [ ] Interactive objects look unlike scenery and use the same look everywhere.
- [ ] Critical cues use at least two channels (visual + audio/motion); color is never the only cue (colorblind check done).
- [ ] A panicked player following light and cover ends up safe, not in a kill zone.

## D. Structure and gating
- [ ] Every lock is seen before its key.
- [ ] Ability keys cannot open a route around a boss or required lock (sequence-break check done).
- [ ] Consumable keys cannot run out in a way that softlocks progress.
- [ ] Dead ends carry a reward; shortcuts reduce backtracking after goals are reached.
- [ ] Revisited areas change (enemies, loot, state) after repeated visits.
- [ ] Open areas have distinct districts with distinct gameplay, not only distinct art.

## E. Pacing
- [ ] The intensity curve rises overall, with a rest beat after each peak and a checkpoint right before every major challenge.
- [ ] Traversal stretches carry something (vista, story hook, landmark reveal, choice).
- [ ] Space size varies (narrow / intimate / prospect) and transitions are used for impact.
- [ ] A reward, vista or story beat follows the climax.

## F. Teaching
- [ ] Each new mechanic goes introduce (safe) → develop (stakes) → twist → test, one new mechanic per scene with practice between.
- [ ] Hazards and enemies are introduced cleanly before they are combined.
- [ ] Any on-screen text is short, function-first, and used only where world cues failed.

## G. Encounters
- [ ] Each encounter starts from a refuge where threats, cover and the exit are readable.
- [ ] Enemy mixes combine complementary behaviors, and only one or two enemies attack at a time.
- [ ] Ambushes are telegraphed (sound, shadowed alcove, visible spawn); no silent instant kills.
- [ ] Resource placement fits the health model (regenerating = linear, finite = explore and scavenge).
- [ ] There are at least two viable approaches (flank, height, stealth or direct).

## H. Multiplayer (if applicable)
- [ ] Loops dominate (dead ends rare and deliberate); spawn-to-objective and spawn-to-power-position times are roughly fair (or the imbalance is documented).
- [ ] Spaces are mixed-use and close together, with niches for different roles.
- [ ] Spawn camping and griefing are prevented by the layout.

## I. Story and process
- [ ] Zones have environmental storytelling hooks; critical story is readable without cutscenes or logs.
- [ ] Silent playtest with fresh target players is done (no explaining or rescuing); missed cues were fixed by adding channels, not text prompts.
- [ ] The level was re-tested after the art pass for snags and changed silhouettes.

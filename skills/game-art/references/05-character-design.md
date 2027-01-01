# Character design from role to playable silhouette

Begin with a job the character must perform on screen. Deliver a [character brief](../templates/character-brief.md), silhouette alternatives, a pose and state sheet, and production requirements appropriate to the chosen style. A portrait can establish personality. It cannot prove which way a small moving figure is facing.

## Define the role and its limits

- **Gameplay.** Identify ally, rival, neutral, objective or controllable actor. Name what the player needs to distinguish during an encounter, at what distance and for how long. Specify the functional volume, reach, facing, movement mode and vulnerable states.
- **Dramatic intention.** Give the character a desire, a pressure and a behavior that reveals the conflict. “A meticulous boat pilot who hides a shaky hand by counting knots” suggests acting choices. A list of adjectives does not say what the animator should do.
- **Production.** State the nearest and farthest view, expected onscreen height, permitted rotations, number of simultaneous figures, shared skeleton or sprite family, variant count and equipment extremes. Measure the weakest display condition first.
- **Boundaries.** Identify original traits and what belongs to the user's supplied materials. Avoid recognizable borrowed silhouettes, costumes, names or motifs when designing an original cast. Read cultural references in context and avoid using physical differences as automatic codes for morality or intelligence.

## Explore the silhouette before ornament

1. Draw the same action with three distinct distributions of mass. Change torso-to-leg proportion, direction of the gesture, attachment position and negative space. Keep the camera and scale fixed. Recoloring a single outline does not test alternatives.
2. Fill each option solid. Compare it with the nearest similar role at the smallest gameplay size. Can a viewer separate the head, working hand or tool, front/back and planted foot? A rear-view game may need a distinctive shoulder or pack shape more than facial detail.
3. Test idle, moving, anticipating, committing, hit and recovering. A weapon may vanish edge-on or form a tangent with a limb. Check overlap against another character, a wall and a busy effect. Preserve a clear space for the action that matters.
4. Pick a primary mass, one supporting rhythm and a restrained repeatable detail. Large shapes identify the role, medium differences show equipment and state, and close detail rewards inspection. Use [composition](02-composition-and-eye-flow.md) to fix negative space before increasing contrast.
5. Build an ensemble chart at common scale. Shared construction, materials or fastening methods can imply the same culture. Functional differences need distinct shapes or motion. Never depend on opposing hue alone to distinguish teams.

### Construction and movement

For a humanoid, block the head, rib cage and pelvis as oriented volumes. Mark shoulder girdle, hips, knees, ankles, elbows and wrists. Check limb length in orthogonal views, then foreshorten in the intended camera. The spine and weight shift connect the masses. A reaching arm also moves the shoulder and rotates the torso. A planted foot must support the weight or show how the character will recover. Hands grip actual handles with opposing thumb and plausible wrist clearance. Inspect both sides of a turn.

For a creature, decide what carries its weight, how it balances, how it senses and how a limb can fold without hitting the body. Build a simple joint or paper model before polished drawing. For mechanical actors, mark hinges, stops, clearance, cables, heat and maintenance access. An exaggerated strike still needs a plausible path from support to contact. Intentional stylization can compress anatomy while retaining force and function.

**Costume and props.** Map the working range of each joint. Test crouch, reach across body, overhead extension and turn with the largest accessory equipped. Decide which layers deform, detach, simulate or remain rigid. Show attachment, weight, material and wear where use would cause it. A cape that hides a combat tell needs a short state-specific pose, a cutout or a different attachment. Swappable skins must preserve timing, reach and identification.

## Face, value and acting

- Assign the strongest local value change to the part a player must read, often the active tool or face. Check neutral, damaged and highlighted states against several backgrounds and team palettes. Reserve a secondary cue for status, such as a fold, silhouette or posture change.
- Choose a readable thought for each expression. Set gaze and brow direction before adjusting mouth shape. Check a quiet hold as well as the extreme. When the face is too small, express intent through the angle of the torso, hand and prop.
- Make a three-beat acting strip. Show belief, the event that changes it and the new intention. Recheck the strip with speech and particles removed. Add secondary motion only when it supports the primary action. See [animation](07-animation.md).
- Preserve a distinction between artwork and game rules. Map damaging, vulnerable and cosmetic zones to visible anatomy or equipment. If the decorative tail has no collision, avoid using it as the apparent strike or landing target.

### Example · the lock tender

**Role.** A friendly canal operator becomes briefly hazardous when moving a counterweight. The player must recognize the safe side at a height of 48 displayed pixels. The operator takes pride in smooth arrivals but is embarrassed by a noisy mechanism.

| Option | Read at distance | Risk | Decision |
|---|---|---|---|
| Broad apron with a key at the waist | Stable and welcoming | Key vanishes into apron, hand direction unclear | Retain the stable base only |
| High horizontal pole across shoulders | Clear reach | Looks like a permanent attack and overlaps doors | Reject for this location |
| Short diagonal crank and open triangular elbow gap | Hand and working side identifiable | Foreshortening on rear view | Choose, rotate stance on rear-facing interaction |

At rest the tender checks a knot. Before turning the crank they plant a foot, raise the working elbow and point to the safe side. At commitment the crank crosses an arc marked on the ground. The elbow holds clear during recovery and the tender winces at the clang. Visual direction survives mute. A visible ground marker covers the case where another actor obscures the arm. Test the first use without instructions, a mirrored stance and a crowd. Values are illustrative.

## Handoff by production style

| Track | Minimum useful handoff | Acceptance stress case |
|---|---|---|
| [Pixel 2D](../styles/pixel-2d.md) | Native canvas, feet pivot, contact row, directional keys, palette roles and frame durations | One-pixel hand or eye changes do not reverse facing or create jitter |
| [HD-2D](../styles/hd-2d.md) | Sprite scale at focus plane, depth anchor, billboard policy, lighting and shadow convention | Turning near a column preserves contact, facing and outline |
| [Low-poly](../styles/low-poly-3d.md) | Plane breaks, shared palette, rigid versus skinned parts and joint loops | Bent elbow, profile and shadow keep the role identifiable |
| [High-fidelity 3D](../styles/aaa-3d.md) | Calibrated scale, deformation tests, expression targets, material references and distance variants | Face, hands, equipment and hair remain plausible across motion and detail switches |

For a moving 3D person, carry role, camera and contact poses into [human modeling](14-character-modeling-and-anatomy.md), then [the outfit guide](16-garment-modeling-and-cloth-simulation.md) for any layer that alters fit or movement.

## Final check

- [ ] Two neighboring roles and all team assignments are distinguishable in action, without labels or color alone.
- [ ] Function, balance, gaze, joint motion and attachment are credible in front, side, rear and gameplay views.
- [ ] Reach, damage and collision are truthful. Variants cannot hide critical information.
- [ ] Deliver view and pose requirements, source asset, runtime variant and the exact input or animation used for sign-off. For a brief, label unbuilt checks as planned.

## Sources

Bacher, *Dream Worlds*, chs. 9, 14 and 15 on cast design and visual consistency. Thomas and Johnston, *The Illusion of Life*, chs. 3 and 15–17 on staging, acting and expression. Gurney, *Imaginative Realism*, chs. 5–7 on reference figures, characters and creatures. Bang, *Picture This*, section 7. Vaughan, *[digital] Modeling*, chs. 9–10, and 3dtotal, *Anatomy for 3D Artists*, foundational forms and sculpting sections. The operator and screen-size criteria are original examples.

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

## Make an identity that survives a change of pose

A useful character brief connects a social role, a private concern and a physical habit. For the lock tender, the public role is to keep the landing clear. The private concern is being trusted after a previous noisy arrival. The habit is to touch the guide rope before moving the crank. A designer can build a warning around that habit. An animator can vary the hesitation with confidence. An artist can explain why a single glove is worn at the palm. Long biographical details that never affect a choice, shape, voice or action have lower production priority.

Make an original reference board grouped by questions. One column shows the forces in a real hand-operated mechanism, one the construction of functional workwear, one the silhouette under the chosen lens, and one the emotional contrast between confident work and private doubt. Attribute references and note what can be used. Keep source permissions, concept approval and rights to a performer's face or voice distinct. When no reference is supplied, describe the needed evidence without inventing a measured likeness. For a realistic person use [human construction](14-character-modeling-and-anatomy.md) and [digital performance](18-digital-human-performance.md).

### Build a family of shapes, then test exceptions

| Design variable | Friendly operating state | Hazardous working state | Consistency check |
|---|---|---|---|
| Line of action | Open torso inclined toward the visitor | Weight lowered toward the mechanism | Transition is motivated by a load |
| Primary masses | Broad coat above a narrow stance | Shoulder, bent knee and elbow create a diagonal brace | Coat volume and boots retain identity |
| Negative space | Clear gap between wrist and hip | Triangle under raised elbow points to working side | Gap remains open against the crank and wall |
| Edge rhythm | Rounded sleeve and two repeated cuff bands | Angular tool alignment interrupts the soft rhythm | Other cast members cannot accidentally signal the same action |
| Value | Face and glove pull attention toward greeting | Moving glove and hazard arc gain priority | The gesture reads in a muted palette |
| Motion signature | Short rope check and calm weight shift | Preparation, deliberate turn and a flinch at the clang | Alternate costume preserves timing and contact |

Try an opposing interpretation. Rounded forms can belong to a dangerous heavy machine. A narrow angular character can be a precise, trusted guide. Let behavior establish the relationship. Avoid using ethnicity, age, body shape, disability or a facial difference as shorthand for morality or competence. The useful contrast is in what the actor does, what they handle and how their pose changes when the situation changes.

**Appeal test.** Trace the two largest opposing contours. If both turn at exactly the same heights, the body can look like a rigid tube. Offset the taper, vary straight and curved rhythms and let one simple area rest beside detail. Find the most expressive connection between masses, such as neck to collar or wrist to glove. Remove decorations that break that connection. Show the result from the gameplay angle and in a pose where the character would prefer to hide what they feel. Appeal can come from clarity, design coherence and a specific intention even when the character is unpleasant.

## Give the team a scale and proportion sheet

Record total height and units, included footwear, hair envelope, attachment points, shoulder and pelvic landmarks, effective reach, hand size relative to the prop, root position and horizontal clearance. A head-count convention can help two artists compare variants. It is a design ratio, never a universal human norm. Distinguish anatomical landmarks from the outer costume silhouette. An oversized coat changes apparent shoulder width without moving the joint center.

A stylized tender at 48 px might use a head allocation of 10 px, neck and jacket down to the hip of 18 px and hip to ground of 20 px in a straight-on neutral projection. This creates a 4.8-head-high graphic design. A second variant using an 8 px head and 22 px lower body with the same 18 px middle is six heads high at the same screen height. Compare the performance channels. The first has more face area for a glance. The second can create clearer knee and step separation. Neither projection specifies a physical human skeleton. For a volumetric character measure the underlying rig in consistent world units, then verify the rendered silhouette.

At three-quarters view, a straight arm reaching toward the lens can collapse to a short shape. Try bending the elbow outward, changing the torso orientation, staging the tool against empty space or allowing a camera offset. Recheck reach in the side elevation. Enlarging a hand in one pose may be acceptable in an expressive drawn animation. For a reusable rig it needs a controlled corrective or a staging solution that holds from adjacent views.

### Produce a minimum model sheet

1. **Aligned turnaround.** Front, three-quarter, side and back share floor, crown, chin, shoulder, elbow, pelvis, knee and ankle guides. Use a consistent neutral lens or orthographic projection for measurements. Add the actual gameplay camera as a separate view. Mark left and right from the actor's perspective. Show asymmetrical fasteners, scars or tools on the correct sides.
2. **Construction overlay.** Mark volumes, support, joint centers, pivots, hand and foot anchors, permitted exaggeration and parts that must stay rigid. Show the body under layered clothing only as necessary construction volumes. Give the technical artist a neutral bind or rest pose appropriate to the pipeline.
3. **Action lineup.** Idle, signal, maximum reach, loaded position, recoil and recovery at the same projected scale. Label the first informative frame, commitment, actual contact, allowed interruption and return. Include a failed action. If the handed tool covers the face, decide which should read during that beat.
4. **Hands and equipment.** Show palm, side and grip on the actual handle, opposing thumb, strap path, tool mount and clearance for a thick glove. Give geometry reference points to both the prop and animation owner. Show a released grip so fingers do not appear glued to the object.
5. **Surface and variants.** Define material families, local color under neutral illumination, wear location, dirt cause, wet response and simplified far version. Compare damaged, seasonal and team variants against the same hazard, prompt and silhouette. Protect recognition and gameplay equivalence across cosmetic sales.
6. **Exceptions.** Record what may stretch, what must stay the same, how detached equipment behaves and when a simplified representation takes over. Give a second artist an unseen pose. A clear sheet should let them preserve identity without asking for a new painted reference.

## Direct an expression through time

Choose what the character is thinking about. “Embarrassment” alone leaves many poses plausible. “The tender promised a quiet landing, the mechanism clangs and they check whether the visitor noticed” places attention, intention and recovery on a timeline. Design the neutral state first. Compare expression both with and without dialogue. An eyebrow is too small to carry the only required warning at 48 px.

| Acting beat | Gaze and head | Face and breath | Body and prop | Smallest readable substitute |
|---|---|---|---|---|
| Listen | Hold the visitor, then glance at the rope | Relaxed mouth, small inhale | Fingers check tension | Head incline toward rope |
| Warn | Look toward the safe side | Clear intention, breath readies the call | Elbow opens and palm indicates direction | A directional arm gap and floor cue |
| Load | Eyes follow the crank | Jaw stabilizes briefly | Foot braces, hips lead the pull | Lowered mass and clear diagonal |
| React | Brief interruption of attention at the clang | Eyelids and cheek respond, breath catches | Shoulder compresses, hand keeps support | A short change of posture after the event |
| Recover | Check the visitor, return to the mechanism | One corner of the mouth relaxes | Shoulders settle and grip releases | Return through a distinct mid-pose |

Act out two alternatives. In one the tender anticipates the clang and suppresses the reaction. In the other the noise is unexpected and triggers a larger startle. Keep the safety signal, event time and grip identical. Choose by the intended relationship. A different brow shape alone may communicate little. A delayed look toward the person who heard the clang can communicate the entire social beat.

For a facial sheet, pair front and three-quarter views of neutral, intended actions, speech shapes and combined poses. Check brow compression against lid motion, cheek rise against lower lid and lip corners, jaw opening against lip seal and teeth position. Mark the difference between a held pose and a transition. Compare left and right asymmetry in a mirror and from the actual lens. Avoid rigid symmetry, arbitrary noise and a separate expression that resets at each word. Refer to the [performance worksheet](../templates/shot-and-performance.md) for measured gaze, closure and timing if exported samples exist.

### Review across the cast and the camera budget

Build a contact sheet in three rows. Show all roles as solids at common scale, then in neutral local colors, then in the most confusing encounter. Shuffle the order and remove names. Ask what each actor can do, where to approach and which side looks dangerous. Repeat with a partner occluding the torso, a reduced visual-effects mode, a rear approach and an unusual costume. Report which cue was mistaken and which changed interpretation. Avoid inferring that recognition by the creator predicts recognition by new players.

If the rival operator is confused with the tender, change a mass, stance or equipment relationship before adding a new palette. If a close-up looks unlike the playable figure, compare silhouette landmarks and the role's repeated gesture before increasing portrait detail. If a new costume preserves silhouette but hides the elbow, redesign the sleeve opening or landing pose. If a still is excellent but the character loses appeal in motion, find the first view or transition at which the expression, support or spacing fails. Preserve a second pose when repairing it.

Deliver the [character brief](../templates/character-brief.md), reference views, action and expression panels, protected cues, asset construction notes, a known failure and a retest. A concept review approves direction. A production review also needs the exported model or sprite, movement, contacts, cost and a second person's ability to use the specification.

## Sources

Bacher, *Dream Worlds*, chs. 9, 14 and 15 on cast design and visual consistency. Thomas and Johnston, *The Illusion of Life*, chs. 3 and 15–17 on staging, acting and expression. Gurney, *Imaginative Realism*, chs. 5–7 on reference figures, characters and creatures. Bang, *Picture This*, section 7. Vaughan, *[digital] Modeling*, chs. 9–10, and 3dtotal, *Anatomy for 3D Artists*, foundational forms and sculpting sections. The operator and screen-size criteria are original examples.

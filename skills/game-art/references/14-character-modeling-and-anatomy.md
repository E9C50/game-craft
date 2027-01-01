# Building a human character for movement

Use this for a human model, anatomy critique, sculpt, retopology plan, wearable fit or an implausible pose. Start from the silhouette and the first action that must work at the game camera. Diagnose form before adding skin detail. For close-up skin, eyes and facial motion use [digital humans](18-digital-human-performance.md). For role, costume language and expression intent start with [character design](05-character-design.md). For joint transforms and movement use [rigging and physical animation](15-rigging-skinning-and-physics-animation.md). For fabric that changes the outline use [garments](16-garment-modeling-and-cloth-simulation.md).

For a proportion error compare the [scale sheet](#worked-scale-sheet) with the [weight-bearing pose](#block-the-person-from-support-to-silhouette). For a close-up inspect [face and expression](#head-expression-and-surface-response). For an export problem check the [runtime mesh](#from-sculpt-to-a-deforming-runtime-mesh) and [triage table](#triage-a-failing-character).

## Decide what the asset has to do

| Request | Minimum useful artifact | First check that can change it |
|---|---|---|
| “My person looks wrong” | Ranked observations with a marked view or named landmarks, each with a rival cause | Same pose under a matched lens, neutral light and a second angle |
| “Build this character” | Editable forms and the requested exported asset where the toolchain allows, with units and revision | Blockout at the smallest and largest relevant projection |
| “Make this riggable” | Deformation regions, rest pose, topology and an early test bind | Front, side and oblique views of the highest-risk bends |
| “Fit an outfit to two builds” | Body envelopes, seam landmarks, attachment points and range of movement | Same contact action on both variants, including a low-detail version |
| “Give our artist a brief” | Filled [character brief](../templates/character-brief.md) and a subset of the [acceptance sheet](../templates/character-acceptance.md) | Which render, clip or measurement will reject the next delivery? |

For the **Rain Exchange** station worker the closest shot is a gloved hand reaching a lever. At ordinary play distance the worker is recognized from a leaning stance, a split coat and a lamp. At dialogue distance eyes must track the incoming carriage. Protect the profile of the nose and brow, the hand closure, the shape of the shoulders in reach and the heel contact. Move stitching and pores down the priority list until those survive projection and motion.

Collect front, side, back, three-quarter and action references as needed. Record what is known about authority to use them, lens, pose, clothing, footwear, scale and perspective. A posed photo can show load and expression. It rarely establishes exact bone lengths. For a supplied person preserve individual traits and the allowed use. For an original worker, use separate references for body, gesture, clothing construction, occupation and tool handling. Avoid reconstructing a particular person's likeness by accident when the brief calls for a new character.

## Establish a reliable measuring frame

1. **Declare axes and landmarks.** Record the project's up, forward, handedness, origin, unit conversion and reference floor. Name left and right from the character's perspective. Measure two nonparallel lengths, a vertical floor reference and an asymmetric marker after export. A model can be the right height while facing backward.
2. **Match the camera.** Align the horizon and visible perspective before tracing proportions. Match a known length near the subject. Cross-check the near hand, far shoulder and foot spacing. A short viewing distance enlarges the nearest hand. Orthographic model sheets with inconsistent poses need separate fits, not a forced overlap.
3. **Choose an individual.** Record stature without hat, sole offset, shoulder span, hip width, arm reach, hand span, boot length and critical circumference or cross-sections from the intended body. Record what was measured and what was inferred. Head-height ratios can expose a drift between views. They cannot determine a person's identity, capabilities or ideal proportions.
4. **Separate states.** Keep a measurement pose, an approved rig reference pose and one or more action poses. The pose in which weights bind and an animation library's retarget reference may differ. Preserve the transforms between them. Move temporary asymmetry, expression and presentation posing onto editable layers.
5. **Review uncertainty.** If only a front view exists, block plausible rib cage depth, skull depth, scapular position and heel shape, then evaluate at least two side-view solutions. Annotate those assumptions. A single projection cannot resolve the hidden surfaces.

### Worked scale sheet

Example values below describe one invented character. Take the project's own measurements before applying them.

| Measurement | Proposal | What to compare |
|---|---:|---|
| Floor to crown in thin footwear | 1.76 m | Read floor and crown in the same pose on reimport |
| Sole increase on the work boot | 0.03 m | Raise the standing support appropriately. Check head clearance and ankle pivot |
| Shoulder joint center to elbow | 0.32 m | Compare both poses, drawing through the loose jacket |
| Elbow to wrist center | 0.26 m | Recheck with the glove removed |
| Wrist-to-grip offset along the local hand axis | 0.08 m | Rotate with the hand to derive the wrist goal. Check the actual prop radius |
| Shoulder to intended wrist goal at the far stop | 0.61 m | Even full arm length reaches only 0.58 m at a fixed shoulder |

The last row is a geometry failure. Scaling the fingers or increasing inverse kinematics strength will not create the missing reach. Move the support foot and shoulder as a coordinated action, adjust the prop if permitted, or provide a different reach. In an illustrative revised stance that puts the wrist 0.51 m from the shoulder, there is room for elbow bend. Check the path between both handle stops. A passing pose can still exceed reach or send the elbow through the wall. Use the [rig reach test](15-rigging-skinning-and-physics-animation.md#solve-a-contact-that-can-actually-be-reached).

## Block the person from support to silhouette

### The first pass

Start with the line of action and contact points. Place feet, a simple pelvis, rib cage and head. Join the masses with a flexible waist and a neck that enters the skull behind the jaw. Show front, side and back centerlines. Give the rib cage and pelvis independent tilt and rotation. Mark the floor and the location of the carried load. Add hands and boot volumes while the limbs are still simple. A missing hand disguises a short forearm until rigging.

Work in low resolution with separate temporary masses. Compare the negative spaces under the arms, between the legs and around the neck. Rotate the camera and inspect the outline without texture. Check the shape in perspective at gameplay scale, then in a flatter view for proportion. Keep a version that allows changes to torso length, shoulder width, stance, hand scale and head placement without rebuilding detail.

In a quiet stance, approximate the projected center of combined mass relative to the support area of the feet and any other load-bearing contact. A heavy toolbox on one side invites a shift of trunk and pelvis or a wider stance. A moving character may deliberately fall beyond the support region before the next step. Look for the next support and the timing of the catch. Freezing every pose over the midpoint of the feet produces stiff motion.

### Landmarks as checks for changes of pose

Mark bony guides with temporary dots or curves. Their visibility depends on the body, light and clothing. Use them to predict what should stay stable under a nearby soft form.

| Region | Structural guides | Change to observe | Frequent false fix |
|---|---|---|---|
| Head and neck | Skull vault, jaw hinge, chin, collarbones, base of neck | Head turns above a neck that also distributes rotation. The jaw moves relative to the skull | Stretching the chin or rotating the entire head from the shirt collar |
| Shoulder girdle | Sternum, clavicles, acromion and shoulder blade | Reach carries the shoulder forward. Overhead motion changes the line of the collarbone and back | Treating the arm as a ball stuck to a static chest |
| Rib cage and waist | Sternum, lower rib margin, spine and crest of pelvis | Compression shortens one side and opens the other. Torso twist affects front and back differently | Carving symmetrical abdominal grooves through every pose |
| Pelvis and hip | Iliac crest, front points of pelvis, lateral prominence of upper thigh | A supporting leg changes pelvic tilt. The hip rotates inside the body | Centering the hip joint on the outer silhouette |
| Upper arm and elbow | Shoulder cap, elbow tip, inner and outer elbow landmarks | The back of the elbow stretches while the inside compresses in flexion | Sculpting the same crease on both sides |
| Forearm and wrist | Elbow landmarks, palpable edge of ulna, wrist prominences | Forearm shape spirals as the palm turns. The wrist stays connected to the hand mass | Twisting the entire sleeve or forearm at the narrow wrist |
| Knee and shin | Kneecap, tibial ridge and head of fibula | The front reads as a firm turning plane, with compression behind the knee | Bending a straight cylinder through the visible kneecap |
| Ankle and foot | Inner and outer ankle landmarks, heel, ball and toe direction | Support moves through heel and forefoot where the gait calls for it | Putting the rotation center at the middle of the boot sole |

Use these as artist's construction cues. Fit joint centers from motion and neighboring forms, then verify a test bind. Surface landmarks do not uniquely determine joint axes. An approved stylized character can compress or exaggerate dimensions while retaining a believable relationship between support, movement and load.

## Build volumes that explain the gesture

### Torso, shoulders and limbs

Think in cross-sections. At the chest, waist and upper pelvis compare width, depth and which surfaces flatten against a belt or coat. The spinal line and the sternum provide different views of the same turn. When the worker pulls the lever, the near shoulder advances then draws back, the opposite side braces and the waist changes length. Test all three moments before merging the torso and shoulder.

Build the shoulder cap so it overlaps the upper arm and connects visually to the collarbone and shoulder blade. Leave space for the fold from the chest to the arm and for the rear underarm. Raise the arm and bring it across the chest. Check how much of the shape change comes from the shoulder girdle, how much from upper-arm rotation, and what is left for a corrective. A single enlarged spherical deltoid cannot carry all three.

At the arm, distinguish hard elbow landmarks, the back-of-arm mass, front flexors, the thicker upper forearm and tapered wrist. Inspect both palm orientations. Include the actual wrist angle of the prop. At the hip and leg, run a line from the loaded pelvis through knee and boot in the reference view. Inspect a lunge from the side and a diagonal turn from behind. The planes of thigh, calf and ankle should have related but distinct rhythms. Keep a usable fold at the front of the hip and volume at the seat when sitting.

Use subcutaneous fullness, bone visibility, age, training, habitual posture and gravity from the chosen design. Muscular and softer bodies both need structural continuity. Change silhouette, cross-section, compression and distribution of mass together. Equal scaling of a finished lean body creates weak variants. A subject's individual build and reference take priority over a generic stylization table. For an altered limb, prosthesis or mobility aid, model the attachment, load path, range and contacts particular to that design.

### Hands, grip and footwear

1. Block the palm as a curved wedge with separate thumb base and little-finger side. Place the knuckle arc and the web spaces before dividing fingers. Check the back and palm in relaxed, open, pinching and cylindrical grips.
2. Set the prop diameter and glove thickness early. Provide a local grip frame with axis, center, palm-facing direction and a visible seam or mark for checking roll. Wrap the fingers around that volume with staggered spacing. Oppose the thumb to support the hold. Review the far side of the grip.
3. Test whether the fingers can enter the grip without passing through the neighboring housing. Author approach, contact, load, release and return poses. Check where the wrist changes direction and the glove cuff meets the sleeve. Preserve the area of contact at lower levels of detail.
4. Build the foot from heel, arch, ball and toe group. Put a boot sole under it with measurable thickness and tread. Mark heel and ball pivots. A stiff work boot rolls differently from a flexible shoe. Compare foot clearance on steps, crouch, braking and the moment the rear heel lifts.
5. Hand off contact markers on the visible surface. An ankle joint height cannot tell whether a sole intersects the ground. A glove socket can be perfect while the rendered fingers cross the lever.

## Head, expression and surface response

**Primary shape.** Set skull depth, face wedge, brow and cheek planes, jaw angle, muzzle region and the volume under the jaw. Compare the relationship of brow, nose, mouth and chin in profile, then the far cheek and the jaw under a three-quarter turn. Keep a centerline through the expression. Avoid a flat mask with facial features glued to a sphere.

**Eyes.** Place eyeball proxies and rotate them before refining eyelids. Wrap lid margins around the globe, preserve the eye corners and test a complete blink, downcast gaze and a look to each side. The visible opening changes as the eye moves. Check eyelid closure and eye direction in both eyes under neutral light. A strong catchlight can hide a gap, a doubled highlight can look like a second gaze, and a fixed stare may be animation rather than shape.

**Mouth.** Give lips a turning edge, corners with room to move, an oral cavity where visible and a jaw that opens around a plausible hinge. Place upper teeth with the skull and lower teeth with the jaw, then test a lip seal, parted jaw, an asymmetric smile, rounded lips and speech at the closest intended shot. Isolate jaw rotation and lip deformation. A moving upper dental row or an opening through the cheek usually needs a rig or topology repair.

**Expression.** Decide which change the player must see at the gameplay camera. In the station case a glance to the signal precedes a weight shift, then tension at the jaw. Test that sequence with flat light. For a performance rig, agree a neutral expression and semantic controls for gaze, blink, brow, cheek, jaw, lip closure and left/right combinations. Test pairs such as blink plus look-down or smile plus jaw-open. A successful isolated pose can fail in combination.

**Skin, eyes and hair.** Use a lighting-controlled review to separate albedo, broad form, roughness and small normals. Keep large color variation tied to the character and reference. Separate the effects of a subsurface model from surface specular response. Verify scatter radius in the project's units against thin ears and thicker cheeks. An over-wide response can erase structure. Test the face without fine maps before sharpening it. Inspect the wet eye surface and borders under moving light. Keep hair masses and parting readable before adding clumps, flyaways or anisotropic highlights. Compare groom, cards or a simplified mass against movement, overdraw and the closest shot. Use [materials](12-materials-pbr-and-tech-art.md) for map conventions.

## From sculpt to a deforming runtime mesh

### Place edges by use

| Region | Topology intention | Stress pose or check |
|---|---|---|
| Eyes and mouth | Loops following openings, enough interior for closure, controlled flow into cheek | Blink plus downward gaze, smile plus speech, profile with open mouth |
| Shoulder and underarm | Flow between chest, back and arm with space to extend the underarm | Reach forward, overhead and across the torso with equipment |
| Elbow and knee | Supporting rows on each side of the hinge, spacing for compression | Deep bend, straightening and load. Look for reversed triangles or crushed volume |
| Forearm and wrist | Longitudinal resolution for distributed twist, stable cuff transition | Palm up to palm down while holding a tool |
| Groin, seat and hip | Separate leg paths into the pelvis, space for folding and sitting | High step, squat and seated turn in the final outfit |
| Hands and feet | Articulation around digit bases and joints, stable contact surface | Grip, boot roll, stance on a slope and both detail variants |

Use clean flow where deformation matters. Keep high-valence junctions and abrupt density changes away from strong folds where practical. A quad layout helps editing. The exported triangles determine actual skinning, interpolation and the bake. Freeze a topology revision before authoring deltas that depend on vertex order. Recheck after splitting UVs, normals or material sections. A masked seam can split weights and produce a crack only in motion.

**Early bind.** Fit a temporary skeleton and coarse weights before the final UVs. Turn off secondary dynamics, cosmetic layers and wrinkle effects. Compare one joint at a time, then the action. If the outer elbow flattens, inspect the pivot, support rows, weight gradients and only then a corrective shape. If the rest silhouette already fails, step back to the sculpt. Transfer weights to the final mesh cautiously around lips, fingers, touching thighs and the underarm, where closest-surface transfer can choose the wrong side.

**UV and bake.** Allocate density by projected use. A first-person glove or a face can warrant its own set. Place UV seams where they will not fight the closest shot and preserve enough padding for the target mip. Verify mirrored details against asymmetry, text and normal direction. Separate nearly touching parts for projection. Compare the neutral mesh, baked mesh and imported result with the same pose and light. Preserve tangent agreement and inspect seams at the maximum bend.

**Outfits.** Keep an editable body and a documented visibility map per wearable. Remove or mask only regions proven covered in all allowed views, animations, damage states and outfit combinations. Restore the right body regions during a swap. Preserve a collision representation where the visible body is hidden. Test the neck, cuffs, waist, hem, ankle and glove interfaces after all variant switches. Rebuild garment fit and surface maps when body topology or proportions change.

**Distance tiers.** Reduce geometry where projected change is least visible. Check the gaze, mouth closure, glove grip and boot sole before reducing joint or morph sets. Bake or simplify a distant fold if it retains the gesture. If the low-detail hand replaces fingers with a simpler group, keep the contact frame and prop path stable. Review zoom in both directions and a cut directly into dialogue with a cold cache.

## Triage a failing character

| Observation | Isolate in this order | First actionable change |
|---|---|---|
| Looks short only in a front shot | Lens and camera height, head scale, leg proportions | Match the lens and compare two landmark lengths |
| Shoulder collapses as the worker reaches | Static blockout, shoulder-girdle movement, pivot, weights, corrective | Test the clavicle and shoulder contribution before adding vertices |
| Face looks waxy | Light scale, base value, scatter distance, roughness, normal filtering | Return to the neutral reference and compare one disabled layer |
| Fingers float on a moving grip | Prop pivot, transform space, wrist offset, pose timing, final skin | Track a real glove point against a point on the handle throughout contact |
| Feet sink only in boots | Sole thickness, reference plane, retarget height and floor query | Refit contacts to the boot and repeat the step transition |
| Only the coat tears in a bend | Body surface, fit, weight transfer, simulated cage and render mapping | Test the fitted, fully skinned coat first, then reintroduce dynamics |

Return the first failing pose and the previous passing state, the measurement that separated the causes, a reversible fix and a retest on another pose or variant. An analysis based on a still cannot establish a motion or export defect. Identify which file or capture would resolve it. The [3D pipeline](11-3d-modeling-and-asset-pipeline.md) covers export and [AAA production](../styles/aaa-3d.md) covers the full route.

## Sources

Vaughan, *[digital] Modeling*, chs. 3, 9–10 and 12–13 on reference, head and character topology, sculpting and retopology. 3dtotal, *Anatomy for 3D Artists*, selected figure construction, landmarks, pose and sculpt examples, including pp. 94–109 and 114–115. Gurney, *Imaginative Realism*, figure reference and maquettes. Williams, *The Animator's Survival Kit*, weight, contact and acting. McDermott, *The PBR Guide*, material workflows. See the [coverage notes](../SOURCES.md) for sampled material. The worker, numerical reach example, production tests and wardrobe policies are original applications.

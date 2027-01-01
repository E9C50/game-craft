# Building a convincing digital human

Use this for a lifelike original actor, realistic portrait in motion, character viewer, conversational avatar, or a strikingly plausible still that looks wrong in play. Choose an observable performance first. Use [body construction](14-character-modeling-and-anatomy.md), [rig and physics](15-rigging-skinning-and-physics-animation.md), [clothes](16-garment-modeling-and-cloth-simulation.md) and [the final image](17-rendering-pipeline-and-performance.md) as needed.

| Request or defect | First pass | Deliver |
|---|---|---|
| “Make a believable person” | [Define the shot](#define-the-person-in-a-shot) and [build identity](#keep-identity-through-modeling) | Scope, rotation sheet, expression and performance proof, cost and fallback |
| Waxy skin or vacant eyes | [Surface and eyes](#separate-skin-transport-and-appearance) | Calibrated moving light comparison, eye target and lid closure |
| Lip-sync, expression or capture drift | [Facial rig](#build-a-face-that-can-act) and [performance transfer](#transfer-performance-with-a-common-clock) | Neutral, combination and spoken clip with a first failing frame |
| Hair or body lacks weight | [Secondary motion](#give-secondary-motion-a-physical-cause) | Slow and fast entry, contact, rest and reset comparison |
| High model works but gameplay fails | [Tier and camera review](#keep-the-person-through-detail-changes) | Same action at multiple detail levels with a second clip |

## Define the person in a shot

A lifelike face in a single soft portrait, an interactive head that follows the viewer, and a full body that walks down steps have different failure modes. Record the camera distance, lens, closest allowed crop, head size in pixels, target hardware, output frame rate, spoken language, lighting changes and interaction latency. Ask for the person's role and observable intention. If they are an original fictional character, do not silently substitute a specific real performer.

For a realistic production, make one short approved test featuring a quiet pose, attention shift, blink, weight transfer, grip, speech and release. Example for the invented station worker, Ruo, in **Rain Exchange**:

| Authored time | Action and intention | What could expose a fake | Evidence to capture |
|---|---|---|---|
| 0–0.8 s | Listens to a supervisor while waiting | Eyes locked in space, repeating idle, floating shoulders | Rest pose, gaze target, subtle breathing and foot load |
| 0.8–1.4 s | Notices the warning lamp, begins turning | Both eyes point to different objects, head leads a scripted glance too early | World target and per-eye aim, lids, head and neck |
| 1.4–2.4 s | Takes one step and grips the brake | Boots skate, wrist detaches, thumb closes through steel | Contact space, grip orientation, knee and coat clearance |
| 2.4–3.6 s | Says “Brake set” while pulling | Lip closure missed, teeth slide, breath has no phrase boundary | Authorized scratch dialogue with reference time, jaw and lip probes |
| 3.6–5.0 s | Checks the supervisor, relaxes and releases | Every secondary layer stops on the same frame or keeps ringing | Shoulder support, finger release, fabric and hair settling |

Separate **closing, held closure and reopening** on the reference. Two samples at 940 and 950 ms inside a requested lid seal cover a 10 ms inspection window. They cannot tell you how long the blink lasted. A failure at the second sample does not establish a successful seal between them. For speech, apply the same distinction to a lip contact and the full sound. Use the source take and its neighboring frames to set the motion.

Times describe this exercise. A different spoken take changes the timing. If the user wants only a still, replace the motion sequence with a neutral and an acting pose plus relighting. For real-time conversation, include response delay, interruption, a lost tracking sample and return to idle. For a crowd, test recognition and synchronized repetition before spending on pores.

### Select how to build it

- **Sculpt and rig an original person.** Use a coherent identity across reference views, a blockout, a retopologized body and a facial system built for the intended range. Favor this path for distinctive silhouettes, unusual proportions or an existing in-house rig.
- **Use a licensed digital-human base.** Verify intended rights, target tooling, topology, hair, clothing, animation compatibility, runtime requirements and export constraints. For example, investigate [MetaHuman Creator](https://dev.epicgames.com/documentation/metahuman/navigating-metahuman-creator-in-unreal-engine) and the [MetaHuman component](https://dev.epicgames.com/documentation/metahuman/the-metahuman-component-for-unreal-engine?lang=en-US) for an appropriate Unreal project. Compare a stock face, the modified identity and a retargeted line before committing. Keep expression mapping and scale when changing the head.
- **Use authorized capture.** Acquire only necessary views and tracks under an agreed scope. Record permitted likeness, voice, body, motion, derivative, reuse, review and storage conditions separately. Keep raw material outside the distributed skill and limit access. A scan supplies samples of shape and appearance under particular conditions. It does not by itself define clean topology, a moving mouth, a neutral expression, invisible surfaces or valid rights to unrelated uses.
- **Bake a fixed performance.** A simulation cache, corrective curves or a vertex sequence can preserve expensive motion for a known shot. Test import precision, normals, memory and seek behavior. A baked performance needs another solution for a player who changes target or interrupts the actor.

Choose one primary route and a fallback. If source material or required software is missing, specify what can be authored now, including the camera, neutral reference, action list, target poses, material separation, deformation and verification. Do not present a performance brief as a finished character.

## Keep identity through modeling

### Establish evidence and proportion

Use compatible viewpoints. Document lens, distance, camera height, subject pose, neutral expression, light position, white balance and scale references. A close wide camera changes the apparent nose-to-ear relationship through perspective. Match the viewpoint before moving landmarks. Distinguish model asymmetry from a rotated head. A single photograph cannot settle skull depth, the hidden ear, jaw underside or a person's movement.

Start with the cranial vault, jaw, eye sockets, brow ridge, cheek masses, muzzle and chin. Confirm silhouette in front, side, three-quarter, low and raised views. Compare ear attachment, eye-line tilt, outer cheek width, neck insertion, mandibular angle and lip projection against the chosen character. Do not fit every individual to an average head-count formula. Preserve intended asymmetry and age cues as editable features. Identify the person from a low-frequency shape and gesture before investing in a detailed albedo.

A head is carried by a body. Check skull base, jaw clearance to neck, sternum, scapula, collarbone, shoulder slope, rib cage, pelvis, stance, limb lengths and hand span. When the worker reaches, the shoulder girdle and trunk contribute before the elbow runs out of travel. Show the mass supported by a planted foot or hand. At rest compare weight over the support area. During acceleration inspect momentum and the next support. A body deliberately falling is not required to balance statically.

### Plan four mesh roles

| Mesh or data | What belongs there | What must survive transfer |
|---|---|---|
| High-resolution evidence | Primary masses, folds, pores, scanned detail and reference landmarks | Scale, neutral expression, stable correspondence where required |
| Deforming production surface | Mouth rings, flowing lid contours, jaw and cheek loops, flexible shoulders and fingers | Vertex identity for shape targets, joint frame, normal and seam continuity |
| Render representation | Per-tier topology, materials, lashes, mouth interior, eyes, hair, accessories and clothing | Stable face silhouettes, attachment, material boundaries, shading and shadows |
| Physics and contact representation | Skeletal bodies, simplified cloth collision, muscle or tissue proxy, contact markers | Same units and pose timing, controlled offsets, reliable resets |

In the production surface, plan enough loops to roll a lip inward and close an eyelid over a curved eye. Route edges along compression and extension. Keep high-valence poles away from a lip corner or eyelid fold when they pinch in the actual poses. Test open and closed mouth, upper lip lift, broad smile and asymmetric smile before finalizing topology. A perfect quad grid with inadequate direction for stretching will still pinch. Lock triangulation, seam duplication, vertex correspondence and normal handling for every representation that requires them. Validate through a real export and reimport.

If acquired surfaces change topology between expressions, establish a common neutral mesh and register it to each pose. Constrain landmarks and sliding boundaries carefully. A nearest point on the other lip, another eyelid or a tooth can be close in space and anatomically wrong. Reject foldovers and inspect correspondence through the corner of the mouth. Preserve release-specific IDs when transferring detail or corrective deltas.

### Separate skin transport and appearance

Color, roughness, orientation, scattering and displacement answer different questions. Do not paint a permanent studio key, contact shadow or bright catchlight into the base color to repair a lighting error. For capture, controlled polarization and lighting can help separate contributions. Keep response calibration, exposure and camera alignment. Compare the reconstructed model under a light direction omitted from fitting. See [ICT's facial reconstruction work](https://vgl.ict.usc.edu/Research/CFPC/) for a research example.

1. **Macrostructure.** The shape of the orbital rim, cheek, brow, jaw and lips drives low-frequency light and shadow. Rotate a broad light over a neutral surface. If the face becomes hollow in this pass, texture alone cannot restore form.
2. **Mid-scale movement.** Nasolabial folds, cheek compression, eyelid thickness and lip edges move. Put actual silhouette changes in geometry or deformers. Drive local wrinkle normals and roughness by expression or strain. Compare neutral and maximum action to avoid applying both a sculpted fold and its full displacement a second time.
3. **Fine response.** Pores, fine creases and peach fuzz affect broken highlight edges and apparent softness. Use a frequency and filter consistent with projected scale. When a pore spans a fraction of a sample, preserve aggregate roughness instead of amplifying a noisy normal. Check temporal stability on a slow head turn.
4. **Subsurface scattering (SSS).** Model how some light enters, travels and exits nearby, while directional surface response remains distinct. Calibrate profile distances to actual scene units and the adopted skin shader. Compare backlit ear, thicker cheek and protected crease under the same light. Excess diffusion can wash out landmarks, wax a face and bleed across nearby unrelated surfaces. Test thin-region transmission and screen-space limits separately. Do not treat scattering as a uniform red overlay.
5. **Variability.** Use evidence for hue, regional oiliness, small pigment variation, scars, stubble, makeup, sweat and exposure. Check forehead, nose bridge, dry cheek, lip and ear under a moving highlight. A wet character may need water masks and droplets on some areas, not a global reduction in roughness. Review multiple complexions without changing the person to fit a single exposure preset.

A practical sequence is form only, diffuse color without scattering, surface response, scattering, microdetail, then final lighting. Freeze camera and tone mapping during the comparison. Isolate one variable and check a second environment. For shader availability consult the project's documentation and [one example set of shading models](https://dev.epicgames.com/documentation/en-us/unreal-engine/shading-models-in-unreal-engine).

For a missing catchlight or a costly background, isolate [environment reflections and air](19-light-transport-and-atmosphere.md#reflect-the-right-world).

### Eyes and surrounding tissue

Distinguish the visible sclera, iris, pupil, corneal surface, lid rim, wet line, inner corner, lashes and occlusion under the upper lid. The transparent front surface and apparent iris depth require coherent geometry and shading. A simple real-time approximation may use an eye shader with fixed geometry assumptions. Verify the actual mesh, optical center and normal layout. See [Disney Research's eye capture study](https://studios.disneyresearch.com/2014/11/19/high-quality-capture-of-eyes/).

- Move one lamp around a stationary head. A corneal reflection should respond to the light and viewing direction. A painted white dot stays fixed. If two highlights diverge check duplicate reflection layers, wet geometry and separately drawn glints.
- Rotate each eye up, down and sideways. The lid wraps the sphere, follows some vertical gaze and maintains its rim. Verify the wet line at the inner corner, the upper shadow and lower lid contact in profile. A closed eye should have plausible overlap or contact without a visible slice of the globe.
- For fixation, construct a common target in the same world frame as both eye centers. Solve a separate direction per eye. With centers 64 mm apart, a centered target 640 mm ahead of their midpoint requires about arctan(32/640) = 2.86° inward per side in a simplified geometric model. At 3.2 m the angle is about 0.57°. This is a geometry exercise. Account for the rig's calibrated optical and visual axes, offsets and comfortable range.
- Stage gaze by intention. Looking for an approaching train, maintaining a conversation and checking a warning lamp have different targets and dwell times. Use directed changes, eye-head coordination, occasional blinks and purposeful stillness. Avoid a uniform blink timer, continuous random jitter or eyes snapping to the camera when a target crosses behind the head. Let the body turn or break gaze.
- Compare a neutral gaze, near and far targets, fast head motion and eye closure at each tier. A convincing still with an absent lid contact in motion is a failed performance test.

## Build a face that can act

### Distinguish controls from behavior

Use neutral, side-specific actions, in-betweens and combinations. An action vocabulary such as the [Facial Action Coding System](https://www.paulekman.com/facial-action-coding-system/) describes observable facial movement. It can help specify references and tests. An action is not a one-to-one muscle, a universal emotion label, a shader channel or a blendshape name. Do not infer what a person feels from a measured movement.

| Region | Primary driver to try | Important coupling | Break it on purpose |
|---|---|---|---|
| Brow and forehead | Side-specific lift, draw together and lower | Lid opening, temple compression, wrinkle masks | Lift one brow while the eye follows a low target |
| Eye and cheek | Gaze, lid follow, blink, narrow, cheek lift | Curved lid path and cheek volume | Smile during a blink and look downward |
| Nose and upper lip | Nose tension, nostril adjustment, upper-lip lift | Nasal crease and philtrum | Show teeth with one side lifted |
| Jaw, chin and lower lip | Jaw rotation and translation, lip roll, press and protrusion | Teeth, chin compression, mouth corners and neck | Seal both lips with a slightly opened jaw |
| Corners and cheek | Pull, depress, stretch, pucker, puff | Orbicular lip seal and cheek volume | Round vowels into a broad asymmetric smile |
| Tongue, teeth and throat | Jaw-following lower teeth, stable upper teeth, tongue controls and throat accents | Speech, oral cavity, swallowing and head turn | Show a consonant from a low camera at peak jaw opening |

Separate skeletal motion and local shapes. A jaw driver can move the chin and lower teeth together. A facial shape can then roll the lower lip. When a sculpt contains both jaw motion and soft tissue, remove or account for the joint contribution before adding it to a rig that already rotates the jaw. Compare reference, skeleton only, shapes only and combined output. Inspect normals and tangents after deformation, especially on the lips. A correct vertex path with a discontinuous highlight needs a different repair from a torn corner.

### Repair an interaction without losing good poses

The worker can blink. She can smile. When the two overlap, one lid opens by 1.8 mm. Turn off fine maps. Check the neutral eye placement, then individual shapes, intermediate strengths, gaze follow, deformer order and any retarget scale. Determine which layer first moves the lid away from the globe. Reproduce at the first broken frame and the adjacent two frames, then in the export.

A simple two-driver example uses blend parameters b and s in [0,1]. Measure a residual in a common space between the desired combined sculpt and the existing combined pose. Apply a correction scaled by b × s only if both actions actually require it. A 1.8 mm soft-tissue residual at full action contributes 0.72 mm at b = 0.8, s = 0.5 with that weight. Neither individual action changes at the other driver's zero. A nonlinear response may need intermediate target shapes or a different solver. Re-evaluate the actual lid surface. Scalar separation is not a sculpt direction and the eyelid should slide over the eye, not through it.

Test left, right, both, different gaze directions, partial strengths and the release path. Record where the residual lives relative to joints. A post-skin correction applied before a rotating joint needs a space conversion. Correctives used by a premium tier may be absent in a cheaper tier. If closure is essential, preserve a minimal reliable solution when simplifying the rig.

### Speech is coordinated motion

Keep an audio reference with the appropriate rights and a timing sheet. Mark phrase boundaries, stress, breath, pauses and visible consonant closures. Identify visually similar mouth forms (visemes), then adjust them in context. Adjacent sounds influence each other. A single phoneme sequence rarely maps cleanly to a succession of isolated poses at fixed durations.

- Inspect a lip seal for a bilabial sound, a lower lip near upper teeth for a labiodental sound where the language uses it, an open vowel and a rounded transition. In “Brake set,” a closed starting shape can precede audible release. Avoid equating an audio peak to a required lip seal.
- Allow the jaw to carry broad opening, the lips to articulate closure and rounding, the cheeks to follow tension and the tongue to support visible articulation. Follow a real approved take. Preserve meaningful rests. An always-moving mouth looks like another idle system.
- Check the face silently for intelligible intention, audio alone for emphasis, and combined output for synchrony. Compare side and three-quarter views. If all closures lag by a constant amount, inspect clock offsets. If error grows over time inspect timebase conversion and dropped samples. If one word fails inspect segmentation and curve compression.
- For localization, preserve intent and the word that drives the body gesture. Retime the corresponding facial, breath and body accents using the localized take. Check interruption, rapid subtitle changes, silence after buffering, repeated short responses and a return to listening. Do not ask an animator to stretch every line to a single duration.

## Transfer performance with a common clock

### Capture plan and retarget

For motion capture, record camera calibration, timebase, marker or tracking convention, neutral, range of motion, eye directions, isolated facial actions and a short paired take. Keep references for head, torso, hands and held props. Separate the hardware's tracking quality from performance quality. If capture is unavailable, hand-key the same targets. See [Epic's video capture guidance](https://dev.epicgames.com/documentation/metahuman/metahuman-animator-video-capture-guidelines-in-unreal-engine) as one implementation example.

1. Align audio, facial capture, body capture, prop movement and simulation with a shared visible or audible sync event. Preserve source rates, dropped samples, trims and start offsets. Never substitute frame number across different rates. A 24 fps face and 60 Hz game both reach 0.5 s at zero-based indices 12 and 30.
2. Estimate the source neutral. Correct systematic asymmetry and offset only when the evidence supports it. Map source controls to the intended anatomical motion and target's useful range. Preserve separate sides, nonlinear curves and direction. A tracker confidence value is not the smile strength.
3. Solve head motion once. Separate local facial deltas from global head tracking, then combine them with the neck and torso. Match prop axes and grip transforms. Duplicate head rotation commonly appears as a drifting jaw, eye target or ear.
4. Inspect the unsmoothed take, mark invalid spans and filter only where needed. A smooth brow track can still preserve an intentional fast eye motion if processed separately. Compare before and after at the same physical times. Smoothing may shift the intended closure. A tracking dropout needs an explicit hold, repair, blend or reset policy.
5. Clean contacts, re-establish timing and remove clipping. Preserve asymmetry and reaction order. Export the neutral, isolated tests, combined clips and a second take. Check animation compression error at the lips, lids and fingertips. Verify speaker changes and the first frame after a cut.
6. For live input, budget capture, transport, solve, animation graph, simulation, rendering, buffering and presentation. Use a common measured input-to-output clock. Parallel stages can overlap. Check response delay, jitter, late packets, cancellation and a switch to a safe listening pose. Do not equate render frame rate with response time.

Use the [shot and performance worksheet](../templates/shot-and-performance.md) to test time-stamped measurements. The tool compares explicit gaze axes with targets, point separation at known lid or lip markers and event timing. It cannot diagnose an expression from pixels or judge identity. Store the few necessary exported measurements, not a raw performance recording.

### Clean a single line before expanding the library

Suppose the approved lip closure begins at 2.400 s and the exported curve begins at 2.450 s. The offset is 50 ms, equal to three 60 Hz steps. A sound engine reporting an event at 2.400 s may still output audio later. Define whether the reference is in the working timeline, emitted samples or actual playback. Measure a later closure as well. If the later error grows to 100 ms, do not shift the entire track by 50 ms and declare victory. Check resampling and clocks. If the same delay appears only after enabling smoothing, compare filtered with unfiltered data and retime or compensate on the appropriate path.

Review the performance before timing cosmetics. A worker who says “set” before the brake engages may communicate the wrong meaning even when every phoneme matches. Agree the hand event with design, the emphasis with direction and the audible cue with sound. For mechanics, keep a single authority for the brake across all detail tiers.

## Give secondary motion a physical cause

### Muscle, flesh, fat and skin

Work from a skeleton with measured axes, support and joint constraints. Place major muscle volumes with plausible attachment regions. Distinguish moving muscle belly, less extensible tendinous ends, sliding surfaces, compressible pads and overlying skin. The purpose is visible deformation consistent with action, not a claim about a particular person's physiology.

- **Pose response.** Biceps and triceps redistribute the upper-arm shape through flexion. A raised arm changes shoulder and scapular placement. Rig twist and weight distribution first. Add pose-space volume corrections when a reproducible shape is missing. Inspect a combined raise, twist and grip, not just an isolated elbow.
- **Inertial response.** At the same final pose, fast entry may show delayed motion in a soft region. Use a local damped driver, constrained cage or a baked sequence with a measured amplitude and settling interval. Keep attachment zones stable. Do not give the whole torso one spring.
- **Contact response.** A strap presses on the shoulder and creates a bulge nearby. Compare a static loaded pose and an unloaded one. A local corrective can work for a known prop. Varying loads may justify a coarse volumetric or surface proxy with contact. Test pressure release and transitions under clothing. A perfectly simulated hidden patch has little value if the visible jacket never follows it.
- **High-end reference.** An offline muscle, tissue and skin solve can provide approved targets or caches. Check units, rest volumes, attachments, contact pairs, boundary conditions, convergence and render transfer. Compare with held-out motion. For real time consider driven shapes, joints or trained deformation within a validated pose envelope. Use [the physics guide](15-rigging-skinning-and-physics-animation.md#choose-how-to-represent-soft-tissue) for selection, controls and failure cases.

A quick diagnosis uses the same pose entered slowly, entered rapidly and held. A defect in all three suggests shape, skinning or pose correction. A problem only during deceleration points toward dynamics, collision lag or filtering. A sudden discontinuity only after a detail switch points toward state and transfer. Isolate the first failed layer before increasing solver quality.

### Breathing, hair, accessories and fabric

Breathing changes the relation of lower ribs, abdomen, shoulders and clothing. Direct it by effort, posture and speech. A tense pull can change a breath, and listening can be nearly still. Avoid scaling the entire body or cycling a head bob. Integrate the deformation with straps, pins, microphone and collar. Check a pause or line interruption does not snap the chest to neutral.

Build hair in masses, clumps and strands. Set the growth direction at the scalp, hairline, parting, density, temples and brows. Compare roughness, directional highlights, self-shadow and silhouette against a second light. Choose strand rendering, cards, a mesh cap or a combination by shot. A dense groom can fail through temporal noise or memory before polygon count is relevant. Observe what happens where parting exposes the scalp.

Give simulated guide strands stable roots, rest shape, bend, damping and appropriate head or shoulder collision. Watch a rapid turn, stop, hood change, wind reversal and teleport. Check root binding after shape changes. Evaluate loose locks against earrings, glasses and collar. A constrained lock that must never cross a lens may need an authored fallback. Test [groom detail selection](https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-level-of-detail-for-grooms-in-unreal-engine) in the actual product.

Cloth, hair and body can have different update rates. Specify the order for attachment, collision updates, dynamics and render transfer. For an earring caught by a coat, identify the dominant layer. Resolve the conflict with geometry, attachment or simplified one-way coupling before attempting an expensive mutually coupled system. See [garment contacts](16-garment-modeling-and-cloth-simulation.md#design-the-collision-envelope) and [asset acceptance](../templates/character-acceptance.md).

## Keep the person through detail changes

| Tier in this example | Preserve | Candidate simplifications | Reject if |
|---|---|---|---|
| Closest dialogue | Asymmetry, credible eye optics, mouth cavity, articulation, skin response, hand contact and hairline | Bake a fixed body response, reduce unseen garment regions | A contact, lip closure or identity landmark changes under the speaking camera |
| Ordinary play | Face silhouette, gaze direction, lip rhythm, large cloth and body response, contact and authoritative events | Fewer corrective pairs, simplified groom, restricted cloth panels and cheaper scattering | A direction cue disappears or a prop detaches |
| Background | Silhouette, gesture, color identity, gait phase and spacing | Cards or mass shapes, coarse facial cues, authored secondary movement, staggered updates | Identical crowds pulse together or a gameplay-relevant action is lost |

Transition by projected significance and observed cost. Recheck slow zoom, cut, fast turn, photo mode, mirror, split screen, a second actor, the cheapest supported hardware and an interruption during a line. A mirror or photo camera can reveal a representation chosen for another view. Compare settings, displayed frame distribution, cost of facial solve, skinning, simulated guides, cloth, material passes and memory. Keep a simpler version that produces the same game event and stable contacts.

Deliver a character specification with scale and pose references, mesh and rig relationships, maps and color semantics, capture or animation plan, selected physical effects and explicit approximations, the closest shot, a fallback and the first observed error per failed test. For real assets include exports, before/after capture and an untrained or otherwise held-out take. For conceptual work label all outcomes as proposed. A single beauty render, a generic anatomy checklist and a clean weight report each leave different questions unanswered.

## Sources and scope

Vaughan, 3dtotal and Villanueva inform the modeling and export workflow. Williams, Thomas and Johnston, and Stevens and Raybould inform timing, acting and audio. See [specialist sources](../SOURCES.md#specialist-references-beyond-the-book-shelf) for facial capture, eyes, action coding, tissue and engine examples. Ruo, the performance, measurements, tests and tier choices are original exercises. Validate current software and target use through [official documentation](../../game-director/engine/engine-protocol.md).

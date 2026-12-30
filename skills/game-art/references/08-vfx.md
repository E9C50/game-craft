# VFX: Elemental Effects, Impacts and Feedback

[Frameworks](#frameworks) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Estimates](#numbers-and-rules-of-thumb) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

Use this module to design, specify, critique and budget real-time visual effects: element effects (fire, water, smoke, explosions, magic, lightning), hit feedback, telegraphs and ambience. It covers:
- which force an effect shows
- how it is timed and layered
- which technique builds it
- how it stays readable against gameplay
- how it syncs with hit-stop, shake and sound
- what it may cost

It ends in a fill-in VFX spec. Every effect must be an original design. Use other games only as references for principles.

## Key ideas

- **Animate energy, not things.** An effect shows an invisible force (impact, heat, wind, buoyancy) acting on a material. Decide the force and material before the shape (Gilland preface, ch.1).
- **Every abrupt event is an explosion.** Punches, splashes and spell bursts all open with a fast radial burst, brake hard, then settle according to their material (Gilland ch.5).
- **Motion beats texture.** Fast directional particles read as force even with crude sprites (Swink ch.9). Timing and spacing sell weight more than detail does (Williams pp.48–51).
- **Gameplay information first.** Motion is the strongest attention magnet. With no motion, the brightest area wins (Block ch.5, ch.7). An effect that hides a hitbox, a telegraph or the player is a bug.
- **Simplify hard.** A few strong shapes and 2–3 values suggest the element. Cut most natural detail (Gilland ch.3).
- **Controlled chaos.** Stamped repeats look fake. Vary scale, rotation, start frame and timing inside a steady flow (Gilland ch.2–3).
- **Layer with hierarchy.** Use one dominant primary, offset secondaries and a sparse tertiary layer, never three equal layers.
- **Feedback is one event across channels.** Animation, VFX, sound, camera and haptics must imply the same mass, speed and material (Swink ch.9).
- **Contrast is a budget.** Maximum flash, shake and saturation everywhere tires players and leaves no headroom for climaxes (Block ch.2, ch.9). Polish selectively (Swink ch.9).
- **VFX can't rescue weak animation.** Sparks or speed lines over a soft hit make it worse. Fix the anticipation, contact and recoil first (Williams pp.109–110, 292).

## Frameworks

### 1. Force × Material × Obstacles (energy-first)
- **Model:** Effect = driving force × material traits (viscosity, density, buoyancy) × obstacles. Motion follows the path of least resistance. The same rock makes fine spray in water and slow blobs in oatmeal (Gilland preface).
- **Apply:** Write one line naming the force before authoring. In an engine, author the velocity, gravity, drag and noise curves before painting textures (game-specific adaptation). Underneath fire, smoke, water and ribbons, rough in a waving-flag or wave curve. Smooth any kinked trajectory corners (Gilland ch.2, ch.4, ch.6).
- **Scale:** Physics holds at every size, but bigger masses have slower tempo and more detail (Gilland ch.1, ch.3). The same applies to giant creatures (Swink ch.8).
- **Fails when:** The effect is rigid, UI-like feedback (shields, hit markers, area rings). These need exact, consistent shapes.

### 2. Anticipation → Burst → Brake → Dissipation (the timing envelope)
This merges Gilland's explosive-start/material-return model (ch.5) with Williams' anticipation–action–reaction triad (p.285).

| Phase | What happens | Rules |
|---|---|---|
| **Anticipation** | Charge, gather, brief shrink or inward pull | Moves opposite to the release (Williams pp.286–287). Player actions get short or "invisible" anticipation (1–3 frames at 24 fps; Williams pp.295–296). Enemy telegraphs get long, readable anticipation (Williams, game translation). |
| **Burst** | Radial expansion at peak speed; all elements share one spiky silhouette | Starts on frame 0–1 with a steep ease-out. Never a soft start (Gilland ch.3, ch.5). |
| **Brake** | Gravity, drag and air pressure return | Sharp deceleration. Linear expansion reads weak (Gilland ch.5). |
| **Dissipation** | Material identity returns: droplets, rising smoke, settling dust, tumbling debris | Long soft tail whose direction and speed come from the material (Gilland ch.1, ch.5) |

- **Hard vs. soft accents** (Williams pp.305–308): a *hard* accent (gunshot, kick) snaps in and recoils, so the spark pops and rebounds. A *soft* accent (heal, buff) eases in and carries through into a cushion.
- **Fails when:** The effect is steady-state (fog, idle aura, candle). Use looping wave motion instead.

### 3. Shape and silhouette language
- **Shapes carry intensity:** circle < square < triangle. Line directions rank horizontal < vertical < diagonal (Block ch.4). Round, horizontal forms suit heals and calm effects. Sharp diagonal forms suit damage and threats.
- **Edges need value contrast.** An effect with the same value as its background disappears (Block ch.4). Check effects in grayscale.
- **Two-tone blocking:** A bright thick mass against a dark thin mass reads better than a full gradient (Gilland ch.3).
- **Motif hooks:** Derive effect silhouettes from the world's own ornament (brushwork, pottery, architecture) so effects belong to it. Fractal branching links effects to organic forms (Gilland ch.1, ch.3–4). Build an original motif vocabulary rather than borrowing another game's signature shapes.

### 4. Primary / secondary / tertiary layering
| Layer | Role | Content | Rules |
|---|---|---|---|
| **Primary** | The gameplay read: what hit, where, how hard | Flash, core burst, flame body, splash sheet | Strongest contrast. Owns frame 0. Never delayed. |
| **Secondary** | Material identity, overlap | Delayed jet or surge, smoke roll, second blast, shockwave ring | Offset in time (a water jet follows ~0.5 s later; Gilland ch.3). Lower contrast than the primary. |
| **Tertiary** | Life and scale | Sparks, embers, droplets, motes, a few outlier shards | Sparse, with varied lifespans. A few pieces flung far outside the cluster add realism (Gilland ch.1, ch.5). |

- Keep the instant radial primary the same across elements. Branch element identity in the secondary and tertiary layers so hit feedback never waits on looks (game-specific adaptation).
- Layers start and stop at different times, like character overlap (Williams pp.238–242).

### 5. Technique choice
| Technique | Best for | Weak at |
|---|---|---|
| **Flipbook** (hand-authored sprite animation) | Hero shapes, stylized charm, custom timing, locked or 2D cameras (Gilland ch.6) | Orbiting cameras, huge volumes, memory per frame |
| **Particles** | Dense, large, randomized effects, 3D parallax, sparks, debris (Gilland ch.3, ch.6) | Hero silhouettes, unless each particle carries a good flipbook |
| **Shader** (scrolling noise, erosion masks, distortion, dissolve) | Looping fire and water, flowing energy, tearing sheets, cheap variation (game-specific adaptation) | Discrete chunky events. Busy noise hurts readability. |
| **Mesh** (geometry with animated materials) | Slashes, shockwaves, beams, shields, low-poly styles (industry practice) | Soft volumes |

- **Default stack:** A hero flipbook or mesh for the primary, GPU particles for tails, a shader for looping surfaces. Never ship raw presets (Gilland ch.5).
- **Choose by camera and cost.** Gilland favors hand-drawn character in effects (ch. 6). Test authored frames for a controlled camera and procedural systems when you need depth, density or variation. A hybrid can preserve a precise contact pose and vary the debris.

### 6. Polish cohesion (Swink)
- **Five channels:** animation, VFX, SFX, cinematic (shake, hit-stop, FOV kick, slow-mo) and tactile (rumble). Together they imply nine traits: mass, velocity, momentum, material, friction, gravity, shape, elasticity and plasticity (Swink ch.9).
- **Motion outweighs sound, and sound outweighs visuals** as evidence of weight (Swink ch.1). A huge explosion with a limp camera and thin audio still reads light.
- **Harmony:** Keep every channel at the same realistic-to-iconic level. Realism exposes mismatches; iconic styles forgive them (Swink ch.10).

### 7. Contrast and affinity across a game (Block)
- More contrast means more intensity (Block ch.2). Calm zones keep their effects low-contrast so boss effects land.
- Escalate debris direction over a campaign: horizontal early, diagonal mid-game, all three axes at the finale (Block ch.9, digital-games example).
- Saturated yellow is the brightest hue; saturated blue and magenta are dark (Block ch.6). Don't spend yellow on ambience.

## How to do it

### A. Effect design procedure
1. **Job and owner:** State the purpose (confirm a hit, telegraph, mark an area, reward, status, ambience) and the owner (player, ally, enemy or neutral).
2. **Force and material:** Name them (Framework 1). Observe real reference or run simple tests before searching online. Slow-shutter footage shows fire's natural blur (Gilland ch.3–4).
3. **Timing in ms:** Fill each envelope phase. Vocalize the sound to find the rhythm (Gilland preface; Williams pp.53–57).
4. **Rough fast:** Do a loose, time-boxed pass with broad strokes. Gilland's short splash took about one hour (ch.1, ch.3). Test a low-res black-and-white flipbook or grey particle mock in-engine at gameplay distance.
5. **Layers and techniques:** Assign them per Frameworks 4–5.
6. **Value and color:** Use 2–3 value steps and the owner/element color code (section D), then check in grayscale.
7. **Feedback:** Fill the cohesion row (section C).
8. **Variation:** Randomize rotation, scale, start frame, UV offset and spawn interval. Use 2–4 variants for close-up effects (Gilland ch.2, game translation).
9. **Tiers and budget:** Make light, medium and heavy versions, define LODs, and run the worst-case test (section E).
10. **Spec and review:** Fill section F and run the Checklist.

### B. Element recipes

**Fire** (Gilland ch.4)
- **Force:** Hot buoyant air rolls and mushrooms through cooler, water-like air. Fire is a fluid, not serrated triangles. Cool air wraps flames tightly around the fuel.
- **Shape:** Tongues form like holes torn in cloth whipped by a current. Pinched tips detach and vanish in 2–3 frames. Don't hold the volume constant.
- **Loop:** A smooth flag cycle; six frames is a workable stylized minimum. In an engine, use panning noise with a hole-erosion mask and two copies offset in speed (game translation).
- **Embers:** Most ride the current in arcs; a few dart sideways like tiny rockets.
- **Smoke:** Clean fuel burns blue and nearly smokeless. Wood or rubber gives heavy soot.
- **Fails for:** Pressurized jets (thrusters, torches), which are directional streams.

**Water: splashes, ripples, waves** (Gilland ch.2–3)
- **Primary on impact:** a *bowl* (round or spinning impactor), a *sheet* (flat face) or a *spray* (jagged, fast or glancing).
- **Secondary from the collapsing cavity:** a *jet* (narrow column), a *surge* (heavy mass) or a *boil* (a resurfacing air dome).
- **The impactor sets the balance:**
  - Small piercing objects: small primary, strong jet.
  - Wide flat slams: big primary.
  - Buoyant objects: primary only.
  - Waterlogged, heavy objects: huge delayed surge.
- **Sequence:**
  1. Radial frames 0–2.
  2. The sheet tears into lace and droplet strings over ~1 s, with tears running *along* the outward force lines.
  3. The secondary arrives ~0.5 s after impact.
  4. Rings and 1–2 after-splashes close it out.
- **Waves:** swells → spilling or plunging breakers → tumbling foam → overlapping shore surges. Foam traces the seabed. Use mismatched wave speeds for chop.
- **Water is mostly reflection.** Suggest it with highlights, not pigment.
- **Kit:** Build big splashes from a small kit (Gilland's example uses four frames) layered with staggered timing and scale. Flip the boil 180° to get an underwater air pocket. Keep wakes as separate loops.

**Smoke, dust, steam** (Gilland ch.1, ch.4)
| | Smoke | Dust | Steam |
|---|---|---|---|
| Made of | Soot in hot air | Heavy particles | Hot vapor |
| Motion | Rises | Brief lift, then falls and settles | Rises fast |
| Lifetime | Longest | Medium | Shortest |
| Engine curve (translation) | Negative gravity, curl noise, slow growth, long fade | Positive gravity, drag | Fast rise, quick dissolve |

- One puff atlas can serve all three; the difference is in the curves. Identical curves give unreadable grey puffs.

**Explosions** (Gilland ch.5)
- **Sequence.** Build tension, expand rapidly from the point of contact, slow into a readable silhouette, then let smoke and debris settle. Keep the focus local. Check multiple simultaneous blasts.
- **Style dial:** Realistic expansion takes 3–30 frames depending on scale. Cartoony expansion takes 1 frame, with the mushroom by frame 2.
- **Material resolve:** Dust falls, smoke rises, debris tumbles.

**Magic and energy** (Gilland ch.6; Block ch.9)
- **Physics:** Invent the magic's own physics with the art lead and keep it consistent, so players learn its rules.
- **Density:** Keep it sparse. Mix four sparkle behaviors (swell, spinning twinkle, flutter, instant wink) with varied lifespans.
- **Mid-trail physics switch:** Cruising gives drips; turning or dashing gives spray, curls and bubbles. Drive the switch from speed or path curvature (game translation).
- **Identity:** Give each magic school an original shape signature (Framework 3) and teach its meaning early (Block ch.9).

**Lightning** (sources thin; mostly industry practice)
- **Path:** Fractal branching, one dominant bolt with a few thinning branches (branching: Gilland ch.1).
- **Timing.** Reveal the main bolt on contact. Fade to an afterglow without repeated full-field brightness changes. Use shape and a local impact accent for energy.
- **Telegraph:** For telegraphed strikes, show a ground marker or crawling leader during anticipation. (industry practice)
- **Color:** Keep the core near-white and put the color in the glow, so the bolt reads on any background. (industry practice)

**Impacts and hits** (Gilland ch.5; Swink ch.9; Williams pp.108–110, 292)
- **Frame 0:** a radial spark pointed along the hit direction, plus a flash on the target. This is the shared primary.
- **Then:** a material secondary, such as sparks for metal, chips for stone, splash for water or embers for fire.
- **Weight tiers.** Vary silhouette size, direction, decay and sound. Keep camera motion optional. Check the maximum number of overlapping events.
- **Smears:** Draw a smear inside the active animation frame instead of adding speed lines over a weak pose.

### C. Hit feedback and juice coordination
Coordinate with [game feel](../../game-design/references/07-game-feel.md). A visible reaction must start within ~100 ms of input or causality breaks (Swink ch.2, ch.17).

| Time | Animation | VFX | SFX | Camera | Haptics |
|---|---|---|---|---|---|
| Impact (t=0) | Confirm contact in the pose | Local spark or silhouette accent. Check stacked effects and reduced-flash settings | Sync the transient to contact and verify playback delay | Optional short directional movement with a reduced-motion setting | Optional pulse |
| Hit-stop | Bodies held, pushed past the target | Spark keeps animating; a frozen spark looks dead (industry practice) | Tail | Small shake | — |
| Release | Recoil, hard-accent rebound | Material secondary, ring | Debris | Fast decay | Fade |
| Dissipation | Recovery, overlap settle | Smoke and dust fade by material | — | Stable | — |

- **Hit-stop:** Swink gives ~20 ms as an example (ch.9). Williams' game translation suggests ~2–4 / 4–7 / 6–12 frames at 60 fps for light / medium / heavy hits. Use short stops for rapid light hits and long ones for rare heavy hits. Tune by feel.
- **Flashing and motion.** Prefer local shape and directional changes over intense flashes. Test the composite image in the worst overlapping scene, including red transitions, screen area, luminance change and every rolling one-second interval. Include default and reduced-effects settings. Use [Xbox Accessibility Guideline 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118) and the applicable release requirements. [W3C’s flash guidance](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) describes a web criterion. A frame count or a toggle alone cannot establish game safety.
- **Shake:** Reserve it for real tension (Block ch.7) and scale it to mass. Offer a toggle (industry practice). Heavy shake on a floaty, skating character breaks harmony (Swink ch.9, ch.19).
- **Cohesion audit:** Make one row per player action and one column per channel. Toggle each cue on and off to confirm they agree (Swink ch.9).
- **Failure effects:** Polish fail and death effects so they entertain and soften frustration (Swink ch.17).

### D. Readability, value blocking, color coding
1. **Rank information:** player and threats > telegraphs > pickups and interactables > decorative effects. A lower rank never out-moves or out-brightens a higher one (Block ch.5, ch.7).
2. **Grayscale pass:** Signal effects separate from the background by value. Keep ambient effects in a compressed band (~1/3 of the gray scale for low intensity; Block ch.5).
3. **Durations:** A telegraph needs ~250 ms to read; beats under ~167 ms get missed (Williams pp.283, 305). Enemy telegraphs stay long; player effects stay snappy (Williams, game translation).
4. **Color code by owner and element:** For example, use one hue family for allies, a contrasting one for enemies, and one hue per element. Teach the code in the first level and never break it (Block ch.1, ch.9). Pair every hue code with shape and value differences for color-blind players (game accessibility practice).
5. **Coverage:** Effects fade or thin near characters and hitboxes. Area effects get a clear edge and a subdued interior (industry practice).
6. **Density:** Fewer, higher-contrast particles beat sparkle fog (Gilland ch.6). No star-spam on trivial actions (Swink ch.9).
7. **Crowds:** Dim other players' and allies' effects relative to your own and to enemy threats (industry practice).

### E. Performance budgets (principles)
- **Overdraw:** Stacked translucent quads redraw the same pixels, and screen-filling effects near the camera cost most. Trim quads to their visible content. Prefer fewer, more opaque, well-shaped particles (real-time rendering practice).
- **Counts:** Set per-effect and per-scene caps by profiling on the minimum target hardware. Don't borrow another project's numbers. Gilland's ~24 drawn droplets suggesting thousands (ch.3) is the art-side version of the same economy.
- **Textures:** Use shared atlases, one puff sheet for smoke, dust and steam, and channel-packed masks for shape, heat and alpha. Flipbooks at ~12–15 fps save frames (Gilland ch.3, game translation).
- **Scalability:** Use distance LODs, off-screen culling, quality presets, and spawn limits when effects overlap. Profile the worst real moment, such as a boss plus a full party, not one effect in an empty room (industry practice).
- **Engine setup:** Sorting, soft particles and GPU simulation vary by engine. Check official engine docs and [12-materials-pbr-and-tech-art.md](12-materials-pbr-and-tech-art.md).

### F. VFX spec template

| Field | Entry |
|---|---|
| Effect ID / name | |
| Gameplay purpose | hit confirm / telegraph / area / reward / status / ambient |
| Trigger and attach point | |
| Owner and color code | player / ally / enemy / neutral; hue family + shape cue |
| Element and material | |
| Driving force (one line) | |
| Timing (ms) | anticipation __ / burst __ / brake __ / dissipation __ / loops? |
| Accent | hard (recoil) / soft (carry-through) |
| Primary layer | shape, technique, value |
| Secondary layer | shape, technique, delay |
| Tertiary layer | detail, count range, lifespan variance |
| Shape language | circle / square / triangle; line direction; original motif hook |
| Value / color ramp | 2–3 values; swatches |
| Coverage limit | max size; must-not-obscure (player, hitboxes, telegraphs, UI) |
| Coupled feedback | SFX, hit-stop frames, shake amplitude and duration, rumble, light |
| Weight tiers | light / medium / heavy differences |
| Variation | randomized parameters, number of variants |
| Camera | distance, angle, 2D/3D, locked or orbiting |
| Budget | max particles, atlas and size, overdraw class, LOD rules |
| Accessibility | flash limit, shake toggle, color-blind-safe cue |
| Style track | pixel 2D / HD-2D / low-poly / AAA notes |
| Acceptance tests | grayscale read; readable at gameplay distance; worst-case perf; cue toggles agree |

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Hit feels mushy | Cue arrives after contact or lacks a clear direction | Sync the pose, local shape accent, sound and optional haptic signal. Retest during a crowd fight |
| Big explosion feels light | Tempo too fast for its scale; weak audio and camera | Slow the tail and smoke roll; heavier sound and camera response (Gilland ch.1; Swink ch.1, ch.8) |
| Looks stamped or fake | Identical copies, symmetry, synced loops | Randomize; add outliers; mismatched wave speeds (Gilland ch.2, ch.5) |
| Fire looks stiff | Serrated triangles, held volume | Buoyant rolls on a flag curve, fast tip vanish, two ember types (Gilland ch.4) |
| Grey puffs all look alike | Shared curves | Split by buoyancy, gravity and lifetime (Gilland ch.1) |
| Splash looks wrong | Primary/secondary don't match the impactor; tears cross the flow | Profile the impactor; tear along force lines; delay the secondary (Gilland ch.3) |
| Players miss telegraphs | Ambient effects brighter or busier than the telegraph; telegraph too short | Re-rank information; subdue ambience; telegraph ≥ ~250 ms (Block ch.5, ch.7; Williams p.305) |
| Enemies vanish in big fights | Overdraw clutter; loud ally effects | Coverage limits, fade near characters, dim others' effects (industry practice) |
| Magic looks muddy | Too dense, low per-particle contrast | Cut the count, raise contrast, vary lifespans (Gilland ch.6) |
| Effects feel off-style | Abstraction mismatch with the art and physics | Match the realistic/iconic level; use world motifs (Swink ch.10; Gilland ch.3) |
| Frame drops in combat | Stacked quads near the camera; uncapped spawns | Trim, cap, LOD, worst-case profiling (industry practice) |
| Strobing during pans | Low-rate stepped flipbook on a smoothly moving camera | Full-rate playback for fast-moving effects (Williams pp.91, 379) |
| Game feels loud and tiring | Peak contrast, shake and flash everywhere | Reserve peaks; plan intensity per zone (Block ch.2, ch.9) |

## Checklist

- [ ] Purpose, owner and driving force each stated in one line
- [ ] Timing in ms; burst on frame 0–1; hard brake; material-specific dissipation
- [ ] Player effects snappy; enemy telegraphs ≥ ~250 ms
- [ ] One dominant primary; offset secondary; sparse tertiary with varied lifespans
- [ ] Silhouette and grayscale read hold at gameplay distance and resolution
- [ ] Shape language matches meaning and the world's original motifs
- [ ] Owner/element color code followed and backed by shape or value
- [ ] Never hides the player, hitboxes, telegraphs or critical UI
- [ ] Randomized; no visible loop sync or stamped copies
- [ ] Fluids morph freely; fire tips vanish fast; smoke, dust and steam diverge
- [ ] Cohesion row filled; all channels agree; weight tiers scale together
- [ ] Flash rate and shake respect accessibility options
- [ ] Budget set; worst-case scene profiled on minimum hardware; LODs defined
- [ ] Atlases shared, quads trimmed, no raw presets
- [ ] Spec filled and stored with the asset

## Numbers and rules of thumb

All values are heuristics. Gilland's frame counts assume 24 fps (1 frame ≈ 42 ms). Convert by milliseconds, not raw frame counts (game-specific adaptation).

| Rule | Value | Source |
|---|---|---|
| Effect drawing cadence | 1/12 s per drawing; flipbooks ~12–15 fps (translation) | Gilland ch.3 |
| Stylized fire loop | ≥6 frames | Gilland ch.4 |
| Flame-tip vanish | 2–3 frames | Gilland ch.4 |
| Splash sheet breakup / secondary delay | ~1 s / ~0.5 s | Gilland ch.3 |
| Readable after-splashes | 1–2 | Gilland ch.3 |
| Detail economy | ~24 drawn droplets max; cut ~80% of natural detail | Gilland ch.3 |
| Blast expansion | 3–30 frames realistic; 1 frame cartoony | Gilland ch.5 |
| Exaggerated blast | Short anticipation, rapid expansion and a restrained tail. Preserve the next decision | Game adaptation of Gilland ch. 5 |
| Contact accent | Prefer a short local silhouette change that survives reduced effects | Gameplay example |
| Value steps | 2 tones (2–3-step ramp) | Gilland ch.3 |
| Hit-stop | ~20 ms example; 2–4 / 4–7 / 6–12 frames at 60 fps (translation) | Swink ch.9; Williams |
| Visible response | ≤ ~100 ms | Swink ch.2, ch.17 |
| Readable beat | ~250 ms; under ~167 ms is missed | Williams pp.283, 305 |
| Invisible anticipation | 1–3 frames at 24 fps | Williams pp.295–296 |
| Low-intensity value band | ~1/3 of the gray scale | Block ch.5 |
| Flash review | Check area, frequency, contrast and saturated red on the combined output. Follow the applicable method | XAG 118 and platform guidance |

## Genre notes

| Genre | Guidance |
|---|---|
| Fighting / competitive / MOBA | Frame-0 radial hit confirm, 2-tone values, sparse magic, fast fades that keep hitboxes clear (game-specific adaptation). Strict team colors. |
| Action / bullet hell | Enemy projectiles get the most consistent, highest-contrast shapes. Player effects dim in dense moments (industry practice). |
| Shooter | Treat muzzle flash, tracer and impact as one unit with material secondaries, paired with bass-heavy sound, decals and shake (Swink ch.9). |
| Platformer | Small directional landing and jump puffs that never hide the next platform (Swink ch.9, ch.13). |
| Horror | Sparse effects. Darkness and glare hide the subject while audio carries dread (Block ch.5). Bright effects are reserved for shocks. |
| Fantasy / RPG | One original shape and physics signature per magic school, taught early. Sparse, varied sparkles (Gilland ch.6; Block ch.9). |
| Mobile / low spec | 6-frame fire, 2-tone ramps, small reusable splash kit, one reused ripple ring (Gilland ch.3–4, translation). Bolder values for small screens. |

### Style tracks
| Track | Guidance |
|---|---|
| **Pixel 2D** ([pixel-2d](../styles/pixel-2d.md)) | Straight-ahead hand-drawn flipbooks at the sprites' pixel scale. Limited 2–3 value ramps. Hard edges or dithering instead of soft alpha. No rotation or scaling that breaks the grid (industry practice). Cartoony blast timing suits it. Smears go inside frames (Williams pp.108–110). |
| **HD-2D** ([hd-2d](../styles/hd-2d.md)) | Pixel flipbooks for character-scale effects. Effects cast light into the 3D diorama, with bloom and depth of field. Ambience can be soft 3D particles. Keep gameplay-critical effects crisp so they survive post-processing (industry practice). |
| **Low-poly 3D** ([low-poly-3d](../styles/low-poly-3d.md)) | Mesh effects with flat or banded shading, solid shapes, minimal alpha, punchy stepped timing and geometric world motifs. Overdraw stays naturally low (industry practice; simplification: Gilland ch.3). |
| **AAA 3D** ([aaa-3d](../styles/aaa-3d.md)) | Hybrid stacks of baked-simulation flipbooks, lit and volumetric particles and GPU debris (industry practice). Realism needs outliers, overlapping secondaries and natural blur (Gilland ch.4–5), and raises expectations across all channels (Swink ch.10). Readability still beats spectacle. |

## Pitfalls

- Animating shapes instead of forces (Gilland preface). Tight, overworked roughs make stiff fluids (Gilland ch.3–4).
- Tracing noisy photo detail, which hurts readability and budget (Gilland ch.3). Shipping raw presets (Gilland ch.5).
- Using sparks and speed lines to hide weak animation (Williams pp.109–110).
- Ambient motion or yellow accents stealing attention from threats (Block ch.6–7).
- Coding team or element by hue alone. Shake and flash with no toggles (industry practice).
- Particle spam on trivial actions, which buries the meaningful feedback (Swink ch.9).
- Profiling single effects instead of the worst-case scene (industry practice).
- Copying another game's signature effect shapes. Borrow the principle and design an original motif.

## Related modules

- [07-animation.md](07-animation.md): anticipation, smears, timing and spacing of the bodies effects attach to
- [04-gameplay-readability.md](04-gameplay-readability.md): value hierarchy, silhouettes, color coding
- [12-materials-pbr-and-tech-art.md](12-materials-pbr-and-tech-art.md): shaders, atlases, LODs, budgets
- [../../game-design/references/07-game-feel.md](../../game-design/references/07-game-feel.md): input response, hit-stop and shake tuning
- Style tracks: [pixel-2d](../styles/pixel-2d.md), [hd-2d](../styles/hd-2d.md), [low-poly-3d](../styles/low-poly-3d.md), [aaa-3d](../styles/aaa-3d.md)

## Sources

- Joseph Gilland, *Elemental Magic, Volume II: The Technique of Special Effects Animation* (Focal Press, 2012). Primary source. Chapters: ch.1 energy, ch.2 waves, ch.3 water, ch.4 fire/smoke, ch.5 explosions, ch.6 magic. Real-time adaptations in this guide are practical game examples.
- Steve Swink, *Game Feel: A Game Designer's Guide to Virtual Sensation* (Morgan Kaufmann, 2008).
- Richard Williams, *The Animator's Survival Kit*, Expanded Edition (Faber & Faber, 2009). Cited by page.
- Bruce Block, *The Visual Story*, 3rd ed. (Routledge, 2021).

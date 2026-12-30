# Game Feel and Controls

[Frameworks](#frameworks) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Estimates](#numbers-and-rules-of-thumb) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

Use this module whenever a request touches how the game *feels in the hands*: designing or reviewing a character controller, tuning movement, jumps, cameras or vehicles, making hits land with weight, or diagnosing complaints like "floaty", "sluggish", "slippery", "unfair jump" or "weak hits". It gives the agent a shared vocabulary (input → response → context → polish → metaphor → rules), hard responsiveness thresholds, a repeatable tuning procedure built around a test gym and live parameters, and a fill-in **Feel spec** template so every controller ships with explicit, unit-bearing numbers. Feel targets must be original: describe them with physical metaphors ("a hockey puck on ice", "a wrecking ball"), and use other games only to illustrate principles, never as a spec to clone.

## Key ideas

1. **Game feel = real-time control of a virtual object in simulated space, emphasized by polish** (Swink ch.1). Remove any of the three and you get a different, weaker kind of experience; diagnose which one is missing.
2. **Measure the response chain.** Trace the physical input, acceptance, first visible or audible reaction and the later gameplay result. Swink’s historical timing examples (chs. 2 and 17) are useful comparisons. Establish the acceptable range on the target input device, display, frame pacing and action.
3. **Engineer perception, not physics.** Real gravity feels floaty; good controllers use hacks such as faster falling, early-release jump cuts and speed caps (Swink ch.13, ch.15). Do not "fix" them toward realism.
4. **Tune ratios before absolutes**: walk:run, ground:air acceleration, rise:fall gravity, forward:side friction (Swink ch.7, ch.17). Absolute values change with scale; ratios carry the character.
5. **Numbers alone don't define feel.** The same values feel different under different level spacing, camera, sound and art (Swink ch.5). Tune controller, camera and test geometry together.
6. **Lock the 3Cs (Character, Camera, Controls) early.** They anchor level metrics, combat, AI and animation; changing them late cascades into rework (Rogers Level 5; Hodent ch.12).
7. **Feedback must be immediate and multi-channel.** Every valid action gets an instant response in at least two senses, and blocked actions say *why* (Hodent ch.11; Stevens & Raybould ch.6, ch.8).
8. **Motion outweighs sound, and sound outweighs visuals** as evidence of weight and material. One contradiction (heavy hit, thin "tick" sound) breaks the illusion (Swink ch.1, ch.9).
9. **Animation must never hold input hostage.** Long uninterruptible startup animations kill control. Front-load the reaction and save the flourish for the end (Swink ch.4; Rogers Level 7; Hodent ch.12).
10. **It must be fun in an empty room.** If moving around with no goals isn't pleasant, rules and content won't rescue it (Swink ch.17; Hodent ch.12).
11. **Feel is only as good as its least consistent element.** Physics, collisions, art, audio and damage values must sit at the same level of abstraction (Swink ch.10, ch.17 "harmony").

## Frameworks

### 1. The six-element feel stack (Swink ch.5–11)
Work through these in order when you specify, review or reverse-engineer a controller. Each element has measurable "hard" metrics and playtested "soft" ones (floatiness, weight, fun).

| Element | What it covers | Main knobs | Typical failure |
|---|---|---|---|
| **Input** | Device and how its signal is read | Buttons vs analog, axes, dead zones, response curves, chords, mutual exclusions, physical spring/travel | Sweeping gestures mapped to a single binary outcome; tuned on keyboard, shipped on a gamepad |
| **Response** | How input changes the simulation over time | ADSR envelopes, max speeds, gravity, states (ground/air/slide), frame of reference (character-, camera- or world-relative) | Flat startup ramp (feels laggy); accidental speed spike; ambiguous states |
| **Context** | The space the avatar moves through | Level spacing in body units, obstacle density, open vs tight spaces, collision friction (slippery, rigid, sticky) | Tuned on a flat plane; speed unreadable in empty terrain |
| **Polish** | Non-simulated cues that sell physical traits | Animation, VFX, SFX, camera effects (shake, FOV kick, hitstop), haptics | Cues contradict each other or the physics; particle spam |
| **Metaphor** | What the object *is* and how realistic it looks | Representation (car, cat, blob) × treatment (realistic / iconic / abstract) | Realistic art triggers brittle expectations the physics can't meet |
| **Rules** | Goals and values that direct attention to motion | Goals, timers, collectibles, risk/reward, HP and damage ratios that encode mass | Rules reward tedious motion instead of the best-feeling verbs |

**When it fails:** the stack is a lens, not a recipe. It won't tell you *which* feel to aim for; that comes from the experience goal and the chosen metaphor.

### 2. ADSR response envelopes (Swink ch.7)
Plot any input-driven parameter (speed, turn rate, camera yaw) over time like a synth note:
- **Attack**: time from press to full value. A short curved attack feels crisp; a zero attack feels stiff or twitchy; a long attack with a *big initial jump* feels loose but still responsive; a long attack with a *flat start* feels laggy.
- **Decay**: overshoot above the sustain value. On movement this is almost always a bug (it rewards button mashing).
- **Sustain**: the held cap (max speed, terminal velocity).
- **Release**: time back to zero after letting go. Mirror the attack for cohesive looseness, or make it near-zero for precision.

**Apply the timing model.** Record attack and release times separately from the first visible response. For authored motion inspect startup poses. A deliberate wind-up can still acknowledge the command immediately. Check both normal and interrupted actions.

### 3. Sensitivity matrix: input × response (Swink ch.7)
| | Low response complexity | High response complexity |
|---|---|---|
| **Low input sensitivity** (buttons) | Stiff, precise, deliberate (grid movers) | Expressive curves squeezed from buttons via physics, hold-duration and chords (classic platformers) |
| **High input sensitivity** (stick, mouse) | Snappy, easy to learn, little sense of mass (raw cursor or mouselook) | Deepest, most fluid and embodied, but costliest to tune |

Use it to decide how much depth the controller can carry and how long tuning will take.

### 4. The 3Cs (Rogers Level 5–7; Hodent ch.12)
- **Character:** gameplay role drives the silhouette. Use the avatar's body as the world's measuring unit for heights, gaps, reach and speed. Rogers prefers a torso-centred collision anchor over head or feet.
- **Camera:** pick a type to suit the genre (follow, fixed, side-scrolling, top-down, first-person). Ease camera motion ("hydraulics"), give a one-button recenter, and never lose sight of the hero.
- **Controls:** map by ergonomics, theme and space. Fast actions go on easy-to-hit inputs (Rogers suggests triggers), slow ones on weaker inputs. Pick **one** relative-control scheme for the whole game. Rogers favours character-relative; current 3D free-camera games almost always default to camera-relative (industry practice). The rule that holds either way: never switch schemes mid-game.

### 5. Seven principles of game feel (Swink ch.17)
A review rubric: predictable results · prompt, consistent response · easy but deep · novelty · appealing response (including failure) · organic motion (arcs, not linear steps) · harmony. Together they produce **ownership**, where players improvise with the controls. If a prototype feels wrong but no number is obviously off, also ask which of Swink's five experiences is failing: pleasure of control, skill learning, extension of the senses, identity transfer into the avatar, or a coherent physical reality (Swink ch.1).

### 6. Top-down vs bottom-up simulation (Swink ch.15–16, ch.19)
- **Top-down (bespoke):** simulate only what's needed and add explicit hacks. Gives tight, predictable control and fewer bugs. Default for characters.
- **Bottom-up (generic rigidbody/ragdoll):** unified physics gives emergent fun and entertaining crashes, at the cost of harder tuning and exploits. Suits vehicles, sandboxes and physics toys.
- When several movement modes coexist (run, swim, glide), they must share consistent world laws ("crossover sensation") or the game feels stitched together.

## How to do it

### A. Feel tuning procedure (gym + live parameters + recording)
1. **Set the feel target.** One physical metaphor (e.g., "nimble acrobat on dry stone") plus a treatment level. Default to iconic unless production can sustain realism (Swink ch.10, ch.17).
2. **Build the gym first.** A non-shipping level with varied heights, gaps in body units, slopes beyond production extremes, corners, ceilings, moving platforms and dummies (Swink ch.19 "gameplay garden"; Rogers Level 9 "Playground"/"Combat Arena"; Hodent ch.12). Use a proxy capsule so art doesn't bias tuning.
3. **Expose every parameter live**: sliders editable while playing, no recompile, with savable presets for instant A/B comparison (Swink ch.18). Keep values in data, not code (Rogers Level 5).
4. **Establish a baseline first.** Record hardware, controller, display mode, frame pacing and repeated input-to-display measurements. Compare typical and slow samples with the project target. A 60 Hz example has a 16.67 ms frame interval, before other pipeline delays.
5. **Shape envelopes, then ratios, then absolutes.** Try extreme values to find the edges (Swink ch.7).
6. **Add perception hacks and assists** (§C) (Swink ch.13, ch.15).
7. **Co-tune camera and spacing**, and record the derived level metrics.
8. **Instrument and record.** Add a per-frame on-screen log of input edges, state flags and events, and record sessions with an input overlay (Swink ch.5; Hodent ch.14). "Pressed 4 frames after leaving the ledge" is fixable; "feels off" isn't.
9. **Watch fresh testers silently.** Separate learnable challenge from interference. Overshoot means too sensitive, undershoot too stiff (Hodent ch.3, ch.14). The team's trained hands hide problems (Hodent ch.2).
10. **Layer polish** (§E–F), toggling each cue to confirm it sells the same physical traits.
11. **Lock the Feel spec** before final art and level production (Hodent ch.16; Rogers Level 5). Re-test with novices (clarity) and experts (depth, exploits) (Swink ch.17).

### B. Feel spec template (deliverable)
Fill one per controllable character or vehicle. Express distances in **body units** (BU = avatar height or width; state which) and also in engine units. Times are in seconds or milliseconds, with frames at the target rate noted in brackets. Every value gets a "why".

```markdown
# Feel spec: <character name>   v<version>   target fps: <60>
Feel metaphor: <e.g., "springy acrobat, light on her feet">   Treatment: <realistic | iconic | abstract>
Body unit (BU): <height = 1.8 m | width = 0.6 m>   Control frame: <camera-relative | character-relative>
Input devices: <gamepad, KB+M, touch>   Simulation: <top-down bespoke | physics-driven>
```

| Group | Parameter | Value | Unit | Why / notes |
|---|---|---|---|---|
| **Responsiveness** | Input → first visible change | | ms and frames at a named rate | Measured distribution and project limit |
| | Max uninterruptible lockout (movement) | | ms | ≤100–150 ms unless the player chose it |
| **Ground move** | Walk max speed | | BU/s | |
| | Run/sprint max speed | | BU/s | walk:run ratio = |
| | Time to max speed (attack) | | s | curve: linear / ease-out / jump-start |
| | Time to stop from max (release) | | s | 0 = precise; long = slippery |
| | Turnaround (reversal) time / skid threshold | | s / deg | |
| | Analog dead zone / response curve | | % / exponent | inner dead zone, outer saturation |
| | Slope limits: slows / max climbable / forced slide | | deg | |
| **Air** | Air acceleration | | ratio of ground | |
| | Air max horizontal speed | | BU/s | |
| | Air drag / release | | s | |
| **Jump** | Max jump height (held) | | BU | |
| | Min jump height (tap) | | BU | min:max ratio = |
| | Time to apex | | s | derive gravity + launch velocity |
| | Rise gravity (derived) | | BU/s² | g = 2h / t² |
| | Launch velocity (derived) | | BU/s | v = 2h / t |
| | Fall gravity multiplier | | × rise gravity | typical 2–3× |
| | Jump-cut on early release | | velocity multiplier or clamp | |
| | Apex hang (low-gravity band near apex) | | BU/s threshold, × gravity | industry practice |
| | Terminal fall velocity | | BU/s | |
| | Max jump distance at run speed | | BU | gives level metrics |
| | Extra jumps (double/wall) and timing window | | count / ms | Rogers: double jump before apex |
| **Assists** | Coyote time | | ms (frames) | industry practice |
| | Jump input buffer | | ms (frames) | industry practice |
| | Ledge/corner correction | | BU | industry practice |
| | Hurtbox vs visual size | | % of sprite/mesh | smaller = forgiving |
| **Landing** | Landing recovery (control lock) | | ms | ~0 for "sticky" landing |
| | Landing squash / camera dip | | % / BU | |
| **Camera** | Type & distance / FOV | | BU / deg | |
| | Horizontal dead zone | | % screen width | |
| | Vertical dead zone / jump cushion | | % screen height | avoid tracking every jump |
| | Look-ahead in move direction | | BU | industry practice |
| | Follow damping (catch-up time) | | s | |
| | Recenter input & time | | button / s | |
| **Combat** | Attack startup / active / recovery | | ms (frames) | |
| | Cancel windows (into dodge/jump) | | ms | |
| | Combo link window | | ms | Rogers ~1 s |
| | Hitstop: light / heavy | | ms (frames) | |
| | Screen shake: amplitude / duration / falloff | | BU or deg / ms | |
| | Knockback distance: light / heavy | | BU | |
| | Dodge distance / invulnerability window | | BU / ms | must clear max enemy reach |
| **Haptics** | Rumble per event (strength / duration) | | 0–1 / ms | |
| **Accessibility** | Shake scale, remap, hold/toggle, sensitivity | | on/off, range | industry practice |

Add a **polish matrix** (Swink ch.9), one row per action:

| Action | Animation | VFX | SFX | Camera | Haptic | Physical trait sold |
|---|---|---|---|---|---|---|
| Jump | anticipation ≤2 frames, stretch | dust puff | light whoosh | — | — | light, springy |
| Land (hard) | squash, recover | dust ring | thud tiered by fall speed | small dip | short pulse | mass, gravity |

Finish with the **level metrics handoff**: max jump height, max gap, safe standard gap, minimum platform width, corridor width (see [08-level-design.md](08-level-design.md)).

### C. Movement and jump tuning recipe
1. **Ground first.** Set run speed relative to the camera view and enemy pace. Rogers suggests average enemies move slightly *slower* than the player's run (Rogers Level 11). Snappy characters reach top speed in a fraction of a second; Swink's organic cube test used ~0.25 s (ch.7). Release is short for precision and longer for momentum.
2. **Reversal.** Instant (precision) or skid (weight). Above a sharp angle threshold, trigger a distinct skid state rather than a slow blend (Swink ch.15).
3. **Jump from height and time, not raw gravity.** Pick max height (BU) and time to apex, derive gravity and launch velocity, then add a **fall multiplier**: ~2× (3D example) to ~3× (2D example) after the apex (Swink ch.13, ch.15). Rogers' jump: instant launch with tiny anticipation → brisk rise → snappy fall → "sticky" landing with no slide (Rogers Level 5).
4. **Variable height.** On early release, cut or clamp upward velocity to a fixed low value so the arc tail stays smooth. A tap gives a small hop and a full hold the maximum; Swink's classic example spans ~1.5 to 5 tiles (Swink ch.13).
5. **Caps and resets.** Clamp horizontal and fall speed. Zero vertical velocity on floor *and* ceiling contact. Keep wall sides near-frictionless so corners don't snag (Swink ch.13, ch.15).
6. **Air control** well below ground acceleration keeps momentum but allows landing corrections (Swink ch.13; Hodent ch.11 lists it as forgiveness).
7. **Forgiveness assists (industry practice; Swink's logs show the need).** Swink's watcher example caught a jump pressed ~57 ms after leaving a ledge (ch.5). Modern controllers add:
   - **Coyote time:** allow a ground jump for a short grace window after leaving a ledge.
   - **Jump buffering:** remember a jump press shortly before landing and fire it on touchdown.
   - **Corner correction:** nudge the avatar around ledge or ceiling corners it barely clips.
   - **Apex hang:** briefly reduce gravity near the apex while jump is held, for readable aiming.
   These sit alongside Hodent's forgiving hurtboxes and ledge forgiveness (ch.11). Keep them invisible. If players notice an assist, it's too big.
8. **Special moves for 3D.** Pair variable jumps with fixed-trajectory special jumps so depth judgment stays predictable, and add a drop shadow under airborne characters (Swink ch.15; Rogers Level 5).
9. **Combos and simultaneous presses.** Never resolve near-simultaneous buttons by raw millisecond order. Use priority rules or a short buffer, because players perceive presses ~10 ms apart as simultaneous (Swink ch.15, ch.17).

### D. Camera feel recipe
1. **Choose the type for the genre** (Rogers Level 6): follow cams show depth and threats; first-person eases aiming but hurts jump judgment; top-down gives readability but weaker avatar feel.
2. **Dead zones.** The avatar moves inside a central region before the camera follows. Swink's grapple example used ~1/3 screen width, widened during swings. Cushion vertical tracking so jumps don't bob the view (Swink ch.14, ch.15).
3. **Ease, don't snap**: damped catch-up ("hydraulics"), a slightly laid-back follow, one-button recenter (Rogers Level 6). Add **look-ahead** toward movement or aim (industry practice; cf. the forward-biased scroll in Swink ch.13).
4. **Never lose the hero.** Use transparency or silhouettes rather than flickering walls, avoid gameplay in tight corners that flip the camera, and avoid abrupt takeovers (Rogers Level 6; Hodent ch.12).
5. **Comfort**: steady fps, minimal bob, stationary anchors, restrained shake (Rogers Level 6; Hodent ch.12; Swink ch.1). Offer shake/bob scaling and an FOV option (industry practice).
6. **Context sells speed**: near-field detail, parallax, motion blur, FOV widening and engine pitch. Empty terrain makes fast movement feel slow (Swink ch.8).

### E. Combat feel recipe
1. **Responsiveness first.** The attack begins on press, with a tiny anticipation at most; flourish goes in recovery (Rogers Level 7). Long, telegraphed wind-ups are acceptable **only** when the player chose them as a risk/reward trade. Swink's fighting-game heavy punch locks the player for ~750 ms and is still fair (Swink ch.2).
2. **Fill an attack table** (Name, Input, Range, Speed, Direction, Damage, Special) to remove redundant moves (Rogers Level 10). Add startup/active/recovery timings to the Feel spec.
3. **Chains.** 3+ hit chains with escalating damage and a ~1 s link window. Use **forward root motion** so knockback doesn't push enemies out of follow-up range (Rogers Level 10).
4. **Hit feedback layers** (Rogers Level 10; Swink ch.9): enemy flinch/hit-react, impact SFX at full volume, vocal grunt, weapon trail and impact particles, short screen shake, rumble, and **hitstop** (a brief freeze of attacker and target on contact). Swink's example freeze is ~20 ms. Fighting and action games commonly use a few frames for light hits up to roughly 100–200 ms for heavy or finishing blows (industry practice). Scale every layer by hit strength in tiers (light/medium/heavy), so a heavy hit is bigger in *every* channel at once (Swink ch.9).
5. **Screen shake:** short, directional, fast-decaying, and kept for meaningful impacts. Constant shake numbs players and causes discomfort (Hodent ch.12; Swink ch.9).
6. **Defence.** Dodges clear the largest enemy reach plus a recovery beat, and jump attacks bounce on contact (Rogers Level 10). Hit and parry effects must look clearly different (Hodent ch.11).
7. **Mass through rules and scale.** Consistent HP/damage ratios encode weight. Big enemies animate slower, with dust and boom (Swink ch.8, ch.11).
8. **Ranged feel.** Tune Action, Aiming and Ammo together (Rogers Level 10, citing LeBel). Player weapons sound wide and close, while enemy fire is positional (S&R ch.9).

### F. Audio and animation feedback pass
**Audio** (Stevens & Raybould; Rogers Level 15; Hodent ch.11)
- Player-input sounds are **Feedback** (confirm, reject, reward). Blocked or spammed inputs get a short negative cue, never silence (S&R ch.6, ch.8).
- **Keep iconic sounds fixed** (pickups, success stings) so their meaning is learned. **Vary world sounds** (footsteps, impacts) with random pools and pitch jitter centred around ~0.8–1.2 (S&R ch.2, ch.8).
- Rising pitch reads as positive and falling as negative. Ascending pitch across a streak rewards chains (S&R ch.8, ch.12).
- Build impacts in **layers** (crack, body, tail) chosen by strength through light/medium/heavy curves. Debounce repeated physics contacts. Briefly duck ambience around big hits, because contrast makes impact (S&R ch.2, ch.7, ch.8).
- Trigger footsteps from animation heel-strike events, with surface and speed variants (S&R ch.7; Rogers Level 15).
- Weapons need a consistent core "crack" plus a tail and a low-ammo cue. Vehicle engine pitch tracks RPM, with throttle, shift and skid layers (S&R ch.9, ch.10).

**Animation** (Swink ch.4, ch.9, ch.13; Hodent ch.12)
- Locomotion playback speed must follow actual ground velocity (no foot sliding).
- Acknowledge the command at the earliest useful instant. Give anticipation a deliberate gameplay purpose. Verify that follow-through preserves any intended cancel window.
- States (ground, air, slide, attack) must be visually distinct, so players always know which rules apply.
- Animation changes perceived speed and weight. Retune animation before retuning physics when the *look* is wrong but the *control* is right.
- Make failure states appealing and varied (entertaining crashes, readable deaths) to soften frustration (Swink ch.17).

Hand detailed asset work to [animation](../../game-art/references/07-animation.md), [VFX](../../game-art/references/08-vfx.md) and [audio](../../game-art/references/13-audio.md).

### G. Measuring latency
1. Film the controller and the screen together with a high-speed camera; count frames from button actuation to the first visible change. Convert: `ms = frames ÷ fps × 1000` (Swink ch.2; use modern 240+ fps capture).
2. Count frames in the game's own pipeline as well: input poll → simulation → render → display. Remove animation startup frames from movement responses.
3. Separate local *lag* (input to screen) from network *latency* (Rogers Level 7).

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| "Floaty" jumps | Same gravity rising and falling; long hang time; no terminal cap | Fall gravity 2–3× rise; cap fall speed; shorter time to apex (Swink ch.13) |
| Sluggish or delayed action | Weak acceleration, unexpected lockout, long input path or frame hitch | Compare timestamps from input to acknowledgment and effect. Correct the slow stage and replay a legitimate committed move |
| "Slippery"/"on ice" | Long release; low ground friction; high air momentum | Shorten release; add a skid state; raise deceleration (Swink ch.7) |
| "Stiff"/"robotic" | Zero attack and release; linear position steps | Add short curved ramps; arcs over straight lines (Swink ch.7, ch.17) |
| "I pressed jump at the edge and fell" | No coyote time; ledge detection too strict | Add coyote time; log ledge-leave vs press frame (Swink ch.5; industry practice) |
| "My jump didn't come out" on landing | Press arrived a few frames before touchdown | Add a jump buffer (industry practice) |
| Random move fires on two-button input | Simultaneous presses resolved by ms order | Priority rules or a short combo buffer; separate buttons (Swink ch.15, ch.17) |
| Players mash buttons | Speed spike (decay) rewards re-pressing; hidden overlapping states | Clamp attack straight into sustain; telegraph states (Swink ch.7, ch.17) |
| Snagging on walls/corners | Side friction on collision; tile seams | Near-frictionless sides; corner correction (Swink ch.13, ch.15) |
| Sticks to ceilings / plummets after walking off | Vertical velocity not reset on contact | Zero vertical velocity on floor and ceiling hits (Swink ch.13) |
| Hits feel weak | Missing layers; no hitstop; thin SFX; no target reaction | Add tiered hit-react, impact SFX, hitstop, shake, rumble (Rogers Level 10; Swink ch.9) |
| Heavy character feels light | Fast animation; high-pitched or thin SFX; cues contradict mass | Slow the cadence, add follow-through, dust and low boom; audit the polish matrix (Swink ch.8, ch.9) |
| Fast movement feels slow | Sparse context; narrow FOV; no audio speed cues | Add near-field detail, parallax, FOV kick, pitch-rising wind/engine (Swink ch.8) |
| Motion sickness / camera complaints | Vertical tracking of jumps; heavy shake or bob; frame drops; forced takeovers | Vertical cushion, damping, shake limits and options, steady fps (Rogers Level 6; Hodent ch.12) |
| Aim overshoots / undershoots | Analog curve too sensitive / too stiff | Retune the response curve and dead zone using gym target tests (Hodent ch.3, ch.14) |
| Feet slide | Animation playback not tied to velocity | Drive stride and playback rate from ground speed (Swink ch.9, ch.13) |
| Swim/glide/drive feel bolted on | Inconsistent gravity and physics between modes | Share world laws; contrast deliberately (Swink ch.15) |
| Input "does nothing" sometimes | Blocked actions give no feedback | Negative cue explaining the block (Hodent ch.11; S&R ch.6) |
| Realistic game feels "off" everywhere | Realistic treatment exposes simplified physics and audio | Raise fidelity of cues or shift toward an iconic style (Swink ch.10) |

## Checklist

- [ ] Feel metaphor and treatment level written down; reference games used for principles only
- [ ] Feel spec filled with units and reasons; level metrics handed to level design
- [ ] Measured input-to-visible response and frame pacing on the target device meet the action-specific goal.
- [ ] No involuntary movement lockout over ~100–150 ms; long lockouts are player-chosen and telegraphed
- [ ] Tuned on the actual target controller(s); analog dead zones and curves set per device
- [ ] One relative-control scheme for the whole game
- [ ] Attack, release and ratios tuned; no accidental speed spike
- [ ] Fall gravity multiplier, jump cut, speed caps and vertical-velocity resets in place
- [ ] Coyote time, jump buffer and corner correction considered (and tuned to be invisible)
- [ ] Gym includes slopes and obstacles at least as extreme as production levels
- [ ] Per-frame input/state logging and session recording available
- [ ] Camera dead zones, vertical cushion, damping, recenter; hero never hidden
- [ ] Every action gives ≥2-channel feedback; blocked inputs give a negative cue
- [ ] Hit feedback tiered across animation, VFX, SFX, camera and haptics; hitstop present where impacts matter
- [ ] Iconic sounds fixed; world sounds varied; footsteps synced to animation
- [ ] Locomotion animation synced to velocity; states visually distinct
- [ ] Polish matrix audited: all cues sell the same physical traits
- [ ] Movement modes share consistent world laws
- [ ] Fun in an empty room, confirmed by fresh testers (novice and expert)
- [ ] Comfort/accessibility options: remapping, hold/toggle, sensitivity, shake/bob scaling

## Numbers and rules of thumb

All values are heuristics. Confirm them in the gym with testers.

| Rule | Value | Source |
|---|---|---|
| Perception and correction cycle | Historical examples around 100 and 240 ms. Check task and device before applying them | Swink ch. 2 |
| Input → visible reaction | A 50–100 ms range can serve as a comparison when investigating latency. Faster tasks can require tighter limits | Swink chs. 2 and 17 |
| Response degradation | Compare performance and control ratings across measured latency bands. Avoid a universal cutoff | Project test |
| Frames → ms | `frames ÷ fps × 1000` (3 frames at 60 fps = 50 ms) | Swink ch.2 |
| Frame rate | 60 fps target for action (book-era 30 fps floors are dated) | Rogers Level 6, 10; Swink ch.2 |
| Smooth acceleration ramp (generic) | ~0.25 s | Swink ch.7 |
| Fall gravity | ~2× (3D example) to ~3× (2D example) rise gravity | Swink ch.13, ch.15 |
| Variable jump range (classic 2D example) | ~1.5 to ~5 tiles; full hold ~0.5 s | Swink ch.13 |
| Standard step/platform height | ~80% of max jump height | Swink ch.13 |
| Gap tolerance | allow ≤0.5 jump of early takeoff plus 0.5–1 jump of landing margin | Rogers Level 5 |
| 3D landing platforms | rarely narrower than ~5 avatar widths | Swink ch.15 |
| Simultaneous-press ambiguity | ~9–14 ms gaps read as simultaneous | Swink ch.17 |
| Hitstop example | ~20 ms (Swink); a few frames to ~200 ms in action/fighting games (industry practice) | Swink ch.9 |
| Player-chosen heavy-attack lockout tolerated | up to ~750 ms example | Swink ch.2 |
| Combo link window | ~1 s; ≥3 escalating hits | Rogers Level 10 |
| Camera horizontal dead zone (side-scroller example) | ~1/3 screen, widening during swings | Swink ch.14 |
| SFX pitch variation | centred jitter ~0.8–1.2 | Stevens & Raybould ch.2 |
| Coyote time / jump buffer | commonly ~0.05–0.15 s each (industry practice) | — |
| Feedback channels | ≥2 senses for critical feedback | Hodent ch.5, ch.11 |
| Jump physics | `g = 2h / t²`, `v₀ = 2h / t` for height h and time-to-apex t (standard kinematics) | industry practice |

## Genre notes

| Genre | Specific guidance |
|---|---|
| **2D platformer** | Separate horizontal and vertical simulation; 2–3× fall gravity; early-release jump cut; vertical-velocity resets; frictionless tile sides; steps ~80% of max jump; forward-biased camera with vertical cushion; coyote time and jump buffer (industry practice); run cycle synced to velocity (Swink ch.13; Rogers Level 5). Non-fatal first falls when teaching (Hodent ch.8). |
| **3D platformer / action-adventure** | Camera-relative analog movement with smooth direction blending; skid on sharp reversals; fixed-arc special jumps alongside variable jumps; drop shadow; wide landing pads; steep slopes as soft boundaries instead of invisible walls; camera collision with transparency (Swink ch.15; Rogers Level 5–6). |
| **Melee action / brawler** | Instant attack start; interruptible recovery via dodge cancels; ≥3-hit chains with forward root motion; tiered hit-react, hitstop, shake and rumble; dodges clear max enemy reach; elevation and axis variety in attacks (Rogers Level 10; Swink ch.9). |
| **Fighting** | Telegraphed player-chosen lockouts; hitstop sells heavy hits; distinct hit vs block effects; consistent timing windows for muscle memory; priority and buffering for simultaneous inputs; speed contrast between fighters conveys mass (Swink ch.2, ch.8, ch.17; Hodent ch.11). |
| **Shooter (FPS/TPS)** | Mouse sensitivity can be asymmetric (horizontal > vertical); analog aim curves tuned in a target gym, with aim assist on gamepad; recoil paired with strong low-end SFX, impact decals, light shake and rumble; positional enemy fire audio; minimize head bob for comfort; over-the-shoulder cams preserve tension in third person (Swink ch.5, ch.9; Rogers Level 6, 10; Hodent ch.3; S&R ch.9). |
| **Racing / driving** | Players scrutinize vehicle feel most, so budget long tuning time. Soft-centre, sharp-edge steering curve; higher sideways than forward friction with a slip threshold for drift; extra gravity to stop floaty air; wall scrapes that slide rather than stop; speed sold by near-field detail, FOV and engine pitch; damage visuals matched to art realism (Swink ch.7, ch.8, ch.10, ch.16; S&R ch.10). |
| **Top-down / twin-stick** | Natural stick-to-direction mapping; high input × high response for fluid play; the top-down camera weakens avatar presence, so lean harder on polish (trails, recoil, hit flashes, shake); keep VFX short and directional so threats stay readable (Swink ch.2, ch.7, ch.9; Rogers Level 6). |
| **Inertial / physics toys** | Thrust adds to velocity instead of overwriting it, with rotation decoupled from movement and a hard speed cap (Swink ch.12). For sandboxes, use bottom-up physics, make crashes entertaining, and reward every action (Swink ch.16, ch.17). |

## Pitfalls

- **Physics purism** and **tuning on a flat plane**: realistic values feel floaty, and flat gyms hide broken slopes and gaps (Swink ch.13, ch.19).
- **Tuning without logs**: debating "feels off" instead of scrubbing the frame where input and state diverged (Swink ch.5).
- **Only the team tests**: developers' trained hands hide problems (Hodent ch.2, ch.14).
- **Late 3C changes** force rework of every level (Rogers Level 5).
- **Over-polish**: effects on every trivial event bury the important feedback (Swink ch.9).
- **Varying iconic sounds** weakens their learned meaning (S&R ch.8).
- **Ignoring controller hardware**: retune dead zones and curves per device (Swink ch.6).
- **Visible assists**: coyote time or aim assist so large the game seems to play itself (industry practice).
- **Cloning another game's feel numbers**: those values depend on that game's scale, camera, art and spacing. Derive yours from your metaphor (Swink ch.5).

## Related modules

- [04-difficulty-and-pacing.md](04-difficulty-and-pacing.md): flow, challenge vs interference, failure design
- [08-level-design.md](08-level-design.md): turning Feel spec metrics into gaps, heights and spaces
- [Animation](../../game-art/references/07-animation.md): responsive animation, anticipation budgets, velocity-synced locomotion
- [VFX](../../game-art/references/08-vfx.md): impact effects, trails, readability under chaos
- [Audio](../../game-art/references/13-audio.md): feedback sounds, variation, mixing and ducking

## Sources

- Steve Swink, *Game Feel: A Game Designer's Guide to Virtual Sensation* (2008/2009), primary source: definitions, perception thresholds, six-element stack, ADSR, case studies, tuning workflow.
- Scott Rogers, *Level Up! The Guide to Great Video Game Design* (2010 edition text): 3Cs, character metrics and jumps, camera types and rules, control mapping, combat and hit feedback.
- Richard Stevens & Dave Raybould, *Game Audio Implementation* (2016): audio as feedback, variation, layered impacts, weapon/vehicle audio, ducking (engine-specific content excluded).
- Celia Hodent, *The Gamer's Brain* (2017/2018): 3Cs and game feel in UX terms, multi-channel feedback, forgiveness, gym-level analog tuning, comfort and accessibility.
- Items marked "(industry practice)" reflect common current practice not covered by these books (coyote time, jump buffering, corner correction, apex hang, camera look-ahead, typical hitstop ranges, comfort options).

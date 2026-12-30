# Audio Direction and Implementation

[Frameworks](#frameworks) · [Procedure](#how-to-do-it) · [Diagnosis](#diagnose-problems) · [Checklist](#checklist) · [Estimates](#numbers-and-rules-of-thumb) · [Applications](#genre-notes) · [Pitfalls](#pitfalls) · [Sources](#sources)

This module helps the agent decide what a game should sound like, what each sound is *for*, and how to build sound so it stays clear, varied and responsive. That covers SFX families, ambience, spatial audio, the mix, interactive music, dialogue and accessibility. It produces two fill-in deliverables: an **Audio Style Guide** and an **Audio Asset Spec Sheet**. It also includes a music transition matrix and a sound-event list. Everything here is engine-agnostic. Audio tooling changes quickly (engine-native audio graphs, middleware, spatializers), so **always check the current official engine or middleware docs before implementing**. Follow `game-director`'s engine protocol. Citations: S&R = Stevens & Raybould.

> **Originality rule:** all music, SFX and voice must be original or properly licensed. Other games are only a source of *principles* (e.g., "pickup sounds stay identical so players learn them"). Never imitate a recognizable theme, signature sound or voice. Synthetic or cloned voices need documented consent and licensing (industry practice).

---

## Key ideas

1. **Design by role, not by object.** Giving every visible object a sound buries the signals that matter. Each sound must inform the player or set mood (S&R ch.8).
2. **Sound proves physicality.** As evidence of weight, motion counts most, then sound, then visuals. One well-timed sound can make two overlapping sprites read as a bounce (Swink ch.1, ch.9).
3. **Separate acknowledgment from impact.** Map immediate action cues, intended delays and playback latency on the actual route. Provide an alternate signal for essential information. A cue on the right simulation tick can still be late on the output device.
4. **"Microphones hear, people listen."** In real life, the brain picks out the important sound in a noisy room. Speakers can't do that for the player, so the mix has to choose what matters each moment (S&R ch.8).
5. **Contrast and silence are tools.** Constant loudness kills impact. Quiet before a hit makes the hit land, and silence is a valid music cue (S&R ch.5, ch.8).
6. **Build systems, not one-to-one files.** Build events from modular layers, randomization and live parameters. Save bespoke, hand-crafted assets for hero moments (S&R ch.2).
7. **Lock iconic sounds, vary world sounds.** Earcons, pickups and weapon cores stay identical so players can learn them. Footsteps, ambience and impacts vary to avoid fatigue (S&R ch.2, ch.8, ch.9).
8. **Music has to trade player freedom against musical structure.** Use several music systems per game and design the transitions before composing (S&R ch.3, ch.5).
9. **Match the abstraction level.** Audio should sit at the same realism tier as the art and physics. Photoreal visuals expose thin, toy-like SFX, while iconic art allows non-literal, playful sounds (Swink ch.10, ch.1).
10. **Bring audio in at concept stage and test whether players decode it.** Sound designers belong in pre-production. Playtests check whether players understood what each sound meant, not just whether it sounded good (Hodent ch.11; S&R ch.8).
11. **Never put critical information in one sense only.** Back every important sound with a visual equivalent, and give dialogue subtitles (Hodent ch.5, ch.11).

---

## Frameworks

### I.N.F.O.R.M.: gameplay roles of sound (S&R ch.8)

Tag every sound event with its primary role in pre-production. The role sets its priority, variation, panning and treatment.

| Role | What it does | Examples (generic) | Implementation consequences |
|---|---|---|---|
| **Instruction** | Tells the player what to do | Ally callout, radio hint | Intelligibility over realism; voiced in character; center/dry; ducks beds |
| **Notification** | Unrequested state change (character, NPC, object, world) | Low-health filter + heartbeat; enemy wind-up tell; machine hum stops when puzzle solved | High priority; consistent; telegraph *before* the danger |
| **Feedback** | Reaction to player input: confirm, reject, reward, punish | Hit confirm, pickup earcon, menu click, "can't do that" tick | Within ~100 ms (Swink ch.17); earcons fixed, never randomized; negative sounds on blocked/spammed input |
| **Orientation** | Guides movement: navigate, attract, repel | Tracker beeps faster as you approach; hollow footstep over a secret; hazard clicks | Strongly spatialized; clear distance cues |
| **Rhythm-action** | Inputs timed to the music | Rhythm games, beat-synced combat | Sample-accurate sync; latency calibration |
| **Mechanic** | Sound *is* the rule | Memorize a tone code; noise attracts AI (decoy); fire under machine noise (masking) | Prototype as playable, not as prose spec (S&R ch.8) |

**Where it fails:** emotional or narrative scenes, where audio does mood or counterpoint rather than signaling (S&R ch.5). Add a **Mood/Immersion** tag for those (ambience, score) and treat them as lower priority in combat.

### Four-layer ambience (S&R ch.1)

Build ambience in layers, back to front, like an oil painting:

| Layer | Format | Length / behavior | Purpose |
|---|---|---|---|
| **Global fallback bed** | Non-spatial, very quiet | Always on | Missing or failed sounds never leave dead silence |
| **Area loops** | Stereo/multichannel, non-spatialized | Long (2–3 min); crossfade between zones | Overall sense of place; keep center clear for dialogue |
| **Source loops** | Mono, spatialized on objects | Short (4–10 s) | Generators, water, rain *per surface* (roof vs. leaves vs. metal) |
| **Source one-shots** | Mono, spatialized | Random intervals; **polyphonic** (overlapping chains), not monophonic | Life: birds, creaks, distant activity |
| **Player-oriented one-shots** | Spawned in a radius around the listener (optionally behind) | Random | Rich off-screen life without placing hundreds of emitters |

Put recurring emitters inside reusable prefabs, so every placed generator brings its own hum. **Where it fails:** complex interiors where sound bleeds through walls and floors. Pair it with occlusion or zone switching (S&R ch.1, ch.7).

### Variation toolkit: anti-repetition (S&R ch.2; Swink ch.9)

| Technique | How | Best for |
|---|---|---|
| **Random pools** | 3–5 variants per element, picked **random-without-replacement** (shuffle bag) | Footsteps, impacts, barks |
| **Concatenation** | Chain parts (heel→toe, hit→debris); permutations multiply (A×B) | Footsteps, PA speech, layered hits |
| **Layering** | Split compound events into independent pools (transient / body / bloom / tail / debris) with per-layer jitter and small onset delays | Explosions, rockfalls, weapon fire |
| **DSP modulation** | Pitch/volume jitter, envelopes, LFOs; extreme pitch shifts reuse one recording for new sources | Everything; costs no extra memory |
| **Sequenced time** | Loops of unequal length drift out of phase; random-time fragments; clustered bursts | Ambience beds, wind, wildlife |
| **Parameterization** | Game variables (speed, impulse, health, RPM) drive crossfades, pitch and volume through curves | Engines, physics, tension |
| **Load-time subset** | Load a random subset of the pool per level/run | Memory-tight platforms |

Keep **symbolic sounds fixed** and **natural sounds varied**. Don't randomize earcons or a weapon's core report (S&R ch.8, ch.9). Over-proceduralizing hero moments also backfires, because a hand-designed asset usually beats a rig there (S&R ch.2).

### Spatial and acoustic model (S&R ch.7)

- **Formats:** mono = point source that pans in 3D. Stereo/quad = non-spatial bed. *Cone* = directional source (PA, voice facing). A *non-spatialized radius* makes huge nearby objects diffuse instead of whipping across the speakers.
- **Attenuation curves:** don't trust raw inverse-square falloff. Distant murmurs flood headroom and voices. Pick the curve per job:

| Curve | Feel | Use |
|---|---|---|
| Linear | Even fade | Room tones, zone crossfades |
| Logarithmic | Tight, localized | Combat sources that must pinpoint |
| Inverse | Audible far, spikes close | Big landmarks, threats |
| Log-reverse | Flat, then sharp cutoff | Sources bounded by walls |
| "Natural" (perceptual) | Strong high-frequency loss | Realistic outdoors |

- **Distance treatment:** low-pass over distance, plus *detail over distance* (fine high-frequency layers like crackle or hiss only within a tight inner radius). Distance layers crossfade: close elements fade out as far booms fade in.
- **Occlusion / obstruction / exclusion:** occlusion = wall, so direct and reflected sound are both muffled. Obstruction = pillar, so only the direct path is muffled. Exclusion = doorway, so only reflections are muffled. Approximate with raycasts or nested interior/exterior zones. Avoid doorway toggle flicker.
- **Reverb:** nested priority zones (street < lobby < back room) with fade times. Pre-bake tails for hero sounds.
- **Listener ≠ camera:** first person = head-locked. Third person = stop the listener leaking into rooms early. 2D = listener between camera and avatar. Cutscenes = stable bed so cuts don't flip the stereo image (S&R ch.7).

### Mixing model (S&R ch.8; Hodent ch.11)

- **Six levers:** arrangement (density and voice caps, i.e., *don't play it*), panning, volume, compression/limiting, EQ (spectral pockets, e.g., a vocal notch in beds), reverb (trim wet levels in dense fights).
- **Bus hierarchy:** every asset routes to a parent/child bus (Master → Dialogue / SFX{Weapons, Foley, Impacts, UI} / Ambience / Music). Buses carry flags such as reverb send, center lock, LFE send, filter bypass, survives pause (UI) and voice priority.
- **Base mix + snapshots:** a permanent base mix, with temporary modifiers layered on top. Modifiers can be triggered (death, pause, slow-mo) or *passive* (auto-applied while a bus is playing). Patterns: dialogue always ducks beds; duck beds only when a quiet important line plays; a nearby blast culls ambient tails for headroom and contrast. When modifiers stack, their volumes multiply. Give conflicting EQ snapshots an explicit priority.
- **Importance tiers:** assign each sound a tier (Very Low → Very High). Higher tiers duck lower tiers, but nothing ever ducks Very High alerts (Hodent ch.11, Bible essay).
- **Voice limits:** cap instances per event and per bus. Steal by *farthest, then oldest*, or *oldest* first. Above ~2–3 identical sources, swap to a "group" asset, since players read that as "many" anyway (S&R ch.7).

### Interactive music forms (S&R ch.3–5, ch.12)

| Form | Mechanism | Best use | Trade-off |
|---|---|---|---|
| Source / diegetic | Music playing in the world (radio, band), filtered | Culture, era; lure or warn | Not reactive scoring |
| Playlist | Ordered or shuffled full tracks | Menus, racing, open play | Little state reactivity |
| Timed linear | Fixed-length cue locked to a game timer | Countdowns, set pieces | Gameplay must hold the clock |
| **Stingers** (ornamental) | One-shots over the bed | Rewards, kills, discoveries | Clash risk; make beat- or chord-aware |
| **Vertical layering** (parallel) | Synced stems mixed by game state | Gradual intensity, proximity, stealth tension | Weak at cadence/"triumph" moments |
| **Horizontal resequencing** (transitional) | Switch between distinct cues/segments | Explore→combat, win/lose | Waiting for the bar lags; hard cuts jar |
| Generative / algorithmic | Rule- or seed-driven note/loop recombination | Very long sessions, sims, RPG overworlds | Complex; softer peaks |

**Transition junctures** (S&R ch.5): *Immediate*; *At end*; *Next bar / beat*; *At custom marker*; *Aligned* (jump to the same elapsed position in an alternate arrangement, immediately or on the next bar/beat, which keeps the harmonic trajectory). Bridge the wait for the bar with a **pre-sync ramp**: a one-bar synced build is faded up the instant the event fires, then the new cue lands on the bar. Mask unavoidable hard cuts under loud SFX or dialogue.

**Where it fails:** purely reactive music never hits with film precision. Sometimes lock gameplay events *to* the musical pulse instead (S&R ch.5).

### Dialogue: categories and interrupt ladder (S&R ch.6, ch.11)

- **Informational** (objectives, hints): clear, dry, center-locked, ducks other buses, ideally voiced in character.
- **Character** (story, emotion): spatialized, optionally bled to center.
- **Ambient chatter / barks / efforts:** world-spatialized, lower priority.

Interrupt ladder, worst to best: overlapping lines (bad) → new high-priority line fades the current one → block retriggers until the line finishes, with a negative tick on spam → global duck snapshot on death/reset → **priority queue with per-line flags** `{CanInterrupt, ShouldQueue, Expiry}`. Stale lines get purged so the game never comments on something that happened 20 seconds ago.

---

## How to do it

### Step 1: Write the Audio Style Guide (pre-production)

1. Read the game pillars and the art style bible. Audio's abstraction tier must match the art's (Swink ch.10).
2. Make a one-minute mockup or "ripomatic": sound laid over concept art, an animatic or a greybox capture. Non-experts can easily say what they *dislike*, even without audio vocabulary (S&R ch.8). Archive rejected directions, because stakeholders often come back to them.
3. Fill in the guide below and get sign-off before mass production.

**Audio Style Guide (fill-in)**

| Field | Decision | Notes / examples |
|---|---|---|
| Audio pillars (3 adjectives) | | e.g., "tactile, sparse, warm" |
| Realism tier | Realistic / Stylized / Iconic / Abstract | Must match art tier |
| Diegesis stance | Mostly diegetic / mixed / mostly score | |
| Sonic palette: materials & sources | | Organic, mechanical, synthetic; recording vs. synthesis |
| Forbidden sounds / clichés | | Anything that breaks tone |
| Player feedback character | | Weight, brightness, length of hit/confirm sounds |
| UI sound family | | Timbre tied to the world, e.g., metal/wood for fantasy, synth for sci-fi (S&R ch.8); rising = positive, falling = negative |
| Earcon list (fixed meanings) | | Pickup, level-up, danger, objective |
| Ambience approach per biome | | Layers, density, time of day |
| Music: genre, instrumentation, tempo range | | Original composition; reference *principles*, not tracks |
| Music systems used | Layering / resequencing / stingers / playlist / generative | Per game mode |
| Silence policy | | Where the music drops out deliberately |
| Dialogue style | | Casting notes, delivery, bark density, language count |
| Mix priorities (top → bottom) | | e.g., Critical alerts > Dialogue > Player feedback > Enemy threats > Music > Ambience |
| Loudness / dynamic range target | | Per platform guidance (industry practice) |
| Speaker targets | Headphones / TV / phone speaker / surround | Test the worst case |
| Accessibility commitments | | Subtitles, captions, visual sound cues, sliders, mono |

### Step 2: Build the sound event list

One row per *event* (not per file). Tag the role first, then derive everything else.

| Event | Role (I.N.F.O.R.M./Mood) | Trigger | Priority tier | Variation (pool/layers/params) | Spatial (2D/3D, curve) | Bus | Voice cap | Visual equivalent |
|---|---|---|---|---|---|---|---|---|
| `player_footstep` | Feedback/Orientation | Anim notify | Low | heel×toe pools × surface × speed | 3D, log | SFX/Foley | 4 | — |
| `enemy_windup` | Notification | AI state | High | Fixed | 3D, inverse | SFX/Threat | 3 | Flash tell + directional indicator |

### Step 3: Build the sound families

**Footsteps and foley** (S&R ch.2, ch.7; Swink ch.9)
1. Put abstract step *events* on animation contact frames. Never bake audio into animations, or you can't swap surfaces.
2. Split each step into heel and toe pools and concatenate them randomly (4×4 = 16 combinations).
3. Trace down to read a surface/material tag → pick the surface bank. Agree the material tag list with environment art early.
4. Map normalized movement speed through overlapping sneak/walk/run curves. Sync to the actual ground velocity, matching animation (Swink ch.9).
5. Add gear or armor rattle layers from state flags. For crowds, tighten NPC attenuation or swap to a group-march loop.
6. Before blaming too few samples, check whether the *level* is the problem: one floor material everywhere sounds repetitive no matter what (S&R ch.7).

**Weapons** (S&R ch.9)
- Player weapon = wide stereo for weight. NPC weapon = mono, spatialized, so the threat's direction reads.
- Pick a playback pattern: *one-shot* (pitch jitter); *retriggered* at an interval of 60/RPM (watch voice pile-up); *retriggered short crack + tail on release*; *sustain loop + release tail* for very high fire rates; *beam* = start→loop→stop.
- Keep one consistent core report for weapon identity. Swap environment tails by space, crossfade distance layers, add a low-ammo variant, surface-tagged impacts, casings and pass-by whizzes (triggered by a fly-by volume, not live Doppler).
- Duck ambience from the fire stem only, not the tail. Gate the release tail when the magazine is already empty.

**Impacts and physics** (S&R ch.7; Swink ch.9)
1. Debounce collision events so resting jitter doesn't machine-gun.
2. Clamp and normalize impact magnitude (0–1). Crossfade light/medium/heavy layers via curves. Hit volume and brightness should track velocity in tiers that match VFX, shake and rumble (Swink ch.9).
3. Detect scrape or roll from hit density and switch to a velocity-scaled loop.
4. Detect cascades (many hits in a short window) and swap to one composite "big crash" instead of stacking 20 shards.
5. Weight flashy variants (ricochets) low in rapid-fire pools.

**UI sounds** (S&R ch.6, ch.8; Hodent ch.11, ch.12)
- UI clicks stand in for the tactile response that touchscreens and pads lack. Make confirm, back, error, hover and purchase distinct and consistent.
- Fixed earcons with learned meanings. Rising pitch for positive, falling for negative, ascending chains for streaks (S&R ch.8, ch.12).
- A blocked action gives a subtle "dead" tick rather than silence (Hodent ch.11).
- Playful, toy-like menu feedback adds emotional polish (Hodent ch.12). Route UI to a bus that survives pause.

### Step 4: Build ambience

1. Run a silent listening audit of a real or imagined space. Split it into constant beds and sparse events (S&R ch.1).
2. Place the global fallback bed, then area loops (linear falloff, gapless across zone borders).
3. Add per-material source loops with low-pass over distance. Add cones or non-spatial radii for big objects.
4. Add polyphonic random one-shots and player-oriented spawners.
5. Nest reverb and occlusion zones. Update them when doors open or walls are destroyed.
6. Gate interactive emitters (buttons, terminals) behind proximity.

### Step 5: Design the music system

1. List the game states and emotional beats (explore, tension, combat, victory, defeat, menus).
2. Choose a form per state (table above). Mixing systems is normal.
3. **Fill in the transition matrix before composing.** Rows = current cue, columns = target cue, cells = juncture + transition asset:

| From \ To | Explore | Tension | Combat | Victory | Defeat |
|---|---|---|---|---|---|
| Explore | — | Next bar, fade up tension stems | Pre-sync ramp → next bar | n/a | Immediate + stinger |
| Tension | Next bar, fade stems down | — | Beat-aligned | n/a | Immediate |
| Combat | At custom marker + tail | Bar-aligned alt arrangement | — | Next beat → victory stinger | Immediate, duck |

4. Author loops with **integrated decay tails** (the tail past the loop point is mixed back onto the start) so seams don't click. Export cues with an extra bar of tail for retrigger systems (S&R ch.3).
5. Keep parallel stems running in sync even when "silent". Don't let the engine stop and restart them out of phase. Check how your engine handles virtual or muted voices (S&R ch.3, ch.4).
6. Make stingers beat-quantized and, if possible, chord-aware (pick the variant in the current key) (S&R ch.12).
7. Decide where silence goes (S&R ch.5).

### Step 6: Dialogue pipeline

1. Prototype timing and branching early with placeholder text-to-speech generated from the dialogue spreadsheet (S&R ch.6).
2. Keep a line database: `LineID | Speaker | Text | Category | Priority | CanInterrupt | ShouldQueue | Expiry | Conditions | Next`.
3. Barks use random-without-replacement. Gate hints with completion checks, a delay and once-only flags.
4. Clean recordings consistently: trim, high-pass, de-click, tame breaths, de-ess, loudness-match across sessions.
5. For concatenated or commentary speech, split at natural boundaries. Keep flowing phrases intact and cut on stop consonants (S&R ch.11).
6. Plan localization early. Translated lines run longer, so leave timing slack (S&R ch.6).

### Step 7: Mix pass

1. Normalize sources consistently and calibrate monitoring to a reference level (S&R ch.8). The book peak-normalizes then mixes down; many current teams loudness-normalize assets so drones and transients sit evenly (industry practice).
2. Set starting bus ratios (see Numbers), then tune by ear in the busiest scenario.
3. Prototype EQ pockets and levels on captured gameplay in an editor, then move them into engine snapshots (S&R ch.8).
4. Ask: *in peak combat, which sound drives the next decision, and what can be culled or ducked to expose it?*
5. Add debug solo/mute per bus, watch active-voice counts, record playtests for A/B; test worst speaker and mono (industry practice).

### Step 8: Asset spec and pipeline

1. Trim leading and trailing silence. Silence costs the same memory as signal (S&R ch.0).
2. Make **3D point sources mono.** Stereo sources won't pan and they double memory.
3. Build loops "eyes off the waveform": zero crossings, micro-fades, or swap halves and crossfade the seam. Then listen.
4. Set compression quality per asset based on importance and frequency of use, not one global default. Check the sample rate against the spectrum and the target speakers.
5. Budget worst-case memory in a spreadsheet. Random pools load different subsets, so one profiling run can mislead you (S&R ch.2).
6. Naming: no spaces, category prefix, variant number, channel tag (e.g., `SFX_Foley_Step_Gravel_03_Mo`). Use a folder grid (`SFX / Music / Dialogue × Shared / Level_XX`), version control and backups.

**Audio Asset Spec Sheet (fill-in)**

| Asset / event | Category | Role | Channels (Mo/St/Multi) | Loop? (seam method) | Variants needed | Length target | Sample rate / quality tier | Load (memory / stream) | Bus | Priority tier | Attenuation curve + max distance | Voice cap / steal rule | Params driving it | Subtitle/caption text | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | SFX / Amb / Music / VO / UI | | | | | | Hero / Standard / Low | | | | | | | | Placeholder / Final |

Fill in the engine-specific columns (formats, codecs, streaming flags) **only after checking current engine/middleware docs**.

### Step 9: Accessibility pass (Hodent ch.5, ch.11)

- **Subtitles:** on by default or offered at first launch; adjustable size; background plate for contrast; speaker names (industry practice). Never let critical text expire on its own (Hodent ch.11).
- **Closed captions** for gameplay-relevant sounds, e.g., `[footsteps behind]` or `[alarm]` (industry practice).
- **Visual sound cues:** every Notification, Orientation or Mechanic sound in the event list needs a visual equivalent (directional indicator, flash, UI icon), because critical alerts need at least two sensory channels (Hodent ch.5). Haptics count as a third channel where available.
- **Separate sliders** for master, music, SFX, dialogue and UI. Add a mono option and a reduced-dynamic-range ("night") option (industry practice).
- **Never color or sound alone.** Sweep for hearing barriers alongside motor, vision, speech and cognitive ones (Hodent ch.11).
- Mark any audio-only *Mechanic* role and design a non-audio path for it.

### Step 10: Test

- Playtest whether players **decode** each sound's meaning. Ask them what the sound told them, not whether they liked it (Hodent ch.11).
- Toggle the audio channel on and off with the animation/VFX/shake polish matrix. Cues must sell the *same* physical traits: mass, material, velocity (Swink ch.9).
- Run a long-session fatigue test for repetition.

---

## Diagnose problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Combat sounds like mush | Everything at full volume; literal sound placement; reverb too wet | Cut by arrangement first; importance tiers + ducking; trim reverb; EQ pockets (S&R ch.8; Hodent ch.11) |
| Players miss a critical warning | Alert ducked or masked; audio-only signal | Top tier, never ducked; add visual + haptic channel (Hodent ch.5, ch.11) |
| Hits feel weightless | No low-end/transient layer; audio out of tier with VFX/shake; sound arrives late | Layered impact (transient/body/tail); velocity tiers; feedback under ~100 ms (Swink ch.9, ch.17) |
| "Machine-gun" repetition | Too few variants; pure random allows instant repeats; monotone surfaces | Shuffle bag; concatenation; pitch jitter 0.8–1.2; vary level materials (S&R ch.2, ch.7) |
| Pickup sound feels inconsistent | Earcon randomized | Lock the earcon; use streak pitch rise instead (S&R ch.8) |
| Distant sounds eat voices / CPU | Raw inverse-square falloff; no voice caps | Per-job curves; max distance; caps + steal rules (S&R ch.7) |
| Big object's sound whips left/right | Point source on a huge emitter | Non-spatialized inner radius (S&R ch.7) |
| Hear the next room too early (third person) | Listener on camera | Re-anchor listener; occlusion zones (S&R ch.7) |
| Stereo image flips during cutscene | Live ambience tied to the cutting camera | Stable bed + timeline cues for cuts (S&R ch.7) |
| Music lags behind action | Waiting for bar boundary | Pre-sync ramp, beat-level junctures, immediate stinger (S&R ch.5) |
| Music transition sounds clumsy | Unmusical crossfade; chopped tails | Transition matrix; aligned junctures; integrated tails (S&R ch.3, ch.5) |
| Layered stems drift out of sync | Muted stems stopped/restarted | Keep stems alive and synced; check virtual-voice behavior (S&R ch.3) |
| NPCs talk over each other / stale comments | No priority queue or expiry | Interrupt ladder + `Expiry` purge (S&R ch.6, ch.11) |
| Physics props clatter endlessly | No debounce; unclamped impulses | Debounce; clamp/normalize; cascade swap (S&R ch.7) |
| Realistic game sounds cheap | Thin SFX against photoreal art | Upgrade layers or stylize consistently (Swink ch.10) |
| Deaf players can't play | Audio-only mechanics | Visual cues, captions, non-audio path (Hodent ch.11) |

---

## Checklist

- [ ] Style Guide filled in; realism tier matches the art bible; all audio original or licensed
- [ ] Every event tagged with a role and priority tier
- [ ] Measure important action cues on target output devices. Preserve a second channel for essential information and clear feedback for blocked input.
- [ ] Impact audio tiers match VFX, shake and rumble; earcons and weapon cores fixed
- [ ] Shuffle-bag pools with centered pitch jitter; 3D sources mono; loops checked by ear
- [ ] Worst-case memory budget in a spreadsheet
- [ ] Fallback bed present; no bleed through walls; attenuation curve chosen per job
- [ ] Listener placement fits the camera type; cutscenes use stable beds
- [ ] No orphan assets off the bus tree; snapshot priorities explicit; voice caps on frequent events
- [ ] Peak-combat clarity, worst-speaker and mono checks passed
- [ ] Transition matrix complete; tails preserved; stems in sync; silence used on purpose
- [ ] Dialogue queue has interrupt/queue/expiry flags; barks don't repeat back-to-back
- [ ] Subtitles, captions, visual equivalents for critical sounds, separate sliders
- [ ] Implementation checked against current engine/middleware docs

---

## Numbers and rules of thumb

All are heuristics from the sources. Tune by ear.

| Rule | Value | Source |
|---|---|---|
| Audio feedback latency | Treat 70–100 ms as historical comparison data. Verify cue timing against the actual interaction and playback route | Swink ch. 17 |
| Critical alerts | At least 2 sensory channels | Hodent ch.5 |
| Area loop / source loop length | 2–3 min / 4–10 s | S&R ch.1 |
| Variants per layer | 3–5, shuffle bag | S&R ch.2 |
| Pitch jitter range | ~0.8–1.2, centered on 1.0 (not skewed one way) | S&R ch.2 |
| Layer combinations | 2ⁿ − 1 subsets (3 layers → 7, 5 → 31) | S&R ch.2 |
| Concatenation | A × B permutations (4 heels × 4 toes = 16) | S&R ch.2 |
| Starter bus ratios (after normalizing) | Dialogue 1.4, Weapons 1.1, Music 0.75, Ambience 0.5 | S&R ch.8 |
| Loudness reference | Book cites ~−23 LUFS average as a cross-media reference; follow current platform guidance (industry practice) | S&R ch.8 |
| Linear gain 0.5 | ≈ −6 dB | S&R App. A |
| Air attenuation baseline | ~−6 dB per doubling of distance | S&R ch.7 |
| Distant-event delay | delay (s) = distance (m) / 343 | S&R ch.7 |
| Weapon refire interval | 60 / RPM (600 RPM → 0.1 s) | S&R ch.9 |
| "Many" threshold | More than ~2–3 identical sources read as a group; swap to a group asset | S&R ch.7 |
| Scrape/roll detection (example) | ≥4 light hits in 0.2 s | S&R ch.7 |
| Cascade detection (example) | >5 hits in 0.3 s | S&R ch.7 |
| Vehicle engine layers | One recorded loop every ~500 RPM, crossfaded | S&R ch.10 |
| Generative loops | Coprime bar lengths (e.g., 4/7/9/11) repeat only at their LCM | S&R ch.12 |

---

## Genre notes

| Genre | Audio guidance |
|---|---|
| **FPS / shooter** | Off-screen threats are common, so NPC guns are mono and spatialized for direction; player guns wide. Consistent core report per weapon; environment tails by space; duck ambience on the fire stem only (S&R ch.7–9) |
| **Stealth** | Proximity drives tension stems; noise as a mechanic (decoys, masking under machine cycles); guard against third-person listener leaks (S&R ch.4, ch.7, ch.8). Provide visual noise meters for accessibility |
| **Platformer** | Fixed pickup earcons; rising pitch chains for streaks; 2D listener between camera and avatar; crisp, short jump/land feedback (S&R ch.7, ch.8, ch.12; Swink ch.9) |
| **Racing / vehicles** | Layered RPM crossfades; separate accelerate/decelerate behavior so upshift sounds play only under acceleration; skid, load and wind layers; engine pitch and Doppler sell speed (S&R ch.10; Swink ch.8) |
| **Horror** | Atonal, pulse-free beds that crossfade invisibly; sounds behind the player; silence and sparse hits (S&R ch.1, ch.3, ch.5) |
| **Sports** | Separate play-by-play (interrupts) from color commentary (only in lulls, queued, expiring); a broadband crowd masks speech edits (S&R ch.11) |
| **RPG / narrative** | State arrays and dialogue tables scale reactions; UI timbre matches the world; plan localization timing (S&R ch.6, ch.8) |
| **Rhythm** | Graphically led (stem unmutes on hit, wrong note on miss) vs. audio-led call-and-response; latency calibration essential (S&R ch.12) |
| **Mobile / web** | Tight memory, download size and voice budgets; test phone speakers; split-rate layers and load-time pool subsets (S&R ch.2); many players play muted, so visual redundancy is mandatory (industry practice) |
| **Fighting / action** | Hit SFX tiered and synced with hitstop/VFX; distinct hit vs. block (Swink ch.9; Hodent ch.11) |
| **VR / headphones** | Acoustic plausibility plus tiered ducking (Hodent ch.11); generic HRTFs vary per ear, so test several listeners (S&R ch.7) |

---

## Pitfalls

- **One file per event outcome:** asset counts explode across object × surface × force (S&R ch.2).
- **Stacking debris one-shots:** phasing and voice starvation; use composite crashes (S&R ch.7).
- **Live Doppler on very fast sources:** abrupt pitch snaps; fake the fly-by (S&R ch.7, ch.9).
- **Climax triggered at end of file:** the decay tail pushes the hit seconds late (S&R ch.4).
- **Baking all music to stereo masters:** loses real-time control over layers and accents (S&R ch.5).
- **Late audio involvement:** un-ducked, unplanned mixes (Hodent ch.11).
- **Over-polish:** sounds on every trivial touch drown real feedback (Swink ch.9).
- **Copying engine steps from memory:** tools change; verify in current docs.

---

## Related modules

- [Game feel](../../game-design/references/07-game-feel.md): responsiveness, polish channels, impact tiers
- [VFX](08-vfx.md): sync impacts, tells and hit feedback with sound
- [Animation](07-animation.md): contact frames for footstep/foley events, timing
- [Art direction and style bible](03-art-direction-and-style-bible.md): realism tier and pillars the audio guide must match
- [Gameplay readability](04-gameplay-readability.md): signal hierarchy, redundant cues
- [UI art](09-ui-art.md): UI sound family, subtitle presentation
- [Engine protocol](../../game-director/engine/engine-protocol.md): how to look up current engine/middleware audio docs

---

## Sources

- Richard Stevens & Dave Raybould, *Game Audio Implementation: A Practical Guide Using the Unreal Engine* (Focal Press, 2016). Primary source; engine-specific tooling omitted as dated.
- Steve Swink, *Game Feel: A Game Designer's Guide to Virtual Sensation* (Morgan Kaufmann, 2008). Audio-as-polish, responsiveness, abstraction harmony.
- Celia Hodent, *The Gamer's Brain: How Neuroscience and UX Can Impact Video Game Design* (CRC Press, 2017/2018). Audio UX tiers and ducking (Tom Bible essay), multi-channel feedback, accessibility.

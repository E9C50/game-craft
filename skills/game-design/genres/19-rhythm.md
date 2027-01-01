# Rhythm and timing games

For timing-based play, define the reference clock before authoring patterns. Deliver a calibration plan, input and judgment rules, neutral test fixtures, a teachable difficulty progression and a reduced-stimulation presentation. Use authorized audio and materials. Technical timing tests can use silent markers and do not require a song.

## Define the timing contract

1. Pick a monotonic reference timeline for the experience. Document clock source, audio presentation time when applicable, display offset, input timestamps, pause, seek and resume semantics. Rendering frames sample the timeline. Avoid building elapsed time by counting rendered frames.
2. Identify the reference instant per target and the timestamp of a valid input. Calibrate the systematic offset separately from random jitter. State the sign convention. A constant correction cannot solve a drifting timer or unpredictable latency.
3. Define legal inputs, early and late boundaries, feedback categories, priority for overlapping windows, sustained holds, missed releases and whether a single press can satisfy multiple targets. Keep scoring rules stable during a challenge.
4. Bind sound, motion and visual confirmation to the resolved action. Show early or late feedback if it helps a player improve. Preserve a visual timing path, remapping, readable lanes, reduced flashes and alternate cues. Check the display under actual motion.

## Test with isolated timestamps

For a single synthetic target at 2,000 ms, an input recorded at 2,072 ms and a measured systematic delay of +40 ms, corrected error is 2,072 − 40 − 2,000 = +32 ms. With an illustrative inclusive ±35 ms inner band it belongs inside. Verify exactly ±35, one millisecond outside, no input, two inputs for one target and an input equally close to neighboring targets. A positive error in this convention means late. Store raw times separately so changing a calibration does not destroy diagnostic evidence.

Collect repeated neutral calibration trials with the intended device and output route. Inspect median error and spread separately, discard warm-up trials only by a declared rule, and let the player adjust or reset. Recheck when output routing changes. At 60 displayed frames/s an entire frame spans about 16.67 ms. A judgment tied to the next drawing can create different results at another frame rate. Replay identical timestamp fixtures at multiple rendering rates and compare outcomes.

## Difficulty and return

Teach a visual convention alone, then separately vary anticipation, simultaneous actions, sustained precision, visual density, controller movement and recovery opportunities. Distinguish recognition overload from motor difficulty with a slower or simplified practice condition. Offer practice sections, clear checkpoints and an understandable scoring breakdown. Check long-session fatigue and a comfortable exit. Re-entry should preserve calibration and settings.

**Commercial fit.** Premium can suit an authored challenge collection, and clearly scoped additional packs can expand it. An F2P service needs continuing authoring, accessibility and rights management. Keep calibration, basic practice, fair scoring and ordinary recovery independent of purchases. Confirm permitted use of material for the actual distribution, territory and promotional context before release.

## Separate a stable bias from inconsistent delivery

For a synthetic calibration exercise use isolated, nonmusical timing targets and record signed errors in milliseconds. Suppose five observed errors are +34, +37, +40, +45 and +84. Their median is +40. After subtracting that value the residuals are −6, −3, 0, +5 and +44. The median absolute residual is 5 ms. The last residual remains outside the sample ±35 ms band. A single correction can center typical inputs and still leave an important late response. Do not silently delete the final trial. Check device routing, an output hitch, the input path and player explanation before changing the calibration procedure.

Collect another block later in the same session. A growing error can indicate drift or an inconsistent clock relationship. Compare stable local output with a different supported output route using the same method. Keep the measured offset, the user's selected preference, per-device defaults and the selected sign separate so a correction is never applied twice. If a setup changes while play is paused, state whether recalibration is available before a ranked attempt resumes.

### Resolve contested inputs explicitly

Define whether the engine selects the earliest unmatched eligible target, the nearest target, a designated lane or a combination of those rules. One press inside two windows needs deterministic ownership. Write fixtures for exact equality, a press just before the legal boundary, a missing release, a long hold that begins late, an interrupted hold and a repeated signal from the same physical control. Keep the player-facing explanation consistent with the resolved choice. One late press should not accidentally satisfy two independent targets.

For a training overlay, show a neutral center line, the error magnitude and the allowed region. Use symbols and text for early and late as well as color. If a target was skipped, distinguish “no eligible input” from a measured late response. A clean machine trace paired with an unreadable presentation calls for another cue, not a silent widening of the scoring margin. Verify a reduced-motion mode, remapped controls and a different display cadence on the same timestamp fixtures.

### Tune practice by the error pattern

Compare recognition at a slow preview rate, correct control selection under ordinary conditions and timing accuracy once the player knows the task. Long strings of errors after a single miss may indicate that the scoring system never visibly returns to a ready state. Provide a short reset opportunity and an intelligible summary of where the run changed. Repeat the same test after a break to see whether the skill transfers.

A premium challenge can expose precise practice controls and alternate ways to demonstrate mastery. In an F2P ladder keep the calibration controls, judgment windows and relevant comparison conditions available to everyone. Preserve history with the applicable rules and input category when scoring changes. Record voluntary practice, successful return after a miss and exits associated with technical inconsistency separately from a deliberate decision to stop.

## Working references

Use [audio](../../game-art/references/13-audio.md), [input response](../references/07-game-feel.md) and [difficulty](../references/04-difficulty-and-pacing.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

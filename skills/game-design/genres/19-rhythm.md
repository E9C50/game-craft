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

## Working references

Use [audio](../../game-art/references/13-audio.md), [input response](../references/07-game-feel.md) and [difficulty](../references/04-difficulty-and-pacing.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).

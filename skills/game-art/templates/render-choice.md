# Choose rendering features for one shot

**Deliverable** — Name the shot, the one thing the player needs to see, an affordable implementation, the first cut and a reason to reverse that cut. If the team supplies matched traces, return the measured comparison and its limitations. If they supply only a still, identify likely causes and the first controlled capture. A still cannot establish how a reflection behaves when its source leaves the screen.

## Translate the request into a visible test

For “make the rainy platform look expensive”, ask what the player must notice only if the answer is unknown and consequential. A reasonable first pass for a fixed station has plausible materials, believable contact, a motivated key light, a consistent sky, a readable destination, the cost of a camera turn and a lower-cost tier. Treat each extra effect as a proposed answer to a specific need.

| What must survive | Start with | Escalate when | Try removing or simplifying first |
|---|---|---|---|
| Dry paint and wet stone under a moving lamp | Linear lighting, plausible base color, normal and roughness response, coherent exposure | Both patches respond alike after the [material check](material-import.md) | Avoid extra coat layers until the base lobe and masks work |
| Broad environment visible on a glossy roof | Local environment capture, filtered by roughness | Parallax slides at corners or stale light contradicts a moving subject | Shrink the influence region, correct projection and schedule updates |
| Reflected sign still identifies an exit after turning | Inspect screen coverage at the edge and compare a local planar or authored reflection | Screen-only detail disappears and the sign has gameplay value | Restrict the reflected region and its update rate, with a direct sign as a redundant cue |
| Actor belongs to a room with an open door | Static bounce for fixed architecture, probes for moving actors and contact shadows | A moving roof or light leaves the bounce obviously incorrect | Update only affected lighting or lower the indirect detail while preserving contact |
| Depth across distant tracks | Height or distance extinction and in-scattering, consistent sky illumination | A moving blocker must cut through a light shaft or a localized bank of fog | Reduce spatial extent, shadowed lights and sample count. Check motion trails and eye visibility |
| Realistic conversation | Eye aim, catchlight continuity, eyelid and lip contact, skin response at two angles | The [performance review](shot-and-performance.md) isolates a surface or motion failure | Preserve gaze and expressions before adding more strand or soft-tissue work |

“Atmospheric reflection” can refer to the sky mirrored in water or to a pale mountain seen through air. Test the former by changing the surface normal and sky capture. Test the latter by changing the optical path between the camera and the mountain. Clouds, media and specular surfaces can all contribute to one image. Diagnose one at a time. Use [light transport](../references/19-light-transport-and-atmosphere.md) and [rendering paths](../references/17-rendering-pipeline-and-performance.md) when choosing a technique.

## Make a four-way comparison

Use the same scene, camera path, exposure, quality settings, internal resolution, frame-generation state, driver, power configuration and hardware. Match a recorded input by event. Keep cold loads separate from warm replays. Repeat and rotate test order to expose warm-up, caching or thermal bias. Preserve both the actual frame trace and the visual judgment at normal speed. Label an inseparable set of settings as one feature. Never infer two independent costs from one combined comparison.

From game-art, run [render_compare.py](../scripts/render_compare.py) on the [synthetic station trace](../examples/reflection.json).

```sh
python scripts/render_compare.py examples/reflection.json
```

| Variant | Warm mean GPU work | Worst per-run GPU p95 | Worst interval | Reflection still legible | Decision on these inputs |
|---|---:|---:|---:|---|---|
| Captures only | 13.2 ms | 14.0 ms | 18 ms | No | Keep as a control |
| Add local reflection | 14.4 ms | 15.2 ms | 18 ms | Yes | Take to the next device test |
| Add shadowed fog | 15.1 ms | 15.9 ms | 18 ms | No | Misses cue and reserve |
| Both | 17.1 ms | 17.9 ms | 20 ms | Yes | Too many display overruns and too little GPU headroom |

In this constructed example the target is 60 Hz, leaving 16.667 ms per display interval. A separate 1 ms GPU reserve sets a 15.667 ms limit on the **per-run GPU p95**. The team permits one display overrun per four-frame excerpt, caps the peak at 20 ms and sets a 1,024 MiB memory limit. These numbers demonstrate the reader. Real measurements need representative durations, repetitions, distribution checks and acceptable limits agreed in advance. With four frames the specified p95 is simply the maximum.

The warm reflection adds 1.2 ms to the baseline. Fog alone adds 1.9 ms. Enabling fog with reflection already present adds 2.7 ms. The difference of 0.8 ms is also `both − reflection − fog + base`. The tool reports this interaction only where all four cases exist for the same window. It can reflect run noise, changed workload or interactions in the renderer. Repeat before attributing a cause. Never sum CPU time, GPU time and displayed interval. Keep attribution separate from the measured delivered cadence.

## Trace contract

Use the example keys exactly. The tool reads up to 16 MiB of local UTF-8 JSON. One report covers one target. Each named window describes a test condition with a `context` identifier and ordered `events`. Include the recording identity in the context and put the setting being compared in `features`. Make distinct windows for independent repetitions. Each run repeats the matching context, ordered event labels and consecutive local frame IDs. Record `interval_ms` from one presentation clock, `gpu_ms` from matching GPU work and optional `cpu_ms` on every row of a run. Record the observed peak memory in MiB for the same scope. Matching text cannot establish that captures were made correctly.

- Use one complete baseline with an empty feature array, then 1–63 distinct combinations. Record a Boolean or `null` per required visual cue in every run. Supply a human review or an independently justified measurement. The script never infers visibility from timing. Record a missed required cue as false even when another view looks impressive.
- A failed required cue, excessive display count or peak, memory overage or insufficient GPU reserve fails a variant. Any absent window or unknown review prevents eligibility. An eligible variant survived all supplied checks. A missing measurement must stay missing. A different scene, clock or event sequence requires a separate comparison.
- The report retains alternatives when none is cheaper on all three observed cost axes. An option is dominated if another eligible option is no worse on worst GPU p95, peak memory and worst display interval, and is better on at least one. Equal-cost alternatives stay visible. Consider authoring time, power, accessibility and reliability separately.
- Exit 0 means at least one variant meets the supplied requirements. Exit 1 means no eligible option. Exit 2 means a malformed or unsupported comparison. Keep the full report for failures. The command changes no source file.

## Give the team a decision

Record the accepted cue, the rejected alternative with its failure or uncertainty, and the version to keep. Attach the worst event ID, the visible crop or reviewer observation, timing source and device. Check the same path in reverse, at a doorway, after teleport and on the weakest supported tier. For the station, restore the fog test only if a shaft serves a separate direction or atmosphere requirement and measurements leave enough room. If every variant fails, propose a simpler route, a redundant direct cue or a revised target with a stated trade-off. Follow the [engine protocol](../../game-director/engine/engine-protocol.md) for project settings.

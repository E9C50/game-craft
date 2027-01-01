# Shot and performance worksheet

Use for [rendering](../references/17-rendering-pipeline-and-performance.md) or a [digital human](../references/18-digital-human-performance.md). Copy only relevant rows to the project. Use the [body and garment sheet](character-acceptance.md) for bind, contact, fit and strain.

## Agree on a comparison

| Field | Supply before recording |
|---|---|
| Shot, intention and decision | What must read, from where, which choice this evidence changes |
| Build and device | Version, revision, renderer, hardware, driver, power, display mode and refresh |
| Image | Camera path and cut, exposure, output and internal size, scale changes, reconstruction, generated frames, output transform |
| Performance | Repeated input, duration, event IDs, timing source, cold and warm conditions, simultaneous load, no mixing across runs |
| Person | Intended gaze, lid and mouth pairs, grip and release, phrase, actor intent, scale, clock and final evaluated detail tier |
| Decision rule | Allowed overruns per run of a specified length, peak interval, acceptable error and sample gaps, separate perceptual review |
| Evidence | Restricted source location if necessary, sanitized measurements, matching crops at rest and in motion, reviewer, follow-up |

Use a repeatable baseline and one change. If builds differ in several ways, mark the comparison exploratory. Record reference, control, candidate and the held-out second shot. Retain equal sampling windows, including traversal boundaries. Report missing device results separately.

## Use the offline reader

From the `game-art` folder, use Python 3.10 or newer. The reader needs only the standard library.

```sh
python scripts/shot_audit.py examples/shot.json
```

Start with [the synthetic input](../examples/shot.json) and [the reader](../scripts/shot_audit.py). The script reads one UTF-8 JSON file up to 16 MiB and writes a JSON report to standard output. Exit 0 means all supplied checks meet **your** limits. Exit 1 means valid observations include failures, including missing coverage within a specified probe window. Exit 2 means invalid input or a read error. Check the exit status and diagnostic stream. The file must contain `shot` and at least one of `runs`, `gaze`, `closure` or `events`. Sections are nonempty arrays of objects with unique trimmed names. Omitted sections have **no evidence**. Use only the fields shown. Duplicate keys and non-finite values are invalid. A tiny numerical guard of 0.00000001 in the reported unit applies to threshold comparisons.

### Durations

A run has one `target_fps`, an integer `allowed_over` and a `max_interval_ms` at least as large as the nominal budget. Pick limits before comparing. Each frame has consecutive nonnegative integer `id`, a short `event` and a positive `interval_ms`. In one run measure one clock and population only, such as consecutive display presentations. Frame generation, simulation steps, CPU submission and GPU completion can produce different series. Report which was measured. Supply `cpu_ms` or `gpu_ms` across the whole run or omit each series. They may overlap. These distributions are separate and do not determine the wall interval.

- Sort a copy of the n intervals. For percentile p, take one-based rank ceil(p × n / 100). Short tails are unstable. Retain the original sequence for bursts.
- Compare each interval with `1000 / target_fps`. Report the first over, earliest worst, longest **consecutive** run over budget and sum of positive overruns. Faster frames do not erase a missed presentation.
- Throughput is `1000 × n / sum(interval_ms)`. Do not average instantaneous FPS. Exceeding either allowed count or peak fails the run. Choose equal lengths or document different count allowances.
- The sample's 16, 16, 18, 16 ms total 66 ms. Frame 143 exceeds 16.667 ms by about 1.333 ms. One such occurrence with an 18 ms peak meets this synthetic agreement. Replacing 18 with 45 fails the peak limit even with the same allowed count. Rerun with a cold traversal and inspect the trace around the event before attributing a cause.

### Eyes and lips

Export world-space final evaluated points in **millimeters**, plus a calibrated gaze direction in the same basis. Keep coordinates within ±10,000,000 mm by choosing a common local origin if necessary. Translate points together and rotate the axis with them. Use different eye origins. One shared head-forward vector cannot establish binocular fixation.

Choose a window **during intended fixation or closure**. Do not grade gaze through a deliberate glance away. Set `start_ms`, `end_ms` and a positive `max_step_ms`. Each `t_ms` is a nonnegative time on the same clock. Supply both endpoints and strictly increasing samples within the window. A single point can check one instant with equal start and end. A missing endpoint or excessive time gap fails coverage. The script does not interpolate. Gaps between samples can still conceal an error. Report the measured window separately from the duration of a blink or a spoken sound. Only a trace covering onset, contact and release can establish those stages.

| Probe | Inputs at each time | Readout |
|---|---|---|
| `gaze` | `origin_mm`, `target_mm`, nonzero direction `axis`, all xyz triples | Angle between axis and target minus origin, using atan2 of cross product magnitude and dot product. Compare to `limit_deg` |
| `closure` | `upper_mm`, `lower_mm` at one corresponding marker pair | Euclidean distance compared with `limit_mm`. Repeat at corners and center. Inspect signed contact separately |

Two nearby points can have crossed, and corresponding points may be offset tangentially. Check side view, normals, intersections, lashes, teeth and tear line in the final render. A correct aim vector cannot prove a convincing highlight or expression. In this sample the left eye misses by about 0.1145° at 1,120 ms. A separate right-eye measurement points at the same lamp. These are illustrative limits for authored probes, with no claim about human norms.

### Event alignment

Use one row per **expected occurrence**, with `target_ms`, `tolerance_ms` and all matching `observed_ms`. Separate two intentional steps on different feet. A missing occurrence uses an empty array. Multiple observations for the same occurrence fail as duplicates. Exactly one observation returns actual minus target, positive for late. A negative error is early. The `offsets_ms` array preserves every signed offset in input order, including duplicates. For a target of 2,700 ± 16 ms, two observations at 2,730 ms give offsets of +30 and +30 ms. Each exceeds the late boundary by 14 ms. The main failure is `duplicate` and `signed_error_ms` stays null. Check the original state change as well as the logger before blaming the animation. Calibrate playback delay before judging speech or contact. Compare intended interruption paths against their own expected events. Inspect unexpected events outside the manifest independently.

## Close the review

For each failure, report the first bad instant or interval, visible symptom, first failing representation, a single reversible change and an unchanged control. Repeat on another line, angle and load. Mark what was measured, seen, inferred or still absent. These checks cannot read pixels, record performance, recognize a person, extract speech, validate rights, inspect a complete face for collisions or certify production quality.

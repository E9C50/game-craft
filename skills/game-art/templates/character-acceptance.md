# Character, interaction and wardrobe acceptance

Use only relevant rows. Record **proposed**, **observed pass**, **observed failure** or **unverified**. An empty evidence cell remains unverified. If the user supplied an asset, keep it unchanged and compare a named revision of the work. If the request is a specification, provide targets and the planned checks without claiming a build.

**Asset and revision** — [body, skeleton, garment, simulation mesh, material, action and export IDs]. **Question** — [one visible interaction under a named camera]. **Target** — [project and tool versions, device, quality tier, internal and output sizes, closest shot, simultaneous count, frame budget]. **Evidence** — [source, export, reimport, capture or synthetic fixture].

## Contract before motion

| Concern | Record | Failure case or fallback |
|---|---|---|
| Body | Known lengths, units, axes, support plane, reference pose and body variants | A different sole changes standing height and reach |
| Rig | Joint list, rest and bind transforms, reference retarget pose, root and movement owner, per-tier influence limit | Missing twist driver or a removed contact socket |
| Face and hands | Gaze target, closed eye and lip poses, hand-to-prop transform, contact markers | A closed eye in the source opens after compression |
| Clothing | Source patterns and openings, seam directions, underlayers, fitted shell, pin map, simulated regions and render mapping | A vent is welded shut or a cuff follows the wrong side |
| Physics | Collider frame, radii, effective separation, body masses, constraint limits, time step and authority transitions | Pin inside collider, release velocity lost on a fall |
| Tier and fallback | Active chains, cloth, lower-cost representation, reset policy, transition, budget owner | Low-detail change detaches the grip or hides the next input |

### Define the acceptance band before tuning

| Quantity and measurement space | Units, reference, interval | Allowed band and rationale | Source result | Imported / build result | Action and retest |
|---|---|---|---|---|---|
| Sole slide on contact surface | Support-local distance during full load | | | | |
| Grip error and orientation | Handle-relative position and rotation while closed | | | | |
| Cloth clearance | Raw distance to proxy, extra gap, visible surface check | | | | |
| Extension at an identified edge | Percent change from physical rest length | | | | |
| Impact and secondary response | Peak offset, return band, deadline and held duration | | | | |
| Event count and time | Simulation tick, action state, cancel and restore | | | | |
| Resource cost | Per-device frame distribution, simulation cost, peak memory | | | | |

Relate a tolerance to the visible result. With approximately 400 pixels per meter at a particular depth, 2 mm projects to about 0.8 pixels for a screen-parallel direction. A misaligned contact affecting gameplay or a close-up may demand a different threshold. A single physical tolerance cannot guarantee legibility at all cameras. See [projection and budgets](asset-spec-sheet.md).

## Inspect a skin export

From the game-art directory, with Python 3.10+ and no external dependencies, run [skin_audit.py](../scripts/skin_audit.py) on the small [two-joint animated strip](../examples/strip.gltf). This is an original glTF fixture with six vertices, two joints and a single bend clip.

```sh
python scripts/skin_audit.py examples/strip.gltf --max-influences 2
```

The first and last pairs each use one joint. The two middle vertices blend two weights of 128 and 127 in normalized bytes. An intentional test with `--max-influences 1` reports two vertices over that project limit, first at local vertex index 2. The maximum discarded mass is 127/255 when keeping the largest influence. A large discarded mass is a reason to inspect the pose. It is not a displacement in meters.

**Check the motion separately.** In the supplied clip the child rotates 30 degrees around Z at 0.5 s. Local vertex 2 starts at (−125, 500, 0) mm, 125 mm from the pivot. Linear blending places it near (−116.66, 468.87, 0) mm at the peak. If a target retains only the largest influence and renormalizes, the stationary base keeps the vertex at its start. The predicted miss is `2 × 125 × sin(15°) × 127/255 ≈ 32.23 mm`. At 0 and 1 s the miss is zero for the same weights. This calculation assumes the stated pruning policy and the fixture's bind pose. The static checker reports the weights. Use [the motion comparison](#measure-the-effect-of-pruning) for displacement. Verify motion in the target importer, including its actual reduction policy.

- Replace the input with a core glTF 2.0 **.glb** or **.gltf** export. Embedded GLB and base64 buffers are supported. To bind a single external binary buffer explicitly, supply `--buffer path/to/geometry.bin`. Match it to the export revision. The script never follows a URI, opens textures or downloads data. Use a copy with dense uncompressed skin attributes, core primitives, no required extensions and a single weight encoding per primitive. Keep the production asset intact.
- Omit `--max-influences` to inspect the weights without applying a project budget. Otherwise choose an integer limit of 1–400 supported by the actual runtime. The script checks zero-based indices into the skin, duplicate nonzero influences, finite nonnegative weights, normalization across every paired set and the requested influence limit. It reads unsigned byte or short joints and float or normalized unsigned byte or short weights, including interleaved layouts. Integer sums use the format's exact scale. Float totals use tolerance `2e−7 × active count` as described by the [glTF specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html).
- Results group repeated instances by mesh, skin and primitive and include the first node, instance count, histogram, counts by issue and first local failing vertex per issue. One vertex can have several issues. Discarded mass considers otherwise valid rows only. Resolve reported indices in the exported primitive. The exporter may split or reorder vertices compared to the source.
- Input and total declared buffer size are limited to 256 MiB each. Work is bounded at 24 million influence slots. For other encodings or larger files, inspect a representative lossless export in parts. Report what was excluded. The tool checks selected skin data and inverse-bind **metadata**, not complete file conformance, transform correctness, mesh quality, animation, actual deformation or measured device performance. Run an appropriate native importer and [format validator](https://github.com/KhronosGroup/glTF-Validator) separately.

## Measure the effect of pruning

Use [skin_motion.py](../scripts/skin_motion.py) when the question is how far a vertex can move after a change in influence count. This is a comparison of two calculations on the same geometry. It does not change the exported skin or measure an actual importer. Supply an approved displacement limit only when one exists.

```sh
python scripts/skin_motion.py examples/strip.gltf --keep 1 --hz 4
python scripts/skin_motion.py examples/strip.gltf --keep 2 --hz 60 --max-mm 0
python scripts/skin_motion.py examples/strip.gltf --keep 1 --rest --max-mm 0
```

The first command samples 0, 0.25, 0.5, 0.75 and 1 seconds. The largest displacement at each instant is approximately 0, 16.25, 32.23, 16.25 and 0 mm. The two middle vertices move relative to the unpruned result. With a hypothetical 15 mm limit and 60 Hz, vertex 2 first exceeds it at the 14th step after zero, around 0.2333 s. This is the first observed violation. A finer grid can find an earlier one. The second command retains the original influences. The last compares the exported default pose, which need not equal the bind pose. Both controls report zero displacement here.

The [glTF skinning specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) and [joint matrix tutorial](https://github.khronos.org/glTF-Tutorials/gltfTutorial/gltfTutorial_020_Skins.html) explain the transform order. At a sample time, compose local translation, rotation and scale as T × R × S. Include all parents and intervening non-joint nodes. Multiply each joint's world transform by its corresponding inverse bind, using identity when the array is absent. Each vertex is transformed by those joint matrices and blended by normalized weights. Do not apply the skinned mesh node's transform a second time. The comparison keeps the strongest K active weights across sets, breaks ties in export order, renormalizes and measures world-space Euclidean distance in millimeters.

- Use `--node`, `--primitive` and `--animation` to select zero-based indices when ambiguous. The primitive index is local to that mesh. Skin joint indices in a witness are offsets into the skin's joint list. `--rest` uses the default node transforms instead of a clip. The explicit `--buffer` policy of the skin reader applies.
- Use valid core exports with dense float positions, affine matrices and float animation keys. Animated channels must be STEP or LINEAR translation, rotation or scale. Rotation uses shortest-path spherical interpolation. Unanimated matrix nodes and nonuniform scale are supported. The reader rejects unsupported morphs, cubic tracks, invalid weights, broken trees and ambiguous targets. For facial shapes or production compression, compare evaluated outputs in the actual tool instead of silently dropping channels.
- The sample set includes time zero, every channel key, and regular times at `--hz` from 1 to 1,000, default 30. Values clamp outside individual track ranges. A STEP discontinuity, a fast twist or a contact can hide between observations. Inspect both sides and resample around the event. A peak here is a lower bound on the continuous maximum for this model.
- Split large exports by primitive or clip. Bounds include 500,000 vertices, 250,000 pruned vertices, 50,000 nodes, 500,000 total channel keys, 20,000 combined sample times, two million node samples and 24 million active influence visits for affected rows. An unpruned row needs no displacement calculation. A null peak witness with zero pruned vertices means no influence was removed.
- With `--max-mm`, equality passes with a 0.0000001 mm numerical guard. Without it the report leaves `pass` null. Exit 0 covers a completed measurement without a limit or no observed breach. Exit 1 reports a breach. Exit 2 indicates invalid or unsupported data.

Use a second motion and a second camera. If the prediction fails, compare a higher influence tier, revised weight distribution or corrective shape. If only the engine fails, check actual bone remapping, quantization, pose evaluation order, reference pose and runtime LOD. Test contact and shading separately. Even zero position error cannot establish that a bent elbow looks natural.

## Measure contacts and fabric

Use [deformation_audit.py](../scripts/deformation_audit.py) with [platform.json](../examples/platform.json) from game-art. This tool checks short exported **measurements**. It does not run an engine, infer markers from images or simulate clothing.

```sh
python scripts/deformation_audit.py examples/platform.json
```

Use the exact JSON fields in the fixture. Choose a common right-handed frame after conversion, millimeters for lengths and one consistent positive `tick_hz`. Record a unique plain `id` and one `kind` per probe. Vectors are numeric arrays. Collect at consecutive nonnegative integer ticks, with at least two samples per probe. Use separate IDs for each continuous interval. Split at release, replant, animation cuts, rebase, switch or teleport. A missing sample should not be interpolated through an unknown contact. Re-export the missing interval or explicitly record the gap and check the available intervals separately.

| Kind | Sample row | Parameters and interpretation |
|---|---|---|
| `contact` | `[tick, marker_world, support_origin_world, support_rotation_xyzw]` | The unit quaternion rotates support coordinates into world coordinates. Compare the marker to a fixed `anchor_local_mm` using a unit `normal_local` on the support. Limits are `max_slide_mm` tangential to the plane, `max_gap_mm` along the outward normal and `max_penetration_mm` inward. Use a scale-free support frame |
| `grip` | `[tick, shoulder_world, wrist_world, wrist_xyzw, target_grip_world, target_grip_xyzw]` | Supply `upper_mm`, `lower_mm` and the local grip frame (`grip_in_wrist_mm`, `grip_in_wrist_xyzw`). Compare the actual and target grip on the same tick. Set `max_position_mm`, `max_angle_deg` and `max_unreachable_mm` |
| `capsule` | `[tick, cloth_point_world, axis_start_world, axis_end_world]` | Use `radius_mm` and a nonnegative `extra_gap_mm` beyond that radius. Measure point-to-segment distance minus radius, then subtract the extra gap for margin. Negative margin fails. Coincident endpoints form a sphere |
| `edge` | `[tick, vertex_a_world, vertex_b_world]` | Provide positive `rest_mm`, `max_extension_pct` and `max_compression_pct`. The tool compares the same edge's length to rest. Use 5 for five percent. Use a physical edge, not a chord across several folds |
| `settle` | `[tick, signed_offset_mm]` | Measure one signed displacement from a fixed target after release, in a meaningful local frame. Set `band_mm`, `max_peak_mm`, `deadline_ticks` after the first sample and `hold_ticks`. Settling begins at the first tick after the last excursion outside the band, with the band held through the observed end for at least the hold duration |

**Grip frames.** The wrist and target rotations map their local frames into world space. The local grip maps grip coordinates into wrist space. Supply a fixed offset from the wrist to a contact on the glove and align the handle target to that same contact convention. The tool rotates the offset with the wrist, then reports grip center distance and the shortest orientation difference (0–180 degrees). A twist around the offset can pass the position test and fail orientation. The required wrist position comes from the target frame and the inverse local attachment. Its distance to the shoulder must lie between the difference and sum of the two segment lengths, using the absolute difference for the inner bound. The outside distance is the minimum geometric reach error. It does not check elbow direction, joint limits, collisions, stretch in the actual pose or the path between ticks. See [the reach derivation](../references/15-rigging-skinning-and-physics-animation.md#solve-a-contact-that-can-actually-be-reached).

**Capsule modes.** Choose `sampled` for a capsule whose orientation or length changes. It checks ticks only. Choose `linear_sweep` for constant radius and a fixed axis vector with linear translation and linear point motion between consecutive samples. The tool minimizes point-to-segment distance over that assumed interval, including the round caps. It rejects a changing axis in this mode. The first failing interval can have two passing endpoints. The time of closest approach is a witness, not time of first contact. An unobserved curve or a triangle between markers can still cross.

**Interpret the fixture.** The exaggerated platform motion isolates the coordinate transform. The boot moves with a rotating support and has approximately 1 mm of peak slide. The hem passes closest at tick 20.5 with 6 mm raw clearance and 2 mm margin. The edge changes from 200 to 210 mm, exactly at its 5% limit. The sleeve first enters the band at 24 but leaves at 25, so its final settling begins at 26. The glove has an 80 mm offset and turns one degree too far at tick 22. With the wrist center on target this moves its grip by about 1.40 mm. The intended wrist remains reachable. Replace these invented limits with approved tolerances.

Limits include equality, with a 1e−7 numerical guard in the comparison's unit. Keep coordinates within ±1,000,000 mm of a shared local origin. Split traces above 16 MiB, 500 probes or 100,000 samples per probe. Settling requires continuous evidence through the deadline plus the hold time. A held interval of two ticks requires three endpoint-inclusive samples. Review peak values and the visible surface, not just the Boolean result.

**Exit codes for static skin and deformation checks.** Zero means all checked conditions passed. One means a valid inspection produced findings and a JSON report. Two means invalid or unsupported input. Correct the data or change the method. Do not interpret an unsupported case as a pass. Both tools print to the terminal and do not rewrite the input.

## Hand back the finding

| Revision, variant and first failing tick | Evidence before and after | Cause and rival cause | Reversible change | Held-out retest and missing evidence |
|---|---|---|---|---|
| | | | | |

Replay at real speed, then frame-step the first discrepancy. Test a different body or outfit, the reverse direction, an interrupt and a constrained tier. For a physics change include a slow frame, pause, teleport and re-entry. Verify the exported revision actually loaded. Record pending target-device or visual checks even if every offline probe passes.

See [human modeling](../references/14-character-modeling-and-anatomy.md), [character physics](../references/15-rigging-skinning-and-physics-animation.md), [cloth](../references/16-garment-modeling-and-cloth-simulation.md), [the full production track](../styles/aaa-3d.md) and [art review](../checklists/art-review.md).

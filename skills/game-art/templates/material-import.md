# Review a material handoff

**Question** — [which surface looks wrong, in which shot and after which export]. **Control** — [known material, reference light, exposure and camera]. **Evidence** — [source maps, exported file, imported material graph, packaged build, device]. Preserve the original file. Work on a copy and track which representation first changes the appearance.

A useful answer to “why does this wet tile look like plastic?” starts with boundaries. Check whether an artist intended bare metal, painted metal, wet dielectric, or a layered combination. Paint on metal can present a nonmetal surface. A roughness error can make a diffuse object look polished. A stale reflection can make a correct material appear detached. Use a neutral light, a moving highlight and one known environment before editing the whole scene.

## Inspect the export

From game-art run [material_audit.py](../scripts/material_audit.py) on the original [two-surface calibration tile](../examples/tile.gltf).

```sh
python scripts/material_audit.py examples/tile.gltf --mips
python scripts/material_audit.py examples/tile.gltf --format 4x4-16 --mips
```

The sample has six exported vertices, a tangent frame, one UV set and one material. Four slots refer to three image indices. Occlusion and metallic-roughness share image 1. One side of the tile is a nonmetal painted patch, the other a metallic patch. The sample is deliberately tiny so every level can be checked by hand.

| Slot | How to interpret it in core glTF | First import check |
|---|---|---|
| Base color | Decode RGB using sRGB, keep alpha linear, multiply by linear factors | Inspect a neutral patch, coverage and any vertex color multiplier separately |
| Metallic-roughness | Linear G roughness, linear B metallic, each with its own factor | Confirm channel selection. Convert roughness to smoothness only when the actual destination expects the matching convention |
| Occlusion | Linear R, with its own strength | Confirm the same packed image is explicitly connected to this slot. Verify UV selection and how indirect light changes |
| Tangent normal | Linear RGB in a +Y tangent convention, scale the decoded XY components and normalize | Match the baker and importer, mesh normals, UV seams, handedness and mirrored islands. Flip a channel only after identifying a convention mismatch |
| Emission | sRGB RGB multiplied by a linear emissive factor | A zero factor suppresses the map. Separate surface brightness, bloom and indirect contribution |

Texture semantics follow the **use** of an image. Treat an image used for both color and data as a review of views and sampling. Some pipelines can provide different sampling behavior without duplicating all bytes. Other pipelines store independent resources. The exported filename cannot answer this. Check how the destination actually imports the map.

At code value 128 an 8-bit channel is about 0.502 as linear data. Decoding that same value through the sRGB curve yields about 0.216. If a roughness map went through the color path by mistake, the material can look far smoother. Use a flat test map and compare the rendered response as the light moves. Confirm with a channel preview in the actual graph. The metadata checker cannot read the intended meaning out of the pixels.

## Find the first failing stage

1. **Geometry.** Compare split vertices across a mirrored edge. The same material can show a seam when the tangent basis changes. Confirm the intended UV set exists on each primitive. Without normals, core importers calculate flat normals and ignore supplied tangents. Missing tangents on a normal-mapped surface call for a compatible generation step. Check the resulting shading under rotation.
2. **Graph.** Compare each slot to the table. Core metallic and roughness factors both default to one. A factor of one leaves the relevant sampled channel unchanged. Without a metallic map a value of one makes the entire surface metallic. Decide whether that matches intent. Check base-color alpha, mask cutoff and whether the shader expects coverage, blend or opacity.
3. **Import.** Record the importer version, texture color interpretation, channel swizzles, compression and mip policy. If the albedo looks right but the wet stripe has no highlight, first verify that roughness varies in the imported graph. If the lobe looks correct but the reflected sign disappears, move to the [reflection comparison](render-choice.md).
4. **Runtime.** Hold camera position, rotate view, then change position. Compare a close material sphere with the actual object at gameplay distance. Inspect thin coverage at grazing angles and through temporal reconstruction. Compare one material, many instances, the lower tier and the first load after a cold start. Record peak memory, film grain and exposure differences separately.

## What the report proves

The reader examines **used** material bindings across all declared mesh primitives, including meshes outside the active scene. It understands core metallic-roughness, normal, occlusion, emission and `KHR_texture_transform` on texture references. It reports effective UVs and checks the original UV as a fallback when the extension is optional. It checks selected accessor metadata and counts. It never imports geometry, evaluates a shader, reads UV values, measures tangent quality or applies an engine-specific graph. Run the [Khronos validator](https://github.com/KhronosGroup/glTF-Validator) to check the format.

- `errors` includes missing required UV sets and incompatible selected attribute counts or types. `review` includes missing generated bases, double-sided surfaces, transparency ordering, a suppressed map, fully metallic intent and color/data sharing. These are inspection leads. A leaf may legitimately be double-sided. A smooth object may intentionally use a constant factor.
- Use a core glTF 2.0 or GLB file up to 256 MiB. Use a diagnostic copy without unsupported required extensions, material extensions or compressed geometry. The tool reports unsupported layouts explicitly. It reads embedded PNG and common JPEG **header dimensions** from base64 data or dedicated buffer views. It cannot validate full pixel data, color correctness, mip content or decoded image quality.
- No URI is followed. For an external image, use `--size 2=2048x1024` for image index 2 after checking the matching source. Repeat per index. Declared sizes are labeled separately from embedded headers. The reader will reject an attempt to override an embedded size. The controls support up to 50,000 primitives and 256 MiB of inspected embedded images.
- For a memory comparison choose `rgba8`, `4x4-8` or `4x4-16`, with the latter two meaning 8 or 16 bytes per 4×4 block. One format applies to every image in this simplified model. `--mips` adds a full chain down to 1×1. Count one copy per used image index. Distinct indices can still refer to an identical file. For actual mixed formats use the [asset sheet](asset-spec-sheet.md) per resource and verify residency in the build.

The 8×4 color image costs 128 + 32 + 8 + 4 = 172 bytes in RGBA8. Each 4×4 image costs 64 + 16 + 4 = 84 bytes. The full sum is **340 bytes**. For 16 bytes per 4×4 block, the 8×4 uses 2 + 1 + 1 + 1 blocks. Each 4×4 image uses three. Eleven blocks cost **176 bytes**. These are ideal storage estimates. They exclude alignment, metadata, temporary copies, streaming and driver costs. The second estimate in the report separates color and data views where the same image serves both.

Optional `--max-mib` tests the one-copy estimate. Unknown sizes give an unknown budget unless the known part already exceeds it. Exit 0 means the selected binding tests and any supplied budget passed. Exit 1 includes a failed check or incomplete requested budget. Exit 2 indicates unsupported or invalid input. A passed metadata check still needs the visual comparison.

## References and project mapping

The [glTF 2.0 specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) and [texture transform extension](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_texture_transform/README.md) define the file side. For destination concepts see [Unreal texture masks](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-texture-masks-in-unreal-engine), [Unity texture sampling settings](https://docs.unity3d.com/cn/6000.0/ScriptReference/TextureImporterSettings-sRGBTexture.html) and [Godot ORM materials](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html). Use the [project version procedure](../../game-director/engine/engine-protocol.md) before changing settings. Record the actual source, intermediate and destination mappings, any conversion and a held-out light or camera. See [materials and technical art](../references/12-materials-pbr-and-tech-art.md).

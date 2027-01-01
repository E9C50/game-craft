# Asset specification · [asset ID and revision]

**Function** — [player decision, view and minimum readable size]. **Owner** — [source and review responsibility]. **Status** — [proposal, integrated or measured]. **Target** — [engine and version if applicable, device, output, tier and concurrent count].

## Source to runtime contract

| Field | Value, units and rationale | Validation in build |
|---|---|---|
| Editable source, rights, version and dependencies | | |
| Export, identifier, axes, units, pivot and orientation | | |
| 2D canvas, visible area, pixels per unit, trim and padding | | |
| 3D bounds, runtime triangles, vertices, material sections and collision | | |
| UV density, seams, bake settings, texture size, format, color space and channels | | |
| Skeleton or frame list, contacts, loop, timing, events and cancel rules | | |
| VFX, audio triggers, priority, maximum overlap, accessibility and fallback | | |
| Import settings with official versioned evidence and a minimum test scene | | |

Keep only applicable rows. Distinguish the full source, runtime export and rendered result. Include a test for changed settings after reimport.

## Cost by tier

| Tier and trigger | Co-visible assets | Texture residency and geometry | CPU, GPU, overdraw or voices | Measured device and capture | First safe cut |
|---|---:|---|---|---|---|
| Near | | | | | |
| Typical | | | | | |
| Distant or reduced | | | | | |

### Optional calculations

Run [art_budget.py](../scripts/art_budget.py) from the game-art directory with Python 3.10+ and no external libraries. JSON output describes arithmetic only. Use lowercase `x` between whole pixel dimensions.

```sh
python scripts/art_budget.py fit 320x180 1366x768
python scripts/art_budget.py project 1280x720 1.5 --span 12
python scripts/art_budget.py project 1920x1080 1.8 --fov 50 --depth 12
python scripts/art_budget.py texture 2048x2048 4x4-16 --mips
python scripts/art_budget.py contrast EEE8D5 243447
```

- **Fit** gives the largest whole-number factor and leftover pixels in left, top, right, bottom order. No fit requires a design choice.
- **Project** assumes height parallel to the screen. Use orthographic vertical span or vertical field of view in degrees and forward depth in the same units as height. Check actual orientation and resolution in the build.
- **Texture** counts one 2D image. `r8` and `rgba8` use 1 and 4 bytes per texel. `4x4-8` and `4x4-16` use 8 and 16 bytes per full or partial block. `--mips` includes all smaller levels. Excludes runtime padding, copies and streaming.
- **Contrast** takes two opaque, already composited SDR sRGB hex samples. Test the worst actual background. A calculated ratio alone cannot prove accessibility.

For a deforming asset, include the [character and wardrobe contract](character-acceptance.md) with bind revision, attachment spaces, supported influence count, physical representations and an actual test pose.

## Approval

State the exact path, worst pose or visual transition, performance evidence, comparison with the [style bible](style-bible.md), known gaps and rollback asset. Attach a reuse and variant rule before scaling production.

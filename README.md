# Game Craft

**English** · [简体中文](README.zh-CN.md)　·　Antigravity plugin　·　**1.2.0**

Describe what a player should feel, where they get stuck, or what you need to ship. Game Craft gives Antigravity four English-language skills for turning that request into a design, a change to an existing project, a production specification or a business decision. You can work in English or Chinese. The skills respond in your language and work together in one conversation.

## Start with a problem

> Players leave during the second level. Check the attached event log. Show where they leave, propose one change and tell me how we would know it helped.

A useful answer separates players who never start from those who fail, retry or crash. It gives counts with their denominators, a ranked explanation, a concrete edit and a way to disprove the explanation. Without a build or event log, the diagnosis stays provisional. Try the [five-player accounting example](skills/game-design/templates/level-flow.md) to see why two groups can both have 50% completion but need different investigations.

| Use this skill | Example request | What to expect |
|---|---|---|
| [game-director](skills/game-director/SKILL.md) | “Two of us have six weeks. What can we finish?” | A one-page pitch, scope cuts, milestones and the riskiest decision to test first |
| [game-design](skills/game-design/SKILL.md) | “Raising damage from 24 to 25 made no difference. Fix the table.” | An updated table, hit thresholds, affected enemies and regression checks |
| [game-art](skills/game-art/SKILL.md) | “Our HD-2D hero floats above the bridge. Give me a fix the artist can use.” | A camera and sprite calculation, foot placement, lighting and a motion check |
| [game-business](skills/game-business/SKILL.md) | “Should this small farming game be paid or free-to-play?” | A recommendation, operating costs, break-even scenarios and player protections |

You can name a skill directly, or describe the outcome. For broad requests the director consults the relevant guides, records reversible assumptions and asks up to three high-impact questions with recommendations. Existing constraints and approvals carry forward. A planning request alone gives no permission to publish, spend, contact players or change a live service.

## What is included

- **Direction.** A [seven-step workflow](skills/game-director/SKILL.md), five production guides, [architecture choices](skills/game-director/architecture/game-programming-patterns.md) and [acceptance checks](skills/game-director/protocol/acceptance.md).
- **Design.** 15 modules from motivation and game feel to difficulty, economies, narrative, multiplayer and playtesting. The [23 genre playbooks](skills/game-design/genres/_index.md) include worked decisions, failure cases and commercial fit. The [review library](skills/game-design/references/15-design-lenses.md) contains 107 original questions in 19 themes.
- **Art and audio.** 16 modules covering composition, characters, environments, animation, effects, interface, lighting, materials, asset pipelines and sound. The four production tracks are [pixel 2D](skills/game-art/styles/pixel-2d.md), [HD-2D](skills/game-art/styles/hd-2d.md), [low-poly 3D](skills/game-art/styles/low-poly-3d.md) and [AAA-quality 3D](skills/game-art/styles/aaa-3d.md).
- **Business.** 10 modules spanning premium sales, free-to-play (F2P), pricing, live operations, Steam and mobile launches, marketing, [measurement](skills/game-business/references/09-analytics-and-ab-testing.md) and [player protection](skills/game-business/references/10-ethics-and-compliance.md).
- **Working materials.** 27 templates, six review checklists, ten optional offline tools, four CSV examples, five JSON fixtures and an original animated glTF strip. Each skill links to its own materials. Keep all four folders together to preserve cross-references.

## Gameplay, realistic 3D and character motion in 1.2

> “Players skip the scanner and get the same reward. Make that decision worth thinking about.”

Follow [motivation](skills/game-design/references/01-fun-and-motivation.md) and [core choices](skills/game-design/references/02-core-loops-and-mechanics.md) through a complete success and failure. Check whether a fallback makes information worthless. For other symptoms, trace the [input window](skills/game-design/references/04-difficulty-and-pacing.md), [damage and counterplay](skills/game-design/references/05-numbers-and-balance.md), [resource flow](skills/game-design/references/06-economy-design.md) or [voluntary return](skills/game-design/references/11-retention-and-long-term-engagement.md).

> “The worker steps up, pulls the brake and turns. The glove slides, the coat clips and the lowest tier loses the cue.”

The [Rain Exchange production track](skills/game-art/styles/aaa-3d.md) follows the station from a scaled blockout and calibrated materials to a crowded device test. Use [human anatomy and topology](skills/game-art/references/14-character-modeling-and-anatomy.md) to check reach, [rigging and physical animation](skills/game-art/references/15-rigging-skinning-and-physics-animation.md) to isolate a moving contact or ragdoll transition, and [garment construction and simulation](skills/game-art/references/16-garment-modeling-and-cloth-simulation.md) to separate fit, collision and rendering. Record the first failure and one held-out pose in the [character acceptance sheet](skills/game-art/templates/character-acceptance.md).

Try the three new checks from the plugin root with Python 3.10 or newer.

```sh
python skills/game-design/scripts/progression.py skills/game-design/examples/salvage.json --free-job 8
python skills/game-art/scripts/skin_audit.py skills/game-art/examples/strip.gltf --max-influences 2
python skills/game-art/scripts/deformation_audit.py skills/game-art/examples/platform.json
```

- The [purchase model](skills/game-design/templates/balance-sheet.md) compares all starting paths. With a free shore job, 57/64 buy by period three. Without that option, 45/64 buy and 1/4 are blocked. Both medians are two periods.
- The [skin checker](skills/game-art/scripts/skin_audit.py) reads supported glTF and GLB exports. On the six-vertex example a one-influence limit flags two vertices. The [probe checker](skills/game-art/scripts/deformation_audit.py) reads measured JSON for local contact, grip alignment, arm reach, capsule clearance, cloth edge strain and settling. A point can cross a proxy between samples.
- These are synthetic checks. No body scan, proprietary asset, engine package or player record is distributed. Offline evidence cannot prove visual quality, game feel, physical accuracy or device performance.

## Design and test a playable slice

The [slice workflow](skills/game-director/templates/slice-handoff.md) separates a text-only concept brief from a later build. It connects the [Metroidvania route audit](skills/game-design/genres/23-metroidvania.md), [code-drawn pixel animation](skills/game-art/references/details/code-pixel-motion.md) and [voluntary replay observations](skills/game-business/templates/demo-observation.md). Each can be used independently. The samples check a map and a move sheet and summarize five synthetic observations. Geometry, actual input feel and player choice still require separate evidence.

```sh
python skills/game-design/scripts/route_audit.py skills/game-design/examples/canal.json
python skills/game-art/scripts/motion_audit.py skills/game-art/examples/exchange.json
python skills/game-business/scripts/demo_return.py skills/game-business/examples/observations.json
```

## Install or update

For a first global install, clone the public repository in PowerShell or a POSIX shell with Git installed. No GitHub sign-in is needed to download it.

```sh
git clone https://github.com/E9C50/game-craft.git "$HOME/.gemini/config/plugins/game-craft"
```

For a ZIP install, extract the plugin once so the manifest sits directly at `~/.gemini/config/plugins/game-craft/plugin.json`. On Windows, `~` is your user profile. Avoid a second nested `game-craft` folder. Choose one installation method. If the plugin is already present, preserve local changes before updating.

To update a Git installation, check its status first. With a clean working tree, fast-forward to the current branch.

```sh
git -C "$HOME/.gemini/config/plugins/game-craft" status --short
git -C "$HOME/.gemini/config/plugins/game-craft" pull --ff-only
```

Open the Plugins view in Antigravity and check that **Game Craft** is enabled. Start a fresh conversation if an existing session still shows older instructions. When the [Antigravity CLI](https://antigravity.google/docs/cli-install) is available, the following checks should show four skills and an installed plugin. See the [official plugin guide](https://antigravity.google/docs/plugins) for discovery and conflicting installs.

```sh
agy plugin validate "$HOME/.gemini/config/plugins/game-craft" --strict
agy plugin list
```

## Optional calculations

The guides work without Python. To run the examples from the plugin root, use Python 3.10 or newer. The scripts use only the standard library. On Windows, substitute `py -3` for `python` if appropriate. The commands below use synthetic data and write to the terminal.

```sh
python skills/game-design/scripts/balance.py combat skills/game-design/examples/combat.csv
python skills/game-design/scripts/level_flow.py skills/game-design/examples/level-flow.csv --as-of 2026-01-03T00:00:00Z
python skills/game-art/scripts/art_budget.py fit 320x180 1366x768
python skills/game-business/scripts/decision_math.py breakeven --price 12 --fixed 42000 --variable 0.50 --fee 0.25 --refunds 0.05
```

| Tool | Example result and limits |
|---|---|
| [Balance](skills/game-design/templates/balance-sheet.md) | Against 100 HP and 4 armor, 24 and 25 damage both take five hits. At 29 damage, four hits take 1.7 seconds. Also covers inventory flow and independent drops with an optional guarantee. Use the game's actual damage and rounding rules when they differ. |
| [Level flow](skills/game-design/templates/level-flow.md) | Four mature entrants, one pending and one duplicate event. Checks starts, retries, clears and crashes. Use minimized, authorized records from one level and build. Counts alone cannot establish a cause. |
| [Art budget](skills/game-art/templates/asset-spec-sheet.md) | A 4× image leaves 43 pixels on each side and 24 above and below. Also estimates camera projection, texture allocation and SDR contrast. Confirm on the target device. |
| [Decision math](skills/game-business/templates/pricing-analysis.md) | The illustrative order contributes 8.05. Covering 42,000 takes 5,218 orders. Also supports [independent binary experiment planning and comparisons](skills/game-business/references/09-analytics-and-ab-testing.md). Replace the sample fees and refund model with real terms. |

## Evidence and limits

For work in **Unreal Engine, Unity or Godot**, the [engine procedure](skills/game-director/engine/engine-protocol.md) calls for current official documentation and the project's exact engine, package and target versions. Version-sensitive answers should include dated links, a local check and any missing evidence. No engine manuals, editor extensions or hosted services are bundled. Store terms and regional obligations also require fresh checks. A checklist cannot grant legal clearance.

The source maps cover a core shelf of 51 books and papers in [design](skills/game-design/SOURCES.md), [art](skills/game-art/SOURCES.md), [business](skills/game-business/SOURCES.md) and [production](skills/game-director/SOURCES.md), plus a separate programming reference and [specialist technical sources](skills/game-art/SOURCES.md#specialist-references-beyond-the-book-shelf). The maps identify edition differences, selected-page coverage and additional official resources. The plugin contains original summaries and applications. Source books, extracts and private reading notes stay outside the distribution.

## Verify the package

```sh
python -B tests/verify.py
```

This runs integrity checks, executable examples and boundary tests, including [110 scenario checks](tests/scenarios.md) for guide reachability and evidence coverage. The scenario table also gives a rubric for future answer reviews. These checks do not run another model, launch a trial game or measure real players. A playable pilot remains a separate decision.

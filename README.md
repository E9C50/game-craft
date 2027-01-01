# Game Craft

**English** · [简体中文](README.zh-CN.md)　·　**1.4.0**　·　Antigravity · Codex · Claude Code · DeepSeek Harness

Describe what a player should feel, where they get stuck, or what you need to ship. Game Craft provides four English-language skills for turning that request into a design, a change to an existing project, a production specification or a business decision. You can work in English or Chinese. The skills respond in your language and work together in one conversation.

## Explore the skills

The [Chinese capability map](assets/maps/1.4.0/outline.zh-CN.md) covers 93 topics and 81 supporting files in Game Craft 1.4.0. Each entry describes a problem, a method, a deliverable and a way to check it. The 12 task routes connect skills across a project.

[View the overview](assets/maps/1.4.0/overview.zh-CN.png) · [Offline interactive map](assets/maps/1.4.0/game-craft.zh-CN.html) · [Editable XMind](assets/maps/1.4.0/game-craft.zh-CN.xmind) · [PDF atlas](assets/maps/1.4.0/game-craft.zh-CN.pdf)

Download the HTML file and open it in a browser to search offline. For a worked example, see PDF page 6. Pages 70–78 cover digital humans and pages 79–85 cover rendering, reflections and atmosphere. The map is optional and does not need to be installed.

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

## Install the same skills across tools

Download the [public ZIP](https://github.com/E9C50/game-craft/archive/refs/heads/main.zip) or run `git clone https://github.com/E9C50/game-craft.git`. No GitHub sign-in is required. Extract it and open a terminal in the folder containing `plugin.json`. All four hosts use the same [Agent Skills](https://agentskills.io/specification) folders. The Antigravity plugin is optional.

| Local host | Default project directory | Default personal directory | How to try it |
|---|---|---|---|
| [Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills` | `~/.agents/skills` shared or `~/.gemini/config/skills` native | Select `game-art` in the skills list or ask for a material review |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills` | `~/.agents/skills` | Type `$game-art` or inspect `/skills` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills` | `~/.claude/skills` | Type `/game-art` in a new session |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.md) | `.agents/skills` shared or `.dsh/skills` native | `~/.agents/skills` shared or `~/.dsh/skills` native | Ask the agent to use `game-art` and identify the guide it loaded |

**No Python required for manual installation.** Copy the four `game-*` directories from `skills/` as siblings into the chosen directory. The resulting path ends in `skills/game-art/SKILL.md`. Do not copy an extra wrapping directory. Here `~` means your user profile. For a single project, use that project's root. Install on the machine running the agent. Local copies do not automatically transfer to remote sessions.

**Optional installer, Python 3.10+ with the standard library.** This example selects only the shared personal directory used by Antigravity, Codex and DeepSeek Harness. Run the first command to preview, read every path, then apply and verify if intended. Use `py -3` on Windows or `python3` on macOS and Linux as needed.

```sh
python tools/install.py --target shared
python tools/install.py --target shared --apply
python tools/install.py --target shared --check
```

- Add `--project "/path/to/existing/project"` to each command to limit changes to a project. For an explicit skills directory, replace the target and project options with `--dest "/path/to/skills"`.
- `--target claude` selects only Claude Code. `codex` selects shared, `antigravity` selects the native personal directory or shared project directory, and `deepseek` selects the native directory. Other tools may also see a shared location.
- **`--target all` is the default.** It selects the shared directory **and Claude Code**. A custom `DSH_AGENTS_HOME` adds a shared root. Personal native installs respect `DSH_HOME` and [`CLAUDE_CONFIG_DIR`](https://code.claude.com/docs/en/settings). Use absolute paths for these variables.
- [The installer](tools/install.py) reports each folder's **previous** state. Preview writes nothing. `--apply` installs missing skills or updates complete, unmodified recognized releases. `--check` compares all files without editing. Exit 0 indicates success, 1 a conflict or incomplete check, 2 an input or filesystem error. Local edits, extra files or links require manual review. Keep a backup of custom work. To update, use a fresh release and repeat the same target and scope.
- Reopen the host and verify the path it loaded. Antigravity prefers its native personal directory over shared. DeepSeek Harness favors native over shared at the same scope. Codex can list multiple matches. Keep duplicate copies in sync or choose one. If you already use the plugin, skip a second native Antigravity copy.

## What is included

- **Direction.** A [seven-step workflow](skills/game-director/SKILL.md), five production guides, [architecture choices](skills/game-director/architecture/game-programming-patterns.md) and [acceptance checks](skills/game-director/protocol/acceptance.md).
- **Design.** 15 modules from motivation and game feel to difficulty, economies, narrative, multiplayer and playtesting. The [29 genre playbooks](skills/game-design/genres/_index.md) include worked decisions, failure cases and commercial fit. Guides cover match and merge, collection RPGs, auto battlers, service RPGs and MMOs, fighting games, and stealth and immersive simulations. The [review library](skills/game-design/references/15-design-lenses.md) contains 107 original questions in 19 themes.
- **Art and audio.** 19 modules covering composition, characters, environments, animation, effects, interface, lighting, materials, asset pipelines and sound. The four production tracks are [pixel 2D](skills/game-art/styles/pixel-2d.md), [HD-2D](skills/game-art/styles/hd-2d.md), [low-poly 3D](skills/game-art/styles/low-poly-3d.md) and [AAA-quality 3D](skills/game-art/styles/aaa-3d.md).
- **Business.** 10 modules spanning premium sales, free-to-play (F2P), pricing, live operations, Steam and mobile launches, marketing, [measurement](skills/game-business/references/09-analytics-and-ab-testing.md) and [player protection](skills/game-business/references/10-ethics-and-compliance.md).
- **Working materials.** 33 templates, six review checklists, 18 optional offline tools, five CSV examples, eight JSON fixtures and two original glTF assets. Each skill links to its own materials. Keep all four folders together to preserve cross-references.

## New in 1.4.0 · Make a decision from project files

Attach the relevant export and say what you want to change. The [worked handoff](skills/game-director/templates/project-evidence.md) connects four roles in one example. The tools run locally with Python 3.10+ and no third-party dependencies. Use the actual game rules, authorized data and version-matched engine checks for a real project.

| What you need to decide | What the example shows |
|---|---|
| [Can two people deliver four stations?](skills/game-director/templates/delivery-calendar.md) | Each owner has 24 available hours. Even the fast four-stop plan misses one final check. Two fit in the slower case. |
| [Make this fight four hits](skills/game-design/templates/balance-sheet.md#change-the-smallest-shared-value-that-works) | The nearest legal damage is 29. An explicitly linked armored target loses immunity. Protect it and the calculator explains the conflict without writing a file. |
| [How many visits to earn a character?](skills/game-design/templates/balance-sheet.md#check-the-time-to-a-reward-and-the-actual-remaining-pool) | Two contracts per visit, 20% chance and a guarantee on six give 2.0496 mean visits. A separate finite-pool mode accounts for held copies. |
| [Is the PBR material wired correctly?](skills/game-art/templates/material-import.md) | Check channel usage, color and data views, UV sets and storage. Four texture slots use three images on the sample. |
| [Does the cheaper character rig still work?](skills/game-art/templates/character-acceptance.md#measure-the-effect-of-pruning) | Reducing the strip to one influence per vertex gives zero displacement at rest and about 32.23 mm at the bend. |
| [Do we need reflection and volumetric fog?](skills/game-art/templates/render-choice.md) | Only local reflection preserves the required cue within the supplied frame and memory limits. Missing visual reviews prevent selection. |
| [Who came back to play?](skills/game-business/templates/cohort-return.md) | D1 opens are 2/3 in both arms, qualifying play is 1/3 versus 2/3. A delayed D7 receipt changes the result at the next snapshot. |

Run these read-only examples from the full package root. The figures are synthetic and establish no real performance, appearance or player outcome.

```sh
python skills/game-director/scripts/schedule.py skills/game-director/examples/stations.json
python skills/game-design/scripts/combat_tune.py skills/game-design/examples/combat.csv --row baseline --hits 4
python skills/game-design/scripts/reward_odds.py guarantee 0.2 --guarantee-on 6 --per-session 2
python skills/game-art/scripts/material_audit.py skills/game-art/examples/tile.gltf --mips
python skills/game-art/scripts/skin_motion.py skills/game-art/examples/strip.gltf --keep 1 --hz 4
python skills/game-art/scripts/render_compare.py skills/game-art/examples/reflection.json
python skills/game-business/scripts/cohort_audit.py skills/game-business/examples/returns.csv --as-of 2026-01-10T12:00:00Z --lag-hours 2
```

## Realistic lighting and digital humans

> “A wet platform must reflect the station sign on a small handheld. Can we keep 60 fps? Do we need every lighting effect?”

Start with what the player must see and how it can fail. The [rendering pipeline](skills/game-art/references/17-rendering-pipeline-and-performance.md) compares real-time and offline work, camera, exposure, material import, light transport, reconstruction and display. At 60 fps the interval is 16.67 ms. Benchmark the same camera turn on the target device, including warm and cold runs.

- **Materials and reflections.** Calibrate dry brick and wet patches under a known light. Diffuse and specular response are part of shading. Try a reflection probe for broad shapes. If the sign slips or vanishes when it moves off screen, test a local planar reflection or a simplified mirrored sign with occlusion.
- **Indirect light and air.** Bake a static station and light moving actors from probes. Test dynamic GI if large changes invalidate the bounce. Haze over distance comes from extinction and scattering. Sky reflected in water is a surface effect. Reserve volumetric fog for visible shafts or spatial changes that justify the measured cost. See [light transport and atmosphere](skills/game-art/references/19-light-transport-and-atmosphere.md).
- **A believable person.** The [digital human guide](skills/game-art/references/18-digital-human-performance.md) stages five seconds of eye contact with a lamp, a grip, a spoken line and release. Check the skull, mouth and eyelid loops, skin scattering, eye targets, expression combinations, weight transfer and hand contact before adding strand, cloth or soft-tissue simulation. Repeat at the actual gameplay distance.

Record the shot in the [measurement sheet](skills/game-art/templates/shot-and-performance.md). Run these optional examples from the package root.

```sh
python skills/game-art/scripts/art_budget.py light 1000 0.18 --incidence 60 --view 75
python skills/game-art/scripts/art_budget.py air 30 0.04 --signal 10 --background 2 --veiling 3
python skills/game-art/scripts/shot_audit.py skills/game-art/examples/shot.json
```

With these inputs the matte patch gives about 28.65 cd/m². Uniform air transmits about 30.12% over 30 m. The shot permits one displayed interval over budget, up to 20 ms. The supplied 18 ms passes. Changing it to 45 ms in a copy fails at frame 143. These are synthetic checks on exported measurements. They cannot certify the appearance or speed of a finished scene.

## Gameplay, realistic 3D and character motion

> “Players skip the scanner and get the same reward. Make that decision worth thinking about.”

Follow [motivation](skills/game-design/references/01-fun-and-motivation.md) and [core choices](skills/game-design/references/02-core-loops-and-mechanics.md) through a complete success and failure. Check whether a fallback makes information worthless. For other symptoms, trace the [input window](skills/game-design/references/04-difficulty-and-pacing.md), [damage and counterplay](skills/game-design/references/05-numbers-and-balance.md), [resource flow](skills/game-design/references/06-economy-design.md) or [voluntary return](skills/game-design/references/11-retention-and-long-term-engagement.md).

> “The worker steps up, pulls the brake and turns. The glove slides, the coat clips and the lowest tier loses the cue.”

The [Rain Exchange production track](skills/game-art/styles/aaa-3d.md) follows the station from a scaled blockout and calibrated materials to a crowded device test. Use [human anatomy and topology](skills/game-art/references/14-character-modeling-and-anatomy.md) to check reach, [rigging and physical animation](skills/game-art/references/15-rigging-skinning-and-physics-animation.md) to isolate a moving contact or ragdoll transition, and [garment construction and simulation](skills/game-art/references/16-garment-modeling-and-cloth-simulation.md) to separate fit, collision and rendering. Record the first failure and one held-out pose in the [character acceptance sheet](skills/game-art/templates/character-acceptance.md).

Try these three checks from the package root with Python 3.10 or newer.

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

## Optional Antigravity plugin installation and updates

If you want plugin management in Antigravity, clone the public repository in PowerShell or a POSIX shell with Git installed. No GitHub sign-in is needed to download it.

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

The guides work without Python. To run the examples from the package root, use Python 3.10 or newer. The scripts use only the standard library. On Windows, substitute `py -3` for `python` if appropriate. The commands below use synthetic data and write to the terminal.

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

The source maps cover a core shelf of 51 books and papers in [design](skills/game-design/SOURCES.md), [art](skills/game-art/SOURCES.md), [business](skills/game-business/SOURCES.md) and [production](skills/game-director/SOURCES.md), plus a separate programming reference and [specialist technical sources](skills/game-art/SOURCES.md#specialist-references-beyond-the-book-shelf). The maps identify edition differences, selected-page coverage and additional official resources. The package contains original summaries and applications. Source books, extracts and private reading notes stay outside the distribution.

## Verify the package

```sh
python -B tests/verify.py
```

This runs integrity checks, executable examples and boundary tests, including [156 static scenario checks](tests/scenarios.md) for guide reachability and evidence coverage. The scenario table also gives a rubric for future answer reviews. These checks do not run another model, launch a trial game or measure real players. A playable pilot remains a separate decision.

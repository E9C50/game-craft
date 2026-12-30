# Engine work with current official evidence

Before giving version-sensitive steps or implementing engine code, identify the actual project, check the current official documentation and verify the result in that context. Keep engine manuals and copied API catalogs outside this plugin.

## Establish the baseline

| Engine | Inspect locally | Official starting points |
|---|---|---|
| Unreal Engine | Project descriptor, EngineAssociation, installed editor or source-build version, enabled plugins and target platform. A custom association may identify a build indirectly | [Documentation](https://dev.epicgames.com/documentation/en-us/unreal-engine) and the selected version's API, release and migration pages |
| Unity | ProjectSettings/ProjectVersion.txt, Packages/manifest.json, lock file, renderer and target. Editor and package versions can differ | [Manual](https://docs.unity3d.com/Manual/index.html), [Scripting API](https://docs.unity3d.com/ScriptReference/) and documentation for the installed package version |
| Godot | project.godot, rendering settings, add-ons, executable or editor version and export target. Feature tags alone need not identify the installed patch | [Stable documentation](https://docs.godotengine.org/en/stable/) and the project's version selector, class reference and migration guide |

1. Identify whether the user wants a change to an existing project, an upgrade, a fresh project or a comparison. For a new project without a version preference, verify the current supported stable choices and release notes. Keep previews and experimental features opt-in.
2. Find the **specific official page** for the API, editor option, supported platform and package. Check the current stable description and the project's version. Record the page title, link, version and check date. A search snippet, a landing page or an old example cannot establish compatibility.
3. When current and installed versions diverge, explain the applicable behavior and any deprecation or migration path. Prefer a supported implementation for the actual project. A request to fix an existing game does not imply permission to change engine version, switch renderer or overwrite assets.
4. Inspect the established build and test workflow. Use available native tools or a configured editor integration only when needed. Prefer the project's own import and serialization tools for fragile scene data and binary assets. Keep generated artifacts and source changes distinct.
5. Make the smallest coherent change. Re-open or build, run the affected path plus one regression, and verify a clean reload when assets or settings change. For device-dependent behavior distinguish editor preview, exported build and hardware measurement. Record exact commands and results.
6. If current evidence is unavailable, state what is unverified. Continue an engine-neutral design, local behavior check or data change where safe. Avoid inventing commands, method names or compatibility. Where sources disagree, quote the version scope in plain language and use a minimal local reproduction to resolve it.

## Work with the available tools

- **Unreal.** If the project has an authorized editor bridge such as unreal-mcp, inspect its actual capabilities before use. Record the asset path and current map. Apply a small reversible change, validate in the editor and reopen the saved asset. Keep binary assets in native tools.
- **Unity.** Respect the existing editor, package lock, asset identifiers and serialization workflow. Check play mode and a target build when the change crosses the player boundary. Preserve metadata when moving an asset through supported tools.
- **Godot.** Use text scenes and scripts when their format matches the project. Preserve resource identifiers, verify dependencies and reopen the scene with the matching editor. Check the export separately when required.
- **3D assets.** With an available Blender integration, work on a copy, record units, axes and export settings, then reimport a representative asset and verify scale, materials, animation and collision. Without a compatible tool report which artifact was produced and which visual checks remain.

## When no engine is chosen

Evaluate candidate engines against the same goal, team's experience, required SDKs, hardware and input, production pipeline, licensing, supported exports and cost of a representative slice. A lightweight 2D project may justify testing Godot first. A project built around a specific mobile SDK should confirm actual package support in Unity and alternatives. A high-fidelity world may justify an Unreal rendering probe. HD-2D and low-poly describe visual approaches and do not require a particular engine. Check current official terms before discussing cost or distribution. Offer one recommendation and the decisive trade-off.

## Evidence record

| Project version and platform | Question | Official page, version and date | What was applied | Local check | Remaining gap |
|---|---|---|---|---|---|
| | | | | | |

A script that parses, a scene that opens and a game that runs on the target device establish different things. Report exactly which check ran. Use [architecture](../architecture/game-programming-patterns.md) for state or data ownership and [acceptance](../protocol/acceptance.md) for delivery.

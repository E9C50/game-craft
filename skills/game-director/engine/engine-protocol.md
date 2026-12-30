# Engine protocol: always use the latest official documentation

Game engines change every few months. APIs get renamed, features get replaced, and
best practices move. Remembered knowledge is often outdated. This skill therefore
contains **no engine API reference**. Look it up live, every time.

## Procedure

1. **Identify engine and version.** Check the project files first:
   - Godot: `project.godot` (`config/features` lists the version).
   - Unity: `ProjectSettings/ProjectVersion.txt`.
   - Unreal: the `.uproject` file (`EngineAssociation`).
   If there is no project yet, pick the engine with the decision table below and use
   the latest stable release, unless the boss or team already uses another version.
2. **Read the official docs for that version before writing code or giving steps.**
   - Godot: https://docs.godotengine.org/en/stable/ (switch the version selector if the project is not on stable)
   - Unity: https://docs.unity3d.com/Manual/index.html and the Scripting API for the project's version
   - Unreal: https://dev.epicgames.com/documentation/en-us/unreal-engine (select the project's version)
   Also check release notes or upgrade guides when the feature is new or recently changed.
3. **Prefer current features.** If the docs mark something deprecated or replaced, use the replacement.
4. **Cite.** In the deliverable, list the doc pages you relied on and the engine version.
5. **Verify.** Run or open the result when tools allow. Otherwise label it untested.
6. **Never invent APIs.** If the docs do not confirm something, say so and propose a way to check it.

## Choosing an engine (when the boss has not)

| Situation | Recommend | Reason |
|---|---|---|
| 2D, pixel art, small 3D, fast iteration, want the AI to edit everything directly | Godot | Scenes and scripts are plain text; lightweight; free and open source |
| Mobile-first, large asset-store needs, many platform SDKs (ads, IAP) | Unity | Mature mobile ecosystem and third-party SDK support |
| High-end 3D, AAA-like lighting, large worlds, HD-2D look | Unreal | Strongest rendering and lighting out of the box |
| Team already knows an engine | That engine | Experience beats theoretical fit |

Always check current licensing/fees on the engine's official site before recommending.

## How directly the AI can work in each engine

| Engine | Direct editing | Practical approach |
|---|---|---|
| Godot | High: `.tscn`, `.tres`, `.gd` are text | Write scenes, resources and scripts directly; run headless checks where available |
| Unity | Medium: C# is text; scenes/prefabs are YAML and fragile | Write C# freely; build scenes through editor scripts rather than hand-editing YAML |
| Unreal | Low for assets: Blueprints and `.uasset` are binary | Use C++, editor Python scripting, or an Unreal editor MCP server if one is available |

If tool servers are available in the environment (for example an Unreal editor MCP
server or a Blender MCP server), use them to act directly: build levels, place
assets, model low-poly props, import assets.

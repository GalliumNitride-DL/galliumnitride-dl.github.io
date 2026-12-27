# Agent skills

A skill gives a compatible agent a set of task instructions, examples and reference files. Pick the skill that matches what you want to do. For a first session, **dlfc-level** covers the editor and ordinary level edits.

| Download | What it helps with | Example request |
|---|---|---|
| [dlfc-level.zip](/downloads/dlfc-level.zip) | Hierarchy, assets, triggers, tracks and playtest checks | “Trace the receivers of Bridge.Open. Leave the level and view unchanged.” |
| [dlfc-shader-graph.zip](/downloads/dlfc-shader-graph.zip) | Port types, graph validation and compiled instructions | “In Shader Lab, explain how the glass material uses opacity. Leave its graph intact.” |
| [dlfc-lua.zip](/downloads/dlfc-lua.zip) | Script design, callbacks and checkpoint handling | “Draft a turn counter that rewinds on a Crown. Include its properties and a short playtest plan.” |

## Install a skill

1. Download a ZIP and inspect the included `SKILL.md` and reference files.
2. Extract the skill folder into the skills directory for your client. Keep the folder name and its contents together. A default Codex installation should have a file such as `~/.codex/skills/dlfc-level/SKILL.md`. Check for an extra folder between `dlfc-level` and `SKILL.md` if the skill does not appear.
3. Reload the client's skill list or start a new session. Select the skill by name. In clients that support explicit mentions, try `$dlfc-level`.
4. Ask the agent to explain its plan before it changes a level.

The reference files work offline. Reading or changing the open level also requires a [live connection](Connection.md). A skill grants no additional access. In particular, a Lua skill can help prepare code and property definitions while you review and attach the script in DLFC.

## Keep the skill current

When the editor changes, install a matching skill release. Keep personal edits separately. If a bundled example and the live tool disagree, ask the agent to inspect the connected tool's argument schema before attempting the command. See the [tool reference](Tools.md) for the expected results.

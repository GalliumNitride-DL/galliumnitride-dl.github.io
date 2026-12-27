# DLFC creator guide

Build a level around a moving Line. Set the path and camera, time the turns to music, and see how the level behaves when you return to a Crown. This edition covers **DLFC 0.5**.

## Find your way

- [Start here](Guide/start.md): make your first level.
- [Editor interface](Guide/interface.md): find the workspace and controls.
- [Reference](#look-something-up): find module guides and details.

## Build your first level

1. [Set up a Line, camera and ground](Guide/start.md). Try a short playtest and record its path.
2. [Navigate the editor](Guide/editor.md) with a mouse and keyboard, or use [touch controls](Guide/touch.md) in landscape.
3. [Create your first camera move](Guide/keyframes.md) and [shape its timing](Guide/curves.md).
4. [Test a checkpoint](Guide/checkpoints.md), then [save a shareable bundle](Guide/files.md).

## Learn from a sample

Choose **File → Open Bundle** to open a downloaded level. Use **Save As** to experiment on a separate copy.

| Sample | What to inspect |
|---|---|
| [Model Lab](Guide/models.md) | Import one FBX, pose two lids independently and share their materials. |
| [Particle Lab](Guide/particles.md) | Change a burst, check its collisions and link a force field. |
| [Shader Lab](Guide/shader-lab.md) | Inspect glass, animated ribbons and a depth filter. |
| [Script Lab](Scripting/ScriptLab.md) | Trace three pulses through a bridge and check the counters after a rewind. |

## Look something up

| Topic | Reference |
|---|---|
| Animation | [Property paths](Guide/properties.md) and [material animation](Guide/materials.md) |
| Rendering | [Water](Guide/water.md) and [post-processing](Guide/post-processing.md) |
| Shader Graph | [Get started](ShaderGraph/README.md), [browse 92 nodes](ShaderGraph/Nodes/README.md) or [try a recipe](ShaderGraph/Examples.md) |
| Scripting | [First script](Scripting.md), [Lua API](Scripting/README.md) and [three runnable examples](Scripting/Examples.md) |
| Automation | [Connect an agent](MCP/README.md), [browse MCP tools](MCP/README.md#tool-reference) and [download creator skills](MCP/README.md#optional-agent-skills) |

# Advanced Topics

This part of the Manual explains the editor's controls. You can look up a field here without reading the pages in order. If a field seems to be missing, check what you have selected and which mode you're using. For example, a **Follow Camera** has a **Follow Line** field. A **Keyframe Camera** has no Line to follow.

If you're opening the editor for the first time, [Get Started](Beginner/README.md) introduces these controls as we make a level together.

## Where is the control?

| Where you're working | What you'll find |
|---|---|
| [Editor Controls](controls.md) | [Toolbar and Preferences](interface.md), [desktop navigation and Timeline](editor.md), [selection, fields and History](selection.md), [touch controls](touch.md) and [saving levels](files.md). |
| [Object Types](objects.md) | Shared [Transform and Enabled](transforms.md) fields and the Inspector for each type of object. |
| [Asset System](assets.md) | Asset creation, import and references. See [models](models.md), [materials](materials.md) and [images and fonts](images.md) for their individual settings. |
| [Level Settings](settings.md) | Music, gravity, fog, [lighting and skyboxes](lighting.md), [post-processing](post-processing.md), [statistics and checks](checks.md). |
| [Animation System](animation.md) | Track timing, property nodes and special nodes. Look up [animatable properties](properties.md) by name or path and [easing and curves](curves.md) by interpolation mode. |
| [Keyframe Animations](keyframes.md) | Clip time, the different controls for a row and a key, recording edits and capturing a camera view. |

## Which object or asset?

| Selection | Related fields |
|---|---|
| [Mesh](mesh.md) | Geometry, material slots and collision. A Mesh in the Hierarchy uses assets you can edit separately in Assets. |
| [Sprite or Text](sprite-text.md) | Image, font, layout and orientation. |
| [Light](light.md) or [Water](water.md) | Light type, shadows, waves, reflection and refraction. |
| [Camera](cameras.md) | What a camera follows, how much it sees and how several cameras share the picture. |
| [Line](line.md) | Movement, turns, waypoints, recording and Road Maker. |
| [Crown or Diamond](checkpoints.md) | Pickups, saved Line data and what happens on respawn. |
| [Trigger](triggers.md) | Activation, action order, gameplay changes and broadcast channels. |
| [Particle System or Particle Force Field](particles.md) | Distributions, emitter modules, interactions with the scene and rendering. |
| [Shader Graph](../ShaderGraph/Examples.md) | The graph editor, Lit and Screen Filter outputs, exposed properties and previews. The [Node Library](../ShaderGraph/Nodes/README.md) lists the ports on each node. |
| [Script](../Scripting.md) | Targets, attachments, per-instance properties and diagnostics. The [Scripting Reference](../Scripting/README.md) lists the Lua callbacks and members. |

For examples of these systems working together, see [Model Lab](Samples/Model.md), [Particle Lab](Samples/Particle.md), [Shader Lab](shader-lab.md) and [Script Lab](../Scripting/ScriptLab.md).

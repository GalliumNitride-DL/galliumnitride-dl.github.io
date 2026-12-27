# Shader Graph

[Creator guide](../README.md) | **[Look up a node](Nodes/README.md)**

DLFC 0.5 lets you combine nodes into a material or a full-image effect. Start with a visible change, then connect one more input at a time.

| I want to… | Start here |
|---|---|
| Make a glowing band, glass, ripples or a depth fade | [Four recipes](Examples.md) |
| Look up a socket, option or formula | [92 nodes by category](Nodes/README.md) |
| Understand a rejected connection or a missing input | [Types and stages](Types.md) |
| Read the compiler output or reduce cost | [Instructions and performance](Performance.md) |
| Edit a graph with an agent | [Runtime MCP](../MCP/README.md) |
| Explore a finished scene | [Shader Lab walkthrough](../Guide/shader-lab.md) and [bundle](/samples/Shader%20Lab.dlfclevel) |

## First material

1. In **Assets**, create a Material. Assign it to a Mesh and select the material. Start in **Opaque** mode. Choose **New Graph** in the Shader field. You can also create a **Lit** graph under **Assets → + → Create → Shader Graph** and assign it to the material.
2. Open **Edit Graph**. Choose **Add Node → Procedural → Checkerboard**. Connect **Out** to **Output → Base Color**. Its scalar result fills R, G and B. On a plane with regular UV0, expect eight squares per axis.
3. Insert **Rotate** before Checkerboard. Connect **Rotate → Out** to **Checkerboard → UV** and set **Radians** to 0.65. Only the sampling coordinates turn. Replace Rotate with **Polar Coordinates** to wrap the grid around the center.
4. Try the sphere, cube and plane in the preview. Select the intended material to include its settings. The default preview material lets you experiment without changing an asset. Check **Camera Preview** for actual scene lighting.

| [UV0](Nodes/Input.md#uv) | [Rotate](Nodes/UV.md#rotate) | [Polar Coordinates](Nodes/UV.md#polar) |
|---|---|---|
| ![Square grid](/media/shader-graph/uv.png) | ![Rotated grid](/media/shader-graph/rotate.png) | ![Polar grid](/media/shader-graph/polar.png) |

These are CPU interpreter samples. Dark blue means zero, cyan means one and the gold line marks the bottom edge. The material in the exercise uses black and white.

## A screen-space gradient

Connect **Screen Position → Y** to **Gradient → T**. Connect its color output to **Base Color** and choose the two endpoint colors. Move the camera. The gradient stays aligned to the screen as the mesh moves. Each preview uses the coordinates of its own camera, with zero at the bottom.

## Choose the right target

| | Lit | Screen Filter |
|---|---|---|
| Assign to | A material | **Level Settings → Post-processing → + Add Effect → Screen Filter** |
| Affects | Surface channels and vertex displacement | The composed image entering this effect |
| Animated properties live on | The material | The individual effect in scene animation |
| Useful starting input | [Material Inputs](Nodes/Input.md#material) | [Sample Input](Nodes/Texture.md#sampleInput) |
| Check the result | Viewport and Camera Preview | Camera Preview, in the intended stack order |

Pick the target when creating the graph. You cannot change it afterward. A new filter passes the previous image through. Place **One Minus** between Sample Input RGB and Base Color for a quick inversion test. Reorder the effect to see which preceding effects it processes.

## Edit efficiently

- **Find and connect.** Use Space or right-click the canvas. Drag between ports or release a wire in empty space to search for a compatible node. Select a wire and press Delete to disconnect it.
- **Navigate.** Scroll to zoom. Middle-drag or Space-drag to pan. Press F to frame selected nodes or **Frame All** to show everything. On touch, pan on the empty canvas and pinch to zoom. Toggle the sidebar for more room.
- **Edit values.** Click a value on the node. Tab and Shift+Tab move among components. Click away, press Enter or Escape to apply. Ctrl+Z discards the open draft. Finishing a vector is one undo step. A connected input uses its wire.
- **Edit a color.** Click the color on a node to open its picker, even with the sidebar hidden.
- **Reuse.** Ctrl+C, Ctrl+V and Ctrl+D work on nodes. Pasting between graphs can copy referenced properties. The single Output stays in place.
- **Expose and animate.** Add a property in the sidebar, set its default and drag it onto the canvas. Expose it for per-material or per-filter overrides. Give a Float a range for a slider. See [animating a material](../Guide/materials.md#animate-a-material).
- **Keep changes local.** Two meshes using one material share its animation. Make the material unique before editing just one. Two materials using one graph share its wiring. Make the graph unique on the selected material before rewiring only that material. Reset All Properties clears the instance's overrides.

A displacement affects rendering only. Colliders, the Line's path and its movement logic keep their original positions. Playtest a displaced floor or obstacle before sharing.

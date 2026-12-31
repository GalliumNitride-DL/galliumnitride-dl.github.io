# Shader Reference

In the [Manual](Examples.md), we use a shader graph to change the appearance of a material or apply an effect to the camera image. Either way, the graph has a single **Output** node. What you connect to its inputs determines what you see.

This section explains what each node does and how you can connect it to other nodes. You'll also find the instructions the editor generates for a typical use of each node.

| Question | Reference |
|---|---|
| Which node provides a value? | [Node Library](Nodes/README.md) groups all 92 nodes by category. |
| Why won't these ports connect? | [Data types and execution stages](Types.md) covers conversions, defaults and stage restrictions. |
| What does a graph cost? | [Compiler output and limits](Performance.md) explains the Instructions view, budgets and failure modes. |

You can open [Shader Lab](../Guide/shader-lab.md) to inspect some finished graphs.

## Choose a target

Each graph has one target, chosen at creation. A Lit graph can serve many materials. A Screen Filter graph can appear several times in a post-processing stack.

| | Lit | Screen Filter |
|---|---|---|
| Assign to | A material's **Shader** field | A **Screen Filter** effect in Level Settings |
| Inputs specific to this target | Material channels, mesh positions, normals, vertex colors and UV1 | Previous effect's image, opaque depth, normals and reconstructed positions |
| Graph outputs | Vertex Offset, Base Color, Emission, Metallic, Smoothness, Alpha and tangent-space Normal | Base Color and Emission |
| Unwired Base Color | Inherits the material | Keeps the preceding image |
| Animate exposed values on | The material | The effect, through scene animation |
| Inspect the result in | The viewport and Camera Preview | Camera Preview |

A **vertex** is a point on the mesh. Moving vertices changes the visible shape. A **fragment** is a candidate contribution to a pixel. Fragment operations compute the visible surface channels or filter a camera image. The branch feeding an output determines where it runs.

## Read a node entry

Use the category in the left sidebar, then choose a node in the page outline. You can also search for an editor label such as **Scene Depth** or its stable key `sceneDepth`.

1. Check the **target** and **stage** beside the key. A valid connection needs both. For example, [Screen Position](Nodes/Input.md#screenPosition) works on a Lit surface, but cannot drive Vertex Offset.
2. Find the input in the port table. The **Unconnected input** column tells you what happens if you leave that wire out. A field is edited on the node. Keys are useful when editing a graph [through MCP](../MCP/Tools.md#work-with-shader-graphs).
3. Read the **shader equivalent** as a formula. It uses HLSL-style pseudocode with [DLFC's numerical rules](Types.md#numeric-conventions).
4. Expand the compiler listing for a complete wired example. The compiler can simplify arithmetic, reuse intermediates and remove unused branches. A node has no fixed instruction cost.

## Design around the limits

- **Keep the graph acyclic.** A wire cannot depend on its own output. Use [Level Time](Nodes/Input.md#time) to animate periodic motion. [Sample Input](Nodes/Texture.md#sampleInput) reads the previous effect in this frame, never a stored previous frame.
- **Check collision separately.** Vertex displacement leaves the authored collider and the Line's movement unchanged. A visually moving obstacle can still kill the Line at its original location.
- **Choose the material mode first.** Opaque ignores Alpha. Fade and Transparent skip depth writes and shadow casting. Use Standard with Cutout when you need hard-edged holes with shadows.
- **Plan scene reads.** Transparent surfaces do not supply opaque depth and normals. Several contributing cameras can prevent a filter from obtaining a suitable buffer. See [camera coverage](../Guide/post-processing.md#read-depth-and-normals-in-a-screen-filter).
- **Measure visible work.** Materials covering most of the view and stacks of full-screen filters shade many pixels. Test representative scenes on the intended device. Check the [instruction and texture limits](Performance.md#limits-in-05) early.

# Creating Custom Shaders and Screen Filters

The **Shader** field on a material determines how the editor draws the surface. For most objects you can simply use **Standard** and adjust the [material inputs](../Guide/materials.md).

What if you want the color of a wall to depend on how far away you are, or if you'd like the surface itself to move? You can specify how to calculate these values in a **Shader Graph**.

A Shader Graph is an asset. You can create one under **Assets → + → Create → Shader Graph**. There are two types of graphs. Choose the type when you create the asset, since you can't change it later.

| Type | Where to assign it | What an unmodified graph does |
|---|---|---|
| Lit | **Shader** in a [material](../Guide/materials.md). **New Graph** on a Standard material creates and assigns one for you. | Draws the surface using its material inputs. Supports Opaque, Fade and Transparent. |
| Screen Filter | **Shader** on a **Screen Filter** in [Level Settings → Post-processing](../Guide/post-processing.md). | Passes the previous image through. Every occurrence in the stack has its own settings. |

Use **Edit Graph** in the Inspector or on the effect to open the graph. Editing it changes every material or effect that uses it.

> If you only want to change a value on one material, check its [Graph Properties](#graph-properties) first. You may be able to do this without editing the graph at all.

## Shader Graph window

Each box on the canvas is a **node**. A node can supply a value, perform a calculation or read information from the scene. The connections between them are called **wires**. You can see what a graph does by following the wires back from its **Output** node.

<!-- Screenshot
ID: shader-graph-window
Subject: Shader Graph window with a Lit graph open
Show: A Checkerboard node connected to Base Color on Output, with a checker pattern visible on the preview plane.
Annotations: A — Input port, B — Output port, C — Wire, D — Preview, E — Graph Properties
-->

| Toolbar control | Function |
|---|---|
| Graph | Switches the asset open for editing. Switching here leaves the shader assigned to a material or effect alone. |
| Add Node | Opens the searchable menu for this graph type. Right-click an empty part of the canvas or press **Space** for the same menu. |
| Frame All | Fits the entire graph in the window. Use **F** to frame the selection. |
| Instructions | Switches between the canvas and the [compiled listing](#instructions). |
| Sidebar | Shows or hides the preview, graph properties and settings for the current selection. On a narrow screen, the sidebar can cover the canvas. |

In Playtest, you can inspect the graph. Stop the run to edit it.

### Canvas

| Action | Control |
|---|---|
| Pan and zoom | Drag with the middle mouse button or hold **Space** and drag. Use the wheel to zoom. On touch, drag empty space to pan and pinch to zoom. |
| Select | Click a node or drag a box around several. Ctrl-click or Shift-click to change the selection. **Ctrl+A** selects the graph's nodes. |
| Move | Drag a selected node to move the selection. The position of a node on the canvas has no effect on its calculation. |
| Connect | Drag between a port on the right of one node and an input on the left of another. Drop the wire in empty space to search for a compatible node. One output can feed several inputs. |
| Disconnect | Select a wire and press **Delete**, or choose **Disconnect** in the sidebar. **Disconnect All** on a node removes all its incoming and outgoing wires. |
| Edit a number or color | Click the value on the node. **Tab** and **Shift+Tab** move between components. Enter, Esc or clicking away applies a numeric edit. **Ctrl+Z** discards the open draft. |
| Reuse nodes | **Ctrl+D** duplicates the selection. **Ctrl+C**, **Ctrl+X** and **Ctrl+V** copy, cut and paste. Pasting between graphs can bring referenced properties with it. |
| Delete | **Delete** or **Backspace** removes the selection. Every graph keeps its Output node. |

### Node settings

Select a node to see its inputs and outputs in the sidebar. **Mode** appears on nodes that offer a choice of operations. The [Node Library](Nodes/README.md) lists the modes, ports, editable values and defaults for each node.

A connected input displays the node and port supplying its value. What happens if you disconnect it?

- If there's an editable value on the input, that value takes effect again.
- Some inputs use a default such as **Level Time** or **UV0** (the mesh's first set of texture coordinates).
- **Required** means the input needs a connection.

### Port types

A single number can be connected to a vector or color input. The editor repeats the number for each component. For example, a **Checkerboard** node gives either 0 or 1. Connected to **Base Color**, it gives (0, 0, 0) or (1, 1, 1), i.e. black or white.

To change the arrangement of the squares, change the coordinates going into **UV**.

| Original UV | Rotate | Polar Coordinates |
|---|---|---|
| ![Square cells](/media/shader-graph/uv.png) | ![Cells tilted diagonally](/media/shader-graph/rotate.png) | ![Cells wrapped around the center](/media/shader-graph/polar.png) |

*The same checker at three sets of coordinates. These illustrations use dark blue for zero and cyan for one. The gold line marks the bottom edge.*

> Even if two ports have the same number of components, a color and a direction have different meanings. Also, a value calculated on the screen arrives too late to move a vertex. See [Data types and execution stages](Types.md) if the editor rejects a connection.

## Lit output

The **Output** node of a Lit graph has two sections.

- **Vertex** changes the positions of the vertices of the mesh.
- **Fragment** determines how the surface looks at each point.

An unconnected input marked **Inherit** uses the corresponding value supplied by the material. Once you connect a wire, the graph supplies that value instead. You can still read the original value from **Material Inputs** and use it in your calculation.

| Field | Function |
|---|---|
| Vertex Offset | Displacement along the mesh's local X, Y and Z axes. An empty input leaves the vertices in place. Only existing vertices move, so a single large face has very few points to bend. |
| Base Color | RGB surface color before lighting. The alpha value has its own input. |
| Emission | Light the surface appears to emit. HDR values can exceed 1. A halo around bright areas depends on **Bloom**. |
| Metallic | Response from nonmetal at 0 to metal at 1. |
| Smoothness | Sharpness of reflections, from rough at 0 to smooth at 1. |
| Alpha | Opacity in **Fade** or **Transparent**. Fade also fades highlights. Transparent can keep them. Opaque ignores this input. |
| Normal (Tangent Space) | Surface direction in tangent space. A normal map changes the lighting on the surface while its silhouette stays the same. See the [texture nodes](Nodes/Texture.md) for sampling and unpacking. |

### Max Offset

Select **Output** or click an empty spot on the canvas to see **Surface → Max Offset**. This is the maximum distance the graph can move a vertex along each local axis. The renderer uses the same value to decide how far the mesh can extend beyond its original bounds. The minimum is 0, which prevents all displacement.

> If you use Vertex Offset to move a road, the Line will still travel on the original ground. Displacing vertices leaves the collider and the object's Transform where they were.

## Screen Filter output

A **Screen Filter** operates on the image from the previous effect in the [post-processing stack](../Guide/post-processing.md). If it's the first effect, it receives the camera image. Moving the filter up or down the list can therefore change the result even if the graph stays exactly the same.

**Sample Input** reads this incoming picture. **Base Color** supplies the new RGB image. **Emission** is added to it. Leaving Base Color unconnected keeps the incoming image.

![Screen Filter graph with its starter wire and a selected effect in Level Settings](/media/reference/ScreenFilter.png)

*The starter wire carries Sample Input's RGB to Base Color. This graph also has two exposed properties, Amount and Tint.*

**Screen Position** gives coordinates across the image. **Scene Depth**, **Scene Normal** and **Scene Position** read information about the opaque scene. Their unwired coordinates refer to the current pixel. Transparent objects can appear in Sample Input while these nodes still read the surface behind them.

| Depth mask | World normals encoded as RGB |
|---|---|
| ![Depth on a test sphere](/media/shader-graph/sceneDepth.png) | ![Normals on a test sphere](/media/shader-graph/sceneNormal.png) |

*Both illustrations use a test sphere. See [camera coverage](../Guide/post-processing.md#read-depth-and-normals-in-a-screen-filter) for the conditions under which the scene inputs are available.*

## Preview

| Control | Function |
|---|---|
| Material | Lit only. **Standard** uses the preview's own settings. Selecting a compatible material lets you see its inputs and applicable overrides with the graph you are editing. |
| Mode | Lit only. Choose **Opaque**, **Fade** or **Transparent** with Standard. A selected material supplies its own mode and locks this field. |
| Sphere, Cube, Plane | Lit only. Changes the preview mesh. The selection leaves your level untouched. |
| Timeline | Shows the level time in seconds used for the preview. Scrub the main Timeline to change it. |

The Screen Filter preview uses a test picture. Use **Camera Preview** to see the actual previous effect, camera coverage, lights and animated values in your level.

## Graph Properties

You can use the same graph on several materials and still give each material a different color, texture or other value. To do so, declare a **property** in the graph and check **Exposed**. Each material can then override the property's default. The same applies to individual Screen Filter effects.

**Graph Properties → +** adds a property. You can also use **Convert to Property** on an eligible constant. Drag a property onto the canvas, or choose **Add Property Node**, to use it in a calculation. You can refer to a property in several places.

<!-- Screenshot
ID: shader-graph-exposed-property
Subject: A graph property and its material override
Show: The same Float property expanded in Graph Properties and in the material Inspector with a different value. Keep Exposed and Limit Range visible.
-->

| Field | Function |
|---|---|
| Type | Chosen when you add the property. **Float** is one number. **Vector2**, **Vector3** and **Vector4** store two, three or four numbers. **Color** and **HDR Color** store RGB. **Texture 2D** supplies a texture to a sampling node. |
| Name | Display name on the node and in the Inspector. Renaming a property keeps its connections. |
| Exposed | Lets a material or an individual Screen Filter supply a different value. Exposed numbers, vectors and colors can also be [animated](../Guide/properties.md). |
| Default | Value used wherever an instance has no override. A texture default refers to an asset in this level. |
| Limit Range | Float only. Restricts the values available to the creator and gives the field a slider. |
| Minimum and Maximum | Lower and upper bounds for that Float when Limit Range is on. |

Drag the grip to change the field order. The property's menu includes **Find References**, **Rename**, **Duplicate** and **Delete**. Review the references before deleting a property. Removing it can also remove property nodes and disconnect affected outputs. To discard just one material's or effect's overrides, use **Reset All Properties** on that instance.

![Sample Input RGB splits into a direct wire to A and a One Minus branch to B. Amount controls T. Lerp feeds Base Color.](/media/graph-guide/invert.svg)

*One graph can produce different strengths of the same filter. Here Amount feeds Lerp. At 0 you see the original image. At 1 you see its inverse.*

> Adding a property alone won't change the appearance of the object. Check that a wire from its property node eventually reaches an input on **Output**.

## Instructions

The editor compiles a graph into instructions that calculate the values you connected to **Output**. This happens automatically whenever you change the graph.

The status bar reports **Compiling**, **Compiled** or **Error**. Open **Instructions** to inspect the compiled program. **Copy Instructions** includes the raw instructions even when their sections are folded.

| Count | What it measures |
|---|---|
| CPU | Operations evaluated for the whole draw, such as arithmetic on time and properties. |
| Vertex | Instructions executed for each vertex. |
| Fragment | Instructions executed for each fragment. A Screen Filter can cover the whole camera image. |
| Samples | Texture or scene reads in the fragment program. |
| Registers | The larger of the two stages' temporary register requirements. |

The number of visible nodes is a poor estimate of the final instruction count. A disconnected branch can contribute nothing. A node with a simple name can require several operations. For exact limits, error handling and a worked listing, see [Compiler output and limits](Performance.md).

[Shader Lab](../Guide/shader-lab.md) shows how these controls work together on normal-mapped models, animated transparent materials and depth-based filters.

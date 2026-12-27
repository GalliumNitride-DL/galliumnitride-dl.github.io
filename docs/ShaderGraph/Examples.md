# Creating Custom Shaders and Screen Filters

A material can color the surface of a single Mesh. A screen filter processes everything the camera has drawn. You'll make a checker pattern on a Mesh and then invert the camera image. Both exercises use built-in nodes and work without importing a texture.

## Create a Lit graph

1. Open a level containing a visible **Mesh**. Select it and check that you can see it in **Camera Preview**. A simple cube works.
2. Choose **Assets → + → Create → Material**. Name it **Checkers**. Select the Mesh again, open the picker beside **Material** and choose **Checkers**.
3. Select **Checkers** in Assets. Keep the material **Opaque**. Choose **New Graph** in its Inspector to create and assign a Lit graph. If you already have a Lit graph, select it in **Shader** and choose **Edit Graph**.
4. Locate **Output** on the canvas. Choose **Add Node → Procedural → Checkerboard**. Drag from **Out** on the right of Checkerboard to **Base Color** on the left of Output.

You should see a black-and-white grid. Checkerboard produces one number per point, either 0 or 1. The color input repeats it across red, green and blue. An empty **UV** port uses the mesh's first set of texture coordinates.

### Turn the pattern

Choose **Add Node → UV → Rotate**. Connect **Rotate → Out** to **Checkerboard → UV**. Click **Radians** on Rotate, type `0.65` and press Enter. The surface stays in place while the pattern turns. Try replacing Rotate with **Polar Coordinates** to wrap the cells around the center.

| Original UV | Rotate | Polar Coordinates |
|---|---|---|
| ![Square cells](/media/shader-graph/uv.png) | ![Cells tilted diagonally](/media/shader-graph/rotate.png) | ![Cells wrapped around the center](/media/shader-graph/polar.png) |

*The same checker sampled three ways. These interpreter samples use dark blue for zero and cyan for one. The gold line marks the bottom edge.*

### Find your way around the graph

| Task | Control |
|---|---|
| Find a node | Click **Add Node**, right-click the canvas or press Space. Release a wire over empty space to search for a compatible port. |
| Move around | Scroll to zoom. Pan with middle drag or Space and drag. On touch, drag empty canvas to pan and pinch to zoom. |
| Recover a lost node | Press **F** to frame selected nodes or use **Frame All**. |
| Change a value | Click the value on a node. Use Tab or Shift+Tab for vector components. Enter, Escape or clicking away applies the edit. Ctrl+Z discards an open draft. |
| Remove a wire | Select the wire and press Delete. The input goes back to its unwired value. |
| Reuse a branch | Select its nodes and press Ctrl+D, or copy and paste them. Pasting between graphs can bring referenced properties along. |
| Inspect the result | Open the sidebar and choose a sphere, cube or plane. Select the intended preview material to include its mode and overrides. Check scene lighting in Camera Preview. |
| Check the cost | Open **Instructions** and compare the counts as you edit. See [reading the listing](Performance.md). |

## Create a Screen Filter

1. Choose **Assets → + → Create → Shader Graph → Screen Filter**. Name it **Invert**. This graph will work on the whole camera image.
2. Open **Level Settings → Post-processing → + Add Effect → Screen Filter**. Choose **Invert** in **Shader** and click **Edit Graph**.
3. Find the existing wire from **Sample Input → RGB** to **Output → Base Color**. The initial graph simply passes the previous image through.

![Screen Filter graph with its starter wire and a selected effect in Level Settings](/media/reference/ScreenFilter.png)

*The middle pane shows the starter connection. The right pane shows where to assign the graph. This example also has two exposed properties, Amount and Tint.*

Disconnect the wire. Add **Math → One Minus** and connect **Sample Input → RGB** to **One Minus → In**. Connect **One Minus → Out** to **Output → Base Color**.

Watch **Camera Preview** while toggling the effect in **Level Settings**. White should turn black, black should turn white and red should turn cyan. The editor controls keep their usual colors.

For a gradient that stays fixed to the screen, connect **Screen Position → Y** to **Gradient → T**, set Start and End colors, and connect the result to Base Color. Moving the camera leaves the bottom color at the bottom of the image.

## Expose an adjustable value

Add a **Range → Lerp** to the inversion graph. Lerp blends two values. Connect the original RGB to **A**, the inverted color to **B** and the Lerp output to **Base Color**.

1. In the sidebar, use **Graph Properties → +** to create a **Float**. Name it **Amount**, enable **Exposed** and set the default to `1`.
2. Enable **Limit Range** and set the bounds to `0` and `1`. Drag **Amount** from the sidebar onto the canvas. Connect its output to Lerp's **T**.
3. Return to the effect in Level Settings. Set **Amount** to `0` for the original image, then `1` for the inversion. At `0.5` the two images cancel to uniform gray before later effects.

![Sample Input RGB splits into a direct wire to A and a One Minus branch to B. Amount controls T. Lerp feeds Base Color.](/media/graph-guide/invert.svg)

*Each effect can use a different Amount even if it shares the same graph.*

**Reset All Properties** clears the current instance's overrides. To animate a filter value, deselect objects and use scene animation. On a Lit graph, edit the [material's animation](../Guide/materials.md#animate-a-material). Two meshes sharing one material share the animation. Make a material unique to animate one mesh independently. Make its graph unique before changing the wiring for just that material.

## Four more effects to try

Try each recipe in a fresh graph. Open [Shader Lab](../Guide/shader-lab.md) to compare them with a finished scene.

![Shader Lab gallery](/samples/Shader%20Lab.png)

*The left exhibit layers surface normals. The center uses transparency. The right uses moving vertex offsets and emission.*

### 1. A traveling glow

1. Use a Lit graph on a plane. Connect **UV → U** to **[Wave 01](Nodes/Procedural.md#wave01) → X**. Leave Time empty so the wave follows the level clock.
2. Feed the result through **[Fourth Power](Nodes/Math.md#fourthPower)** to narrow the bright bands. Multiply by an HDR Color property named **Glow**. Try a cyan with intensity above 1. Drag the property onto the canvas and connect it to the other Multiply input.
3. Send the product to **Emission**. Start Preview and scrub the timeline. Set Rate to 0 to freeze the bands, then change its sign to reverse them.

| Wave 01 | Fourth Power |
|---|---|
| ![Traveling bands](/media/shader-graph/wave01.png) | ![Fourth power transfer curve](/media/shader-graph/fourthPower.svg) |

**Check.** A wave value of 0.5 falls to 0.0625, while 1 stays 1. If the surface pulses uniformly, check the X wire. If it looks bright without a halo, try Bloom in post-processing.

### 2. Glass with fine surface detail

Begin with **Tidal glass** for transparency and **Copper relief** for the two normal layers. To combine the ideas, use a mesh with UV0, UV1 and tangents.

| Wire or setting | Purpose |
|---|---|
| Material mode → Transparent | Preserve highlights as opacity drops. Fade dims highlights too. |
| Material Inputs → Alpha × Vertex Color → Alpha × exposed Float **Opacity** → Output Alpha | Preserve authored opacity and add one animation control. Give Opacity a 0…1 range and start at 1. |
| Material Normal Map → Material Inputs → Normal (Tangent Space) → [Normal Blend](Nodes/Geometry.md#normalBlend) Base | Use the primary UV0 map. |
| Texture 2D property → Sample Texture 2D with UV set to UV1 → RGB → [Normal Unpack](Nodes/Geometry.md#normalUnpack) → Normal Strength → Normal Blend Detail | Use a second set of coordinates. Disable sRGB on the detail data. |
| Normal Blend → Output Normal (Tangent Space) | Keep the tangent frame based on UV0. |

**Check.** Zero detail strength should leave only the primary surface relief. Invert green if a raised edge looks recessed. At 2 s in Copper relief both strengths are zero. Missing vertex colors read as white. For holes that write depth and cast shadows, use Standard with Cutout. A binary mask in a blended graph keeps the blended surface rules.

### 3. Ripples that cross a mesh

1. Start with a subdivided plane and a Lit graph. Connect **[Object Position](Nodes/Geometry.md#positionOS) → Split → X** to **Wave 01 → X**. Set Frequency to 3 and Rate to −2.
2. Use **Remap** with its defaults to center the wave around zero. Multiply by 0.15. Connect the result to **Combine → Y** with X and Z at zero.
3. Connect **Combine → XYZ** to **Vertex Offset**. Set Max Offset to at least 0.15 for this example. For a matching glow on the surface, use UV → U in place of Object Position → X for both branches. Object Position runs only on vertices.

**Check.** The surface rises and falls by 0.15 object units. A single quad has too few vertices for smooth waves. In **Ribbon veil**, compare the animation of the ribbons with the separate Visibility track. A displaced floor still collides at the authored surface.

### 4. Fade distant scenery into a tint

Create a **Screen Filter** graph in Assets. Assign it to a new Screen Filter effect in Level Settings. Keep the original [Sample Input](Nodes/Texture.md#sampleInput).

1. Use **[Scene Depth](Nodes/Texture.md#sceneDepth)** in Eye mode. Divide by 10, then apply **Saturate**. Temporarily connect this mask to Base Color. A surface 5 units ahead gives 0.5. A surface at or beyond 10 gives 1.
2. Feed **Sample Input → RGB** into **[Lerp](Nodes/Range.md#lerp) → A**, a sky-colored Color into B and the mask into T. Connect Lerp to Base Color.
3. Open Shader Lab and toggle **Depth veil** in Level Settings while watching Camera Preview. Compare it with **Contour scan** and **Normal survey**. The latter can cover earlier effects when fully applied.

| Example depth mask | World normals encoded as RGB |
|---|---|
| ![Depth on a test sphere](/media/shader-graph/sceneDepth.png) | ![Normals on a test sphere](/media/shader-graph/sceneNormal.png) |

These two illustrations use synthetic camera inputs. In the level, transparent objects contribute color but do not populate those opaque buffers. Sampling depth behind glass can tint the glass as well. See [camera and filter ordering](../Guide/post-processing.md#read-depth-and-normals-in-a-screen-filter).

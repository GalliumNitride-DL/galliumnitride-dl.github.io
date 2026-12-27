# Four shader recipes

[Shader Graph](README.md) | [Node index](Nodes/README.md)

Build these in a scratch level or open [Shader Lab](/samples/Shader%20Lab.dlfclevel) to inspect working versions of the techniques. The recipes isolate one effect at a time. The exhibits combine them.

![Shader Lab gallery](/samples/Shader%20Lab.png)

## 1. A traveling glow

1. Use a Lit graph on a plane. Connect **UV → U** to **[Wave 01](Nodes/Procedural.md#wave01) → X**. Leave Time empty so the wave follows the level clock.
2. Feed the result through **[Fourth Power](Nodes/Math.md#fourthPower)** to narrow the bright bands. Multiply by an HDR Color property named **Glow**. Try a cyan with intensity above 1.
3. Send the product to **Emission**. Start Preview and scrub the timeline. Set Rate to 0 to freeze the bands, then change its sign to reverse them.

| Wave 01 | Fourth Power |
|---|---|
| ![Traveling bands](/media/shader-graph/wave01.png) | ![Fourth power transfer curve](/media/shader-graph/fourthPower.svg) |

**Check.** A wave value of 0.5 falls to 0.0625, while 1 stays 1. If the surface pulses uniformly, check the X wire. If it looks bright without a halo, try Bloom in post-processing.

## 2. Glass with fine surface detail

Begin with **Tidal glass** for transparency and **Copper relief** for the two normal layers. To combine the ideas, use a mesh with UV0, UV1 and tangents.

| Wire or setting | Purpose |
|---|---|
| Material mode → Transparent | Preserve highlights as opacity drops. Fade dims highlights too. |
| Material Inputs → Alpha × Vertex Color → Alpha × exposed Float **Opacity** → Output Alpha | Preserve authored opacity and add one animation control. Give Opacity a 0…1 range and start at 1. |
| Material Normal Map → Material Inputs → Normal (Tangent Space) → [Normal Blend](Nodes/Geometry.md#normalBlend) Base | Use the primary UV0 map. |
| Texture 2D property → Sample Texture 2D with UV set to UV1 → RGB → [Normal Unpack](Nodes/Geometry.md#normalUnpack) → Normal Strength → Normal Blend Detail | Use a second set of coordinates. Disable sRGB on the detail data. |
| Normal Blend → Output Normal (Tangent Space) | Keep the tangent frame based on UV0. |

**Check.** Zero detail strength should leave only the primary surface relief. Invert green if a raised edge looks recessed. At 2 s in Copper relief both strengths are zero. Missing vertex colors read as white. For holes that write depth and cast shadows, use Standard with Cutout. A binary mask in a blended graph keeps the blended surface rules.

## 3. Ripples that cross a mesh

1. Start with a subdivided plane and a Lit graph. Connect **[Object Position](Nodes/Geometry.md#positionOS) → Split → X** to **Wave 01 → X**. Set Frequency to 3 and Rate to −2.
2. Use **Remap** with its defaults to center the wave around zero. Multiply by 0.15. Connect the result to **Combine → Y** with X and Z at zero.
3. Connect **Combine → XYZ** to **Vertex Offset**. Set Max Offset to at least 0.15 for this example. For a matching glow on the surface, use UV → U in place of Object Position → X for both branches. Object Position runs only on vertices.

**Check.** The surface rises and falls by 0.15 object units. A single quad has too few vertices for smooth waves. In **Ribbon veil**, compare the animation of the ribbons with the separate Visibility track. A displaced floor still collides at the authored surface.

## 4. Fade distant scenery into a tint

Create a **Screen Filter** in Level Settings. Keep the original [Sample Input](Nodes/Texture.md#sampleInput).

1. Use **[Scene Depth](Nodes/Texture.md#sceneDepth)** in Eye mode. Divide by 10, then apply **Saturate**. Temporarily connect this mask to Base Color. A surface 5 units ahead gives 0.5. A surface at or beyond 10 gives 1.
2. Feed **Sample Input → RGB** into **[Lerp](Nodes/Range.md#lerp) → A**, a sky-colored Color into B and the mask into T. Connect Lerp to Base Color.
3. In Camera Preview toggle **Depth veil**. Compare it with **Contour scan** and **Normal survey**. The latter can cover earlier effects when fully applied.

| Example depth mask | World normals encoded as RGB |
|---|---|
| ![Depth on a test sphere](/media/shader-graph/sceneDepth.png) | ![Normals on a test sphere](/media/shader-graph/sceneNormal.png) |

These two illustrations use synthetic camera inputs. In the level, transparent objects contribute color but do not populate those opaque buffers. Sampling depth behind glass can tint the glass as well. See [camera and filter ordering](../Guide/post-processing.md#read-depth-and-normals-in-a-screen-filter).

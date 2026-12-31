# Data types and execution stages

[Shader Reference](README.md) | [Node Library](Nodes/README.md)

Why can you connect a Float to **Base Color**, but not a Vector2? And why can't you connect **Screen Position** to **Vertex Offset**, even if you convert it to a Vector3?

The first question has to do with the type of value the input accepts. The second has to do with when that value becomes available. Both matter when connecting nodes.

## Choose the right wire

| Value | What connects | Example |
|---|---|---|
| Float | A single number. A Float expands to fill a vector or RGB input. | 0.4 into Base Color gives (0.4, 0.4, 0.4). |
| Vector2, Vector3, Vector4 | Matching numeric width or a repeated Float. Select components explicitly to narrow a vector. | [Split](Nodes/Vector.md#split) a position for Y. Use [Combine](Nodes/Vector.md#combine) to turn UV and a height into XYZ. |
| Color, HDR Color | Three RGB channels. A Color literal accepts 0…1 per channel and HDR Color accepts 0…65504. Alpha travels separately. | Use [Color to Vector](Nodes/Color.md#asVector) for vector math and [Vector to Color](Nodes/Color.md#asColor) to send XYZ to a color socket. |
| Dynamic | Width follows the connected data. Float works alongside a wider value. Two different vector widths cannot combine automatically. | Multiply a Vector3 by 2. To add a Vector2, first give it a third component. |
| Texture | Wire a Texture 2D property to the sampling node. Its output is the sampled value. | [Sample Texture 2D](Nodes/Texture.md#sampleTexture) gives RGB, RGBA or Alpha. |

- **Dot Product and Distance** need a vector to establish width. One scalar can expand to match it. Use Absolute on a scalar difference to get scalar distance.
- **Lerp and Select** accept a scalar weight or mask for the whole value, or a numeric mask matching its width. To process RGB channels independently, use a Vector3 mask.
- **Split** can only read components present in the source. Splitting a Vector2 and using Z fails. RGB conversion preserves channel numbers. It does no color-space conversion.
- **Missing and zero differ.** An empty Lit output inherits the material channel. Wiring zero to it replaces that value. Disconnect the wire to restore the material input. Check the node table before substituting a constant for a default.

## Where does the value come from?

| Source | Meaning |
|---|---|
| Level Time | Seconds on the level clock, including a preview seek. Wave 01 uses this by default. |
| UV | Mesh UV0 by default. UV1 selects the second set and reads (0, 0) when it is missing. |
| Screen Position | Normalized camera coordinates with (0, 0) at the bottom left. Screen sampling sockets default to the current pixel. |
| Material Inputs | Evaluated material channels, including sampled maps and animation, before graph overrides. |
| Sample Input | The image immediately before this Screen Filter. Reordering effects can change it. |
| Scene Depth, Normal and Position | Opaque scene buffers. See [camera constraints](../Guide/post-processing.md#read-depth-and-normals-in-a-screen-filter). |

## Follow the wire back from Output

**Lit** evaluates Vertex Offset on mesh vertices in object space. Tessellation affects how smooth a wave looks. Lighting and the other output channels run on the surface. World Normal describes geometry before normal mapping. Output expects a tangent-space normal. Displacement leaves collision and gameplay paths unchanged.

**Screen Filter** evaluates fragments of a full image. It adds Emission to Base Color, clamps RGB to 0…65504 and writes alpha 1. An unconnected Base Color uses the previous image. A filter has no mesh transform, tangent frame or material inputs.

A shared node such as Multiply inherits the restrictions of its inputs. Feeding Screen Position through Multiply still cannot drive Vertex Offset. Derivatives need neighboring fragments and cannot be nested. If a graph refuses to compile, disconnect one output branch at a time and trace its dependencies back to the first restricted node.

## Numeric conventions

The formulas in the [library](Nodes/README.md) describe operations in shader-style pseudocode. They omit temporary registers and some protective checks.

- Use finite numbers. The reference interpreter bounds intermediate results to ±1,000,000 and flushes magnitudes below 2⁻¹²⁶ to zero.
- Arithmetic usually works per component. `safeDiv(a, 0)` returns 0. Normalizing a zero vector yields zero. Round chooses the even integer at a half step.
- Angles use radians. The [Power](Nodes/Math.md#power) and [Logarithm](Nodes/Math.md#log2) entries describe their domain rules. Very large inputs and values near discontinuities can differ slightly across GPUs.
- A plotted value can exceed 1 or fall below 0. A final output channel may clamp it. To inspect a signed value visually, remap −1…1 to 0…1 before sending it to Base Color.

Next, [read an actual compiler listing](Performance.md) or [build a sample](Examples.md).

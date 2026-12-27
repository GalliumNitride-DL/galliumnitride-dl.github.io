# Input

[Node Library](README.md) | [Port types and defaults](../Types.md) | [Compiler listings](../Performance.md)

Supply constants, parameters, texture coordinates and the level clock. Drag a declaration from Graph Properties to create a Property node.

<a id="float"></a>

## Float

`float` | Lit / Screen Filter | Vertex (Lit) or fragment

Supplies one number to the graph.

![One Float connected to Base Color drives all three channels equally.](/media/shader-graph/float.svg)

_One Float connected to Base Color drives all three channels equally._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Field | Value | `value` | Float | `0` |
| Out | Out | `out` | Float | — |

Try 0.45 on Smoothness. Connect it to a vector port to repeat the same value on every lane.

**Shader equivalent**

```hlsl
out = value
```

<details><summary>Lit wiring and actual compiler output</summary>

- Float / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  0 instructions
Metallic = Zero
```

</details>

[Property](Input.md#property) | [Combine](Vector.md#combine) | [Index](README.md)

<a id="float2"></a>

## Vector2

`float2` | Lit / Screen Filter | Vertex (Lit) or fragment

Stores two numbers, often coordinates or a range.

![This tiling value doubles horizontal repetition and leaves the vertical scale alone.](/media/shader-graph/float2.svg)

_This tiling value doubles horizontal repetition and leaves the vertical scale alone._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Field | Value | `value` | Vector2 | `(0, 0)` |
| Out | Out | `out` | Vector2 | — |

Use (2, 1) for Tiling to double horizontal repetition. Use Split to read X alone.

**Shader equivalent**

```hlsl
out = float2(x, y)
```

<details><summary>Lit wiring and actual compiler output</summary>

- Vector2 / Out → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  0 instructions
Metallic = Zero
```

</details>

[UV](Input.md#uv) | [Combine](Vector.md#combine) | [Index](README.md)

<a id="float3"></a>

## Vector3

`float3` | Lit / Screen Filter | Vertex (Lit) or fragment

Stores three components such as an offset or direction.

![Only the Y component moves vertices. The position is measured in object space.](/media/shader-graph/float3.svg)

_Only the Y component moves vertices. The position is measured in object space._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Field | Value | `value` | Vector3 | `(0, 0, 0)` |
| Out | Out | `out` | Vector3 | — |

Connect (0, 0.2, 0) to Vertex Offset for a local lift. Check Max Offset and the unchanged collider.

**Shader equivalent**

```hlsl
out = float3(x, y, z)
```

<details><summary>Lit wiring and actual compiler output</summary>

- Vector3 / Out → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  0 instructions
Metallic = Zero
```

</details>

[Vector to Color](Color.md#asColor) | [Combine](Vector.md#combine) | [Index](README.md)

<a id="float4"></a>

## Vector4

`float4` | Lit / Screen Filter | Vertex (Lit) or fragment

Stores four independent numeric lanes.

![A fourth component is an independent number. Route W to Alpha explicitly to use it as opacity.](/media/shader-graph/float4.svg)

_A fourth component is an independent number. Route W to Alpha explicitly to use it as opacity._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Field | Value | `value` | Vector4 | `(0, 0, 0, 0)` |
| Out | Out | `out` | Vector4 | — |

Pack four mask weights, then Split. W does not automatically control the material's opacity.

**Shader equivalent**

```hlsl
out = float4(x, y, z, w)
```

<details><summary>Lit wiring and actual compiler output</summary>

- Vector4 / Out → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  0 instructions
Metallic = Zero
```

</details>

[Split](Vector.md#split) | [Combine](Vector.md#combine) | [Index](README.md)

<a id="color"></a>

## Color

`color` | Lit / Screen Filter | Vertex (Lit) or fragment

Supplies RGB from the color picker.

![Raising green turns pure red into orange and then yellow.](/media/shader-graph/color.svg)

_Raising green turns pure red into orange and then yellow._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Field | Value | `value` | Color | `(1, 1, 1)` |
| Out | Out | `out` | Color | — |

Use for a tint. Set opacity separately through Alpha on a blended Lit material.

**Shader equivalent**

```hlsl
out = float3(r, g, b)
```

<details><summary>Lit wiring and actual compiler output</summary>

- Color / Out → Output / Base Color

```text
CPU uniforms
K0 = (1, 1, 1, 0)

Vertex  0 instructions

Fragment  0 instructions
BaseColor = K0
```

</details>

[HDR Color](Input.md#hdrColor) | [Color to Vector](Color.md#asVector) | [Index](README.md)

<a id="hdrColor"></a>

## HDR Color

`hdrColor` | Lit / Screen Filter | Vertex (Lit) or fragment

Supplies RGB that can exceed one.

![The red channel exceeds one. An ordinary swatch would hide the extra intensity.](/media/shader-graph/hdrColor.svg)

_The red channel exceeds one. An ordinary swatch would hide the extra intensity._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Field | Value | `value` | HDR Color | `(1, 1, 1)` |
| Out | Out | `out` | HDR Color | — |

Try (2, 0.5, 0.1) on Emission. Bloom is a separate post-processing effect.

**Shader equivalent**

```hlsl
out = float3(r, g, b)
```

<details><summary>Lit wiring and actual compiler output</summary>

- HDR Color / Out → Output / Base Color

```text
CPU uniforms
K0 = (1, 1, 1, 0)

Vertex  0 instructions

Fragment  0 instructions
BaseColor = K0
```

</details>

[Color](Input.md#color) | [Material Inputs](Input.md#material) | [Index](README.md)

<a id="property"></a>

## Property

`property` | Lit / Screen Filter | Vertex (Lit) or fragment

Reads a declared graph property by its persistent ID.

![Two materials can override one exposed Float independently. An untouched instance keeps the default.](/media/shader-graph/property.svg)

_Two materials can override one exposed Float independently. An untouched instance keeps the default._

Create this node by dragging a property from the sidebar.

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Out | Out | `out` | Declared type | — |

Drag a declaration from Graph Properties. Its type sets Out. A texture goes to a texture socket. An exposed value can be overridden per material or filter.

**Shader equivalent**

```hlsl
out = boundValue(propertyId)
```

<details><summary>Lit wiring and actual compiler output</summary>

- gain (Float) = `0.6`
- Property / Out → Output / Metallic

```text
CPU uniforms
U0 = gain
P0 = U0

Vertex  0 instructions

Fragment  0 instructions
Metallic = P0
```

</details>

[Float](Input.md#float) | [Sample Texture 2D](Texture.md#sampleTexture) | [Index](README.md)

<a id="time"></a>

## Level Time

`time` | Lit / Screen Filter | Vertex (Lit) or fragment

Reads the current level time in seconds.

![A one-second sine cycle repeats twice as Level Time advances from 0 to 2 seconds.](/media/shader-graph/time.svg)

_A one-second sine cycle repeats twice as Level Time advances from 0 to 2 seconds._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Out | Out | `out` | Float | — |

Multiply by a rate before Sine. Scrubbing and Crown rewinds change the phase. Reuse one clock for synchronized effects.

**Shader equivalent**

```hlsl
out = levelSeconds
```

<details><summary>Lit wiring and actual compiler output</summary>

- Level Time / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  0 instructions
Metallic = LevelSeconds
```

</details>

[Pan](UV.md#pan) | [Wave 01](Procedural.md#wave01) | [Index](README.md)

<a id="uv"></a>

## UV

`uv` | Lit / Screen Filter | Vertex (Lit) or fragment

Reads texture coordinates or one of their components.

![Baseline checker with UV0. The gold edge marks the bottom of the image.](/media/shader-graph/uv.png)

_Baseline checker with UV0. The gold edge marks the bottom of the image._

**Modes**　`0` UV0 / `1` UV1 (Lit only). Mode 0 is the default.

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Out | UV | `out` | Vector2 | — |
| Out | U | `u` | Float | — |
| Out | V | `v` | Float | — |

UV1 is the second mesh channel and is Lit-only. Missing UV1 gives (0, 0). A filter uses full-image UV0.

**Shader equivalent**

```hlsl
uv = channel == 0 ? uv0 : uv1
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / UV → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, UV0  aux=0  [channel]
Metallic = R0
```

</details>

[Tiling and Offset](UV.md#tilingOffset) | [Screen Position](Input.md#screenPosition) | [Index](README.md)

<a id="screenPosition"></a>

## Screen Position

`screenPosition` | Lit / Screen Filter | Fragment

Reports the current camera's viewport coordinates, with the origin at the bottom left.

![On a camera image, X increases to the right and Y increases upward. The center is (0.5, 0.5).](/media/shader-graph/screenPosition.svg)

_On a camera image, X increases to the right and Y increases upward. The center is (0.5, 0.5)._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Out | UV | `out` | Vector2 | — |
| Out | X | `x` | Float | — |
| Out | Y | `y` | Float | — |

Wire Y into Gradient for a vertical ramp that stays on screen when a mesh moves. Screen Filters can read distance with Scene Depth.

**Shader equivalent**

```hlsl
uv = viewportPixel / viewportSize
```

<details><summary>Lit wiring and actual compiler output</summary>

- Screen Position / UV → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, ScreenUV  aux=0  [channel]
Metallic = R0
```

</details>

[UV](Input.md#uv) | [Sample Input](Texture.md#sampleInput) | [Index](README.md)

<a id="material"></a>

## Material Inputs

`material` | Lit | Fragment

Reads the Lit material inputs after textures and animation, before graph overrides.

![Scaling the incoming Base Color preserves the original tint at half strength.](/media/shader-graph/material.svg)

_Scaling the incoming Base Color preserves the original tint at half strength._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Out | Base Color | `baseColor` | Color | — |
| Out | Emission | `emission` | HDR Color | — |
| Out | Metallic | `metallic` | Float | — |
| Out | Smoothness | `smoothness` | Float | — |
| Out | Alpha | `alpha` | Float | — |
| Out | Normal (Tangent Space) | `normalTS` | Vector3 | — |

Multiply Base Color by a tint before returning it. An unrelated wire directly into Base Color replaces the original. Normal is tangent space.

**Shader equivalent**

```hlsl
out = sampledMaterial[channel]
```

<details><summary>Lit wiring and actual compiler output</summary>

- Material Inputs / Base Color → Output / Base Color

```text
Vertex  0 instructions

Fragment  0 instructions
BaseColor = BaseColor
```

</details>

[Property](Input.md#property) | [Output](Output.md#output) | [Index](README.md)

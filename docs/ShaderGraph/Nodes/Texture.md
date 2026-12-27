# Texture

[Node Library](README.md) | [Port types and defaults](../Types.md) | [Compiler listings](../Performance.md)

Sample an image or read its dimensions. For a Screen Filter, distinguish the previous pass's color from the camera's opaque scene buffers.

<a id="sampleTexture"></a>

## Sample Texture 2D

`sampleTexture` | Lit / Screen Filter | Fragment

Samples a Texture 2D property at mip level zero.

![Bilinear sampling halfway between all four texel centers gives the average of their values.](/media/shader-graph/sampleTexture.svg)

_Bilinear sampling halfway between all four texel centers gives the average of their values._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | Texture | `texture` | Texture 2D | Wire required |
| In | UV | `uv` | Vector2 | UV0 |
| Out | RGB | `out` | Color | — |
| Out | RGBA | `rgba` | Vector4 | — |
| Out | Alpha | `alpha` | Float | — |

Connect a texture property. An unassigned texture in that property reads white. Use RGBA for packed data. A filter has room for one extra image.

**Shader equivalent**

```hlsl
rgba = image.SampleLevel(bilinearSampler, uv, 0)
```

<details><summary>Lit wiring and actual compiler output</summary>

- image (Texture 2D) = `∅`
- Property / Out → Sample Texture 2D / Texture
- Sample Texture 2D / RGB → Output / Base Color

```text
CPU uniforms
Texture0 = image

Vertex  0 instructions

Fragment  2 instructions
000  SAMPLE_LOD  R0, UV0, Zero  aux=0  [node]
001  SWZ  R0, R0  aux=548  [node]
BaseColor = R0
```

</details>

[Texture Size](Texture.md#textureSize) | [UV](Input.md#uv) | [Index](README.md)

<a id="textureSize"></a>

## Texture Size

`textureSize` | Lit / Screen Filter | Fragment

Returns image dimensions and their reciprocals.

![A texture four pixels wide and two high has texel steps of 0.25 and 0.5.](/media/shader-graph/textureSize.svg)

_A texture four pixels wide and two high has texel steps of 0.25 and 0.5._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | Texture | `texture` | Texture 2D | Wire required |
| Out | Size | `out` | Vector2 | — |
| Out | Texel Size | `inverse` | Vector2 | — |

For a 512 × 256 image the texel step is (1/512, 1/256). Read these values without sampling a pixel.

**Shader equivalent**

```hlsl
size = float2(width, height), texel = 1 / size
```

<details><summary>Lit wiring and actual compiler output</summary>

- image (Texture 2D) = `∅`
- Property / Out → Texture Size / Texture
- Texture Size / Size → Split / In
- Split / X → Output / Metallic

```text
CPU uniforms
Texture0 = image

Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, TexelInfo0  aux=260  [node]
001  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[Sample Texture 2D](Texture.md#sampleTexture) | [Input Size](Texture.md#inputSize) | [Index](README.md)

<a id="sceneDepth"></a>

## Scene Depth

`sceneDepth` | Screen Filter | Fragment

Reads the opaque camera depth at a screen coordinate.

![Eye depth divided by 6. The sphere is nearer than the plane.](/media/shader-graph/sceneDepth.png)

_Eye depth divided by 6. The sphere is nearer than the plane._

**Modes**　`0` Eye / `1` Linear 01 / `2` Raw. Mode 0 is the default.

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | UV | `uv` | Vector2 | Screen Position |
| Out | Out | `out` | Float | — |

Eye uses forward-axis distance in world units. Linear 01 divides by the far plane. Raw can reverse across graphics APIs. A transparent pane contributes no depth.

**Shader equivalent**

```hlsl
out = depthAt(saturate(uv), mode)
```

<details><summary>Screen Filter wiring and actual compiler output</summary>

- Scene Depth / Out → Output / Base Color

```text
CPU uniforms
Texture0 = Screen Input

Vertex  0 instructions

Fragment  2 instructions
000  SCENE  R0, ScreenUV  aux=0  [node]
001  SWZ  R0, R0  aux=512  [output]
BaseColor = R0
```

</details>

[Scene Position](Texture.md#scenePosition) | [Screen Position](Input.md#screenPosition) | [Index](README.md)

<a id="sceneNormal"></a>

## Scene Normal

`sceneNormal` | Screen Filter | Fragment

Fetches an opaque surface's world-space normal.

![Opaque sphere and plane. Signed normals mapped to RGB.](/media/shader-graph/sceneNormal.png)

_Opaque sphere and plane. Signed normals mapped to RGB._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | UV | `uv` | Vector2 | Screen Position |
| Out | Out | `out` | Vector3 | — |

Uncovered pixels return zero. Map signed components to 0–1 before converting to Color. Use Normal survey in Shader Lab.

**Shader equivalent**

```hlsl
out = opaqueNormalWS(saturate(uv))
```

<details><summary>Screen Filter wiring and actual compiler output</summary>

- Scene Normal / Out → Split / In
- Split / X → Output / Base Color

```text
CPU uniforms
Texture0 = Screen Input

Vertex  0 instructions

Fragment  2 instructions
000  SCENE  R0, ScreenUV  aux=3  [node]
001  SWZ  R0, R0  aux=512  [output]
BaseColor = R0
```

</details>

[Scene Depth](Texture.md#sceneDepth) | [Vector to Color](Color.md#asColor) | [Index](README.md)

<a id="scenePosition"></a>

## Scene Position

`scenePosition` | Screen Filter | Fragment

Reconstructs a world point from camera depth and projection.

![A visible surface sample and its depth identify a point on the camera ray in world space.](/media/shader-graph/scenePosition.svg)

_A visible surface sample and its depth identify a point on the camera ray in world space._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | UV | `uv` | Vector2 | Screen Position |
| Out | Out | `out` | Vector3 | — |

Split Y for height fog. Use the same UV for the color and position samples to keep their edges together.

**Shader equivalent**

```hlsl
out = reconstructWorld(saturate(uv), depth, inverseViewProjection)
```

<details><summary>Screen Filter wiring and actual compiler output</summary>

- Scene Position / Out → Split / In
- Split / X → Output / Base Color

```text
CPU uniforms
Texture0 = Screen Input

Vertex  0 instructions

Fragment  2 instructions
000  SCENE  R0, ScreenUV  aux=4  [node]
001  SWZ  R0, R0  aux=512  [output]
BaseColor = R0
```

</details>

[Scene Depth](Texture.md#sceneDepth) | [World Position](Geometry.md#positionWS) | [Index](README.md)

<a id="screenTexelSize"></a>

## Screen Texel Size

`screenTexelSize` | Screen Filter | Fragment

Returns the screen input's pixel step in normalized coordinates.

![One pixel right on this eight-column screen adds 0.125 to X and zero to Y.](/media/shader-graph/screenTexelSize.svg)

_One pixel right on this eight-column screen adds 0.125 to X and zero to Y._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Out | Out | `out` | Vector2 | — |

Multiply by (1, 0) and add to Screen Position to sample one pixel right. No depth or normal buffer is needed.

**Shader equivalent**

```hlsl
out = 1 / float2(width, height)
```

<details><summary>Screen Filter wiring and actual compiler output</summary>

- Screen Texel Size / Out → Split / In
- Split / X → Output / Base Color

```text
CPU uniforms
Texture0 = Screen Input

Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, TexelInfo0  aux=270  [node]
001  SWZ  R0, R0  aux=512  [output]
BaseColor = R0
```

</details>

[Input Size](Texture.md#inputSize) | [Sample Input](Texture.md#sampleInput) | [Index](README.md)

<a id="sampleInput"></a>

## Sample Input

`sampleInput` | Screen Filter | Fragment

Reads the image entering this effect in the post-processing stack.

![Inserting One Minus after Sample Input inverts the previous effect's color.](/media/shader-graph/sampleInput.svg)

_Inserting One Minus after Sample Input inverts the previous effect's color._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | UV | `uv` | Vector2 | UV0 |
| Out | RGB | `out` | Color | — |
| Out | RGBA | `rgba` | Vector4 | — |
| Out | Alpha | `alpha` | Float | — |

The starter graph passes RGB through to Base Color. Earlier effects can distort this image while scene depth stays at its original coordinates.

**Shader equivalent**

```hlsl
rgba = previousPass.SampleLevel(bilinearSampler, uv, 0)
```

<details><summary>Screen Filter wiring and actual compiler output</summary>

- Sample Input / RGB → Output / Base Color

```text
CPU uniforms
Texture0 = Screen Input

Vertex  0 instructions

Fragment  2 instructions
000  SAMPLE_LOD  R0, UV0, Zero  aux=0  [node]
001  SWZ  R0, R0  aux=548  [node]
BaseColor = R0
```

</details>

[Input Size](Texture.md#inputSize) | [Screen Position](Input.md#screenPosition) | [Index](README.md)

<a id="inputSize"></a>

## Input Size

`inputSize` | Screen Filter | Fragment

Reports the width and height of the previous pass and their reciprocals.

![An image eight pixels wide and four high has an aspect ratio of two and a texel height of 0.25.](/media/shader-graph/inputSize.svg)

_An image eight pixels wide and four high has an aspect ratio of two and a texel height of 0.25._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Out | Size | `out` | Vector2 | — |
| Out | Texel Size | `inverse` | Vector2 | — |

Divide width by height to correct the aspect ratio of a circular mask. Its Texel Size output equals Screen Texel Size.

**Shader equivalent**

```hlsl
size = inputDimensions, texel = 1 / size
```

<details><summary>Screen Filter wiring and actual compiler output</summary>

- Input Size / Size → Split / In
- Split / X → Output / Base Color

```text
CPU uniforms
Texture0 = Screen Input

Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, TexelInfo0  aux=260  [node]
001  SWZ  R0, R0  aux=512  [output]
BaseColor = R0
```

</details>

[Screen Texel Size](Texture.md#screenTexelSize) | [Texture Size](Texture.md#textureSize) | [Index](README.md)

# Geometry

[Node Library](README.md) | [Port types and defaults](../Types.md) | [Compiler listings](../Performance.md)

Read positions, directions and normals. Match coordinate spaces before combining directions. Only Lit graphs have mesh data.

<a id="positionOS"></a>

## Object Position

`positionOS` | Lit | Vertex

Reads a vertex position in local mesh units before displacement.

![Moving a mesh moves its pivot too. This vertex remains one local unit to the right.](/media/shader-graph/positionOS.svg)

_Moving a mesh moves its pivot too. This vertex remains one local unit to the right._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Out | Out | `out` | Vector3 | — |

Feed X into a wave. Return only the displacement to Vertex Offset. Passing the original position as an offset doubles it before limiting.

**Shader equivalent**

```hlsl
out = vertex.positionOS
```

<details><summary>Lit wiring and actual compiler output</summary>

- Object Position / Out → Output / Vertex Offset

```text
Vertex  0 instructions
OffsetOS = PositionOS

Fragment  0 instructions
```

</details>

[Object Normal](Geometry.md#normalOS) | [World Position](Geometry.md#positionWS) | [Index](README.md)

<a id="normalOS"></a>

## Object Normal

`normalOS` | Lit | Vertex

Reads the original object-space vertex normal.

![On a smooth arc, offsetting each vertex along its normal expands the outline.](/media/shader-graph/normalOS.svg)

_On a smooth arc, offsetting each vertex along its normal expands the outline._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Out | Out | `out` | Vector3 | — |

Multiply by 0.03 for an inflation effect. Hard edges with split normals may open seams.

**Shader equivalent**

```hlsl
out = vertex.normalOS
```

<details><summary>Lit wiring and actual compiler output</summary>

- Object Normal / Out → Output / Vertex Offset

```text
Vertex  0 instructions
OffsetOS = NormalOS

Fragment  0 instructions
```

</details>

[Object Position](Geometry.md#positionOS) | [World Normal](Geometry.md#normalWS) | [Index](README.md)

<a id="positionWS"></a>

## World Position

`positionWS` | Lit | Fragment

Reads the interpolated world position of the displaced surface.

![World position relative to the center, scaled by 1/3 and mapped to RGB.](/media/shader-graph/positionWS.png)

_World position relative to the center, scaled by 1/3 and mapped to RGB._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Out | Out | `out` | Vector3 | — |

Split Y and Remap to make a world-height snow mask. Use Scene Position to reconstruct positions in a filter.

**Shader equivalent**

```hlsl
out = fragment.positionWS
```

<details><summary>Lit wiring and actual compiler output</summary>

- World Position / Out → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, PositionWS  aux=0  [channel]
Metallic = R0
```

</details>

[Object Position](Geometry.md#positionOS) | [Scene Position](Texture.md#scenePosition) | [Index](README.md)

<a id="normalWS"></a>

## World Normal

`normalWS` | Lit | Fragment

Reads the surface's world normal before the normal map is applied.

![World normals mapped from [−1, 1] to RGB.](/media/shader-graph/normalWS.png)

_World normals mapped from [−1, 1] to RGB._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Out | Out | `out` | Vector3 | — |

Dot with world up for a slope mask. For RGB inspection, scale by 0.5, add 0.5 and convert to Color.

**Shader equivalent**

```hlsl
out = geometricNormalWS
```

<details><summary>Lit wiring and actual compiler output</summary>

- World Normal / Out → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, NormalWS  aux=0  [channel]
Metallic = R0
```

</details>

[Object Normal](Geometry.md#normalOS) | [Material Inputs](Input.md#material) | [Index](README.md)

<a id="viewWS"></a>

## View Direction

`viewWS` | Lit | Fragment

Returns the world-space direction toward the camera.

![Normalized direction toward the origin from each test point, mapped to RGB.](/media/shader-graph/viewWS.png)

_Normalized direction toward the origin from each test point, mapped to RGB._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Out | Out | `out` | Vector3 | — |

For rim light, use One Minus on the saturated dot of World Normal and View Direction.

**Shader equivalent**

```hlsl
out = viewDirectionWS
```

<details><summary>Lit wiring and actual compiler output</summary>

- View Direction / Out → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, ViewWS  aux=0  [channel]
Metallic = R0
```

</details>

[World Normal](Geometry.md#normalWS) | [Dot Product](Vector.md#dot) | [Index](README.md)

<a id="vertexColor"></a>

## Vertex Color

`vertexColor` | Lit | Vertex (Lit) or fragment

Reads the interpolated mesh color in a fragment or the original color at a vertex.

![Interpolated vertex colors across a triangle. Each corner supplies one primary color.](/media/shader-graph/vertexColor.svg)

_Interpolated vertex colors across a triangle. Each corner supplies one primary color._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Out | RGB | `out` | Color | — |
| Out | RGBA | `rgba` | Vector4 | — |
| Out | Alpha | `alpha` | Float | — |

Imported meshes without vertex colors use white. Multiply Alpha into material opacity for painted fades.

**Shader equivalent**

```hlsl
rgba = mesh.color
```

<details><summary>Lit wiring and actual compiler output</summary>

- Vertex Color / RGB → Output / Base Color

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, VertexColor  aux=548  [node]
BaseColor = R0
```

</details>

[Split](Vector.md#split) | [Material Inputs](Input.md#material) | [Index](README.md)

<a id="tangent"></a>

## Tangent

`tangent` | Lit | Fragment

Reads the world-space direction of increasing mesh U.

![Follow increasing U along the tangent. The surface normal points out of the plane.](/media/shader-graph/tangent.svg)

_Follow increasing U along the tangent. The surface normal points out of the plane._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Out | Out | `out` | Vector3 | — |

Use with Bitangent for directional streaks. Check UV0 and tangents on an imported model first.

**Shader equivalent**

```hlsl
out = tangentWS
```

<details><summary>Lit wiring and actual compiler output</summary>

- Tangent / Out → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, TangentWS  aux=0  [channel]
Metallic = R0
```

</details>

[Bitangent](Geometry.md#bitangent) | [Transform Direction](Geometry.md#transformDirection) | [Index](README.md)

<a id="bitangent"></a>

## Bitangent

`bitangent` | Lit | Fragment

Reads the second axis of the surface tangent frame.

![The bitangent follows the second texture axis. Its direction can flip across mirrored UVs.](/media/shader-graph/bitangent.svg)

_The bitangent follows the second texture axis. Its direction can flip across mirrored UVs._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Out | Out | `out` | Vector3 | — |

The handedness sign matters on mirrored UV islands. Use this output when a plain cross product flips the detail.

**Shader equivalent**

```hlsl
out = handedness * cross(normalWS, tangentWS)
```

<details><summary>Lit wiring and actual compiler output</summary>

- Bitangent / Out → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, BitangentWS  aux=0  [channel]
Metallic = R0
```

</details>

[Tangent](Geometry.md#tangent) | [Transform Direction](Geometry.md#transformDirection) | [Index](README.md)

<a id="transformDirection"></a>

## Transform Direction

`transformDirection` | Lit | Fragment

Converts a direction between object, world and tangent frames and normalizes it.

![After a 90° rotation around Z, local right points up in world space.](/media/shader-graph/transformDirection.svg)

_After a 90° rotation around Z, local right points up in world space._

**Modes**　`0` Object to World / `1` World to Object / `2` Tangent to World / `3` World to Tangent / `4` Object to Tangent / `5` Tangent to Object. Mode 0 is the default.

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | Direction | `in` | Vector3 | Wire required |
| Out | Out | `out` | Vector3 | — |

Select World to Tangent for a world direction going to the Normal input. Translation and input length are discarded.

**Shader equivalent**

```hlsl
out = safeNormalize(transformDirection(direction, from, to))
```

<details><summary>Lit wiring and actual compiler output</summary>

- Transform Direction → World to Tangent
- View Direction / Out → Transform Direction / Direction
- Transform Direction / Out → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  DIRECTION  R0, ViewWS  aux=3  [node]
001  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[World Normal](Geometry.md#normalWS) | [Normal Blend](Geometry.md#normalBlend) | [Index](README.md)

<a id="normalUnpack"></a>

## Normal Unpack

`normalUnpack` | Lit / Screen Filter | Vertex (Lit) or fragment

Decodes a signed normal from an RGB texture.

![A flat tangent normal decodes to positive Z.](/media/shader-graph/normalUnpack.svg)

_A flat tangent normal decodes to positive Z._

**Modes**　`0` RGB / `1` Flip Green. Mode 0 is the default.

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | RGB | `in` | Color | Wire required |
| Out | Out | `out` | Vector3 | — |

Test a flat (0.5, 0.5, 1) patch. Disable sRGB on raw data textures. Flip Green when bumps look inverted.

**Shader equivalent**

```hlsl
out = safeNormalize((rgb * 2 - 1) * float3(1, flipGreen ? -1 : 1, 1))
```

<details><summary>Lit wiring and actual compiler output</summary>

- normalMap (Texture 2D) = `∅`
- Property / Out → Sample Texture 2D / Texture
- Sample Texture 2D / RGB → Normal Unpack / RGB
- Normal Unpack / Out → Split / In
- Split / X → Output / Metallic

```text
CPU uniforms
Texture0 = normalMap

Vertex  0 instructions

Fragment  6 instructions
000  SAMPLE_LOD  R0, UV0, Zero  aux=0  [tex]
001  SWZ  R0, R0  aux=548  [tex]
002  MULI  R0, R0, 2  aux=0  [node]
003  SUBI  R0, R0, 1  aux=0  [node]
004  NORMALIZE  R0, R0  aux=3  [node]
005  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[Normal Strength](Geometry.md#normalStrength) | [Sample Texture 2D](Texture.md#sampleTexture) | [Index](README.md)

<a id="normalStrength"></a>

## Normal Strength

`normalStrength` | Lit / Screen Filter | Vertex (Lit) or fragment

Changes the strength of a decoded normal.

![Sphere normals used as a test tangent map at strength 1.7.](/media/shader-graph/normalStrength.png)

_Sphere normals used as a test tangent map at strength 1.7._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | Normal | `a` | Vector3 | Wire required |
| In | Strength | `strength` | Float | `1` |
| Out | Out | `out` | Vector3 | — |

Zero gives a flat normal. One preserves direction. Above one, XY continues growing while the Z interpolation stops.

**Shader equivalent**

```hlsl
out = safeNormalize(float3(n.xy * s, lerp(1, n.z, saturate(s))))
```

<details><summary>Lit wiring and actual compiler output</summary>

- Normal Strength / Strength = `1.7`
- Material Inputs / Normal (Tangent Space) → Normal Strength / Normal
- Normal Strength / Out → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  7 instructions
000  SWZ  R0, NormalTS  aux=260  [node]
001  MULI  R0, R0, 1.7  aux=0  [node]
002  SWZ  R1, NormalTS  aux=2  [node]
003  LERP_RRI  R1, One, R1, 1  aux=0  [node]
004  JOIN  R0, R0, R1  aux=1  [node]
005  NORMALIZE  R0, R0  aux=3  [node]
006  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[Normal Unpack](Geometry.md#normalUnpack) | [Normal Blend](Geometry.md#normalBlend) | [Index](README.md)

<a id="normalBlend"></a>

## Normal Blend

`normalBlend` | Lit / Screen Filter | Vertex (Lit) or fragment

Blends two decoded normals in the same frame.

![A flat detail normal leaves a normalized base direction unchanged.](/media/shader-graph/normalBlend.svg)

_A flat detail normal leaves a normalized base direction unchanged._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | Base | `a` | Vector3 | Wire required |
| In | Detail | `b` | Vector3 | Wire required |
| Out | Out | `out` | Vector3 | — |

Use Material Inputs for the base and a UV1 sample for detail. Both normals still use the UV0 tangent frame.

**Shader equivalent**

```hlsl
out = safeNormalize(float3(base.xy + detail.xy, base.z * detail.z))
```

<details><summary>Lit wiring and actual compiler output</summary>

- detail (Texture 2D) = `∅`
- Property / Out → Sample Texture 2D / Texture
- Sample Texture 2D / RGB → Normal Unpack / RGB
- Material Inputs / Normal (Tangent Space) → Normal Blend / Base
- Normal Unpack / Out → Normal Blend / Detail
- Normal Blend / Out → Split / In
- Split / X → Output / Metallic

```text
CPU uniforms
Texture0 = detail

Vertex  0 instructions

Fragment  14 instructions
000  SAMPLE_LOD  R0, UV0, Zero  aux=0  [tex]
001  SWZ  R0, R0  aux=548  [tex]
002  MULI  R0, R0, 2  aux=0  [decode]
003  SUBI  R0, R0, 1  aux=0  [decode]
004  NORMALIZE  R0, R0  aux=3  [decode]
005  SWZ  R1, NormalTS  aux=260  [node]
006  SWZ  R2, R0  aux=260  [node]
007  ADD  R1, R1, R2  aux=0  [node]
008  SWZ  R2, NormalTS  aux=2  [node]
009  SWZ  R0, R0  aux=2  [node]
010  MUL  R0, R2, R0  aux=0  [node]
011  JOIN  R0, R1, R0  aux=1  [node]
012  NORMALIZE  R0, R0  aux=3  [node]
013  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[Normal Unpack](Geometry.md#normalUnpack) | [Normal Strength](Geometry.md#normalStrength) | [Index](README.md)

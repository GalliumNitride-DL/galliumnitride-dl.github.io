# Color

[Node Library](README.md) | [Port types and defaults](../Types.md) | [Compiler listings](../Performance.md)

Convert between RGB and numeric vectors or adjust image contrast and saturation. Opacity travels on a separate Alpha wire.

<a id="asColor"></a>

## Vector to Color

`asColor` | Lit / Screen Filter | Vertex (Lit) or fragment

Reinterprets a Vector3 as RGB without changing its components.

![A numeric triple becomes an RGB value. All three numbers stay the same.](/media/shader-graph/asColor.svg)

_A numeric triple becomes an RGB value. All three numbers stay the same._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | Vector | `a` | Vector3 | Wire required |
| Out | Out | `out` | Color | — |

For a signed normal, first multiply by 0.5 and add 0.5. This conversion performs no gamma adjustment.

**Shader equivalent**

```hlsl
out = colorTag(vector.xyz)
```

<details><summary>Lit wiring and actual compiler output</summary>

- World Normal / Out → Vector to Color / Vector
- Vector to Color / Out → Output / Base Color

```text
Vertex  0 instructions

Fragment  0 instructions
BaseColor = NormalWS
```

</details>

[Color to Vector](Color.md#asVector) | [Combine](Vector.md#combine) | [Index](README.md)

<a id="asVector"></a>

## Color to Vector

`asVector` | Lit / Screen Filter | Vertex (Lit) or fragment

Makes color channels available to numeric vector operations.

![Each channel becomes a component available for vector operations.](/media/shader-graph/asVector.svg)

_Each channel becomes a component available for vector operations._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | Color | `a` | Color | Wire required |
| Out | Out | `out` | Vector3 | — |

Use before Dot Product on RGB. To decode a normal map, use Normal Unpack instead.

**Shader equivalent**

```hlsl
out = float3(color.rgb)
```

<details><summary>Lit wiring and actual compiler output</summary>

- Material Inputs / Base Color → Color to Vector / Color
- Color to Vector / Out → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, BaseColor  aux=0  [channel]
Metallic = R0
```

</details>

[Vector to Color](Color.md#asColor) | [Normal Unpack](Geometry.md#normalUnpack) | [Index](README.md)

<a id="grayscale"></a>

## Grayscale

`grayscale` | Lit / Screen Filter | Vertex (Lit) or fragment

Converts RGB to one weighted brightness value.

![For equally intense primary colors, green contributes the most to grayscale.](/media/shader-graph/grayscale.svg)

_For equally intense primary colors, green contributes the most to grayscale._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | Color | `a` | Color | Wire required |
| Out | Out | `out` | Float | — |

Use as a scalar mask. Pure green contributes 0.7152 and pure blue contributes 0.0722.

**Shader equivalent**

```hlsl
out = dot(rgb, float3(0.2126, 0.7152, 0.0722))
```

<details><summary>Lit wiring and actual compiler output</summary>

- Material Inputs / Base Color → Grayscale / Color
- Grayscale / Out → Output / Metallic

```text
CPU uniforms
K0 = (0.2126, 0.7152, 0.0722, 0)

Vertex  0 instructions

Fragment  1 instructions
000  DOT  R0, BaseColor, K0  aux=3  [node]
Metallic = R0
```

</details>

[Saturation](Color.md#saturation) | [Dot Product](Vector.md#dot) | [Index](README.md)

<a id="saturation"></a>

## Saturation

`saturation` | Lit / Screen Filter | Vertex (Lit) or fragment

Mixes weighted grayscale and the source color.

![The same orange moves from its weighted gray to full color.](/media/shader-graph/saturation.svg)

_The same orange moves from its weighted gray to full color._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | Color | `a` | Color | Wire required |
| In | Saturation | `b` | Float | `1` |
| Out | Out | `out` | Color | — |

Zero is gray and one restores the input. Values above one may produce negative channels.

**Shader equivalent**

```hlsl
out = lerp(grayscale(rgb), rgb, amount)
```

<details><summary>Lit wiring and actual compiler output</summary>

- Saturation / Saturation = `1.5`
- Material Inputs / Base Color → Saturation / Color
- Saturation / Out → Output / Base Color

```text
CPU uniforms
K0 = (0.2126, 0.7152, 0.0722, 0)

Vertex  0 instructions

Fragment  2 instructions
000  DOT  R0, BaseColor, K0  aux=3  [node]
001  LERP_RRI  R0, R0, BaseColor, 1.5  aux=0  [node]
BaseColor = R0
```

</details>

[Grayscale](Color.md#grayscale) | [Contrast](Color.md#contrast) | [Index](README.md)

<a id="contrast"></a>

## Contrast

`contrast` | Lit / Screen Filter | Vertex (Lit) or fragment

Scales the distance of each channel from midgray.

![At zero contrast every channel is 0.5. Increasing contrast restores the channel differences.](/media/shader-graph/contrast.svg)

_At zero contrast every channel is 0.5. Increasing contrast restores the channel differences._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | Color | `a` | Color | Wire required |
| In | Contrast | `b` | Float | `1` |
| Out | Out | `out` | Color | — |

At zero every color becomes 0.5 gray. Above one, bright values can exceed one before the output clamp.

**Shader equivalent**

```hlsl
out = (rgb - 0.5) * amount + 0.5
```

<details><summary>Lit wiring and actual compiler output</summary>

- Contrast / Contrast = `1.5`
- Material Inputs / Base Color → Contrast / Color
- Contrast / Out → Output / Base Color

```text
Vertex  0 instructions

Fragment  2 instructions
000  SUBI  R0, BaseColor, 0.5  aux=0  [node]
001  MAD_RII  R0, R0, 1.5, 0.5  aux=0  [node]
BaseColor = R0
```

</details>

[Saturation](Color.md#saturation) | [Clamp](Range.md#clamp) | [Index](README.md)

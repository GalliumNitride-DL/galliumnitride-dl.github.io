# Output

[Node Library](README.md) | [Port types and defaults](../Types.md) | [Compiler listings](../Performance.md)

Route values to the fixed destinations of a Lit material or a Screen Filter. Leave an input unwired to use its fallback.

<a id="output"></a>

## Output

`output` | Lit / Screen Filter | Vertex (Lit) or fragment

Routes connected values to the final surface or filter.

![Wiring One Minus into Smoothness overrides just that Lit channel. The others keep their original values.](/media/shader-graph/output.svg)

_Wiring One Minus into Smoothness overrides just that Lit channel. The others keep their original values._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| Vertex (Lit) | Vertex Offset | `offset` | Vector3 | Zero displacement |
| Fragment | Base Color | `baseColor` | Color | Lit material or previous pass |
| Fragment | Emission | `emission` | HDR Color | Lit material or zero in a filter |
| Fragment (Lit) | Metallic | `metallic` | Float | Lit material |
| Fragment (Lit) | Smoothness | `smoothness` | Float | Lit material |
| Fragment (Lit) | Alpha | `alpha` | Float | Lit material |
| Fragment (Lit) | Normal (Tangent Space) | `normalTS` | Vector3 | Lit material |

A filter adds Emission to Base Color, clamps RGB to 0–65,504 and outputs alpha 1. If Base Color is unwired, the previous pass supplies it.

Each graph has one fixed Output. Lit inherits unwired material channels. Filters can add emission to an unwired base or explicitly sample the previous pass.

**Shader equivalent**

```hlsl
result[channel] = connected ? graphValue : inheritedValue
```

<details><summary>Lit wiring and actual compiler output</summary>

- Material Inputs / Smoothness → One Minus / In
- One Minus / Out → Output / Smoothness

```text
Vertex  0 instructions

Fragment  1 instructions
000  SUB  R0, One, Smoothness  aux=0  [invert]
Smoothness = R0
```

</details>

[Material Inputs](Input.md#material) | [Sample Input](Texture.md#sampleInput) | [Index](README.md)

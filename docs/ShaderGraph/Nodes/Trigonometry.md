# Trigonometry

[All nodes](README.md) | [Port types and defaults](../Types.md) | [Compiler listings](../Performance.md)

The equations are HLSL-style pseudocode. Expand an example to see actual instructions for the entire wiring, including any conversion nodes. Results depend on connections and constants.

[Sine](#sine) / [Cosine](#cosine) / [Arcsine](#arcsine) / [Arccosine](#arccosine) / [Atan2](#atan2)

<a id="sine"></a>

## Sine

`sine` | Lit / Screen Filter | Vertex (Lit) or fragment

Returns the sine of an angle in radians.

![Sine](/media/shader-graph/sine.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Multiply Level Time by 6.283185 for one cycle per second. The range is −1 to 1.

**Shader equivalent**

```hlsl
out = sin(In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Sine / In
- Sine / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SIN  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Cosine](Trigonometry.md#cosine) | [Wave 01](Procedural.md#wave01) | [Index](README.md)

<a id="cosine"></a>

## Cosine

`cosine` | Lit / Screen Filter | Vertex (Lit) or fragment

Returns the cosine of an angle in radians.

![Cosine](/media/shader-graph/cosine.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Cosine starts at 1. Combine cosine and sine of the same angle to trace a circle.

**Shader equivalent**

```hlsl
out = cos(In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Cosine / In
- Cosine / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  COS  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Sine](Trigonometry.md#sine) | [Rotate](UV.md#rotate) | [Index](README.md)

<a id="arcsine"></a>

## Arcsine

`arcsine` | Lit / Screen Filter | Vertex (Lit) or fragment

Recovers an angle from its sine in [−π/2, π/2].

![Arcsine](/media/shader-graph/arcsine.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Inputs are clamped to [−1, 1]. Use Atan2 for a full turn.

**Shader equivalent**

```hlsl
out = asin(clamp(In, -1, 1))
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Arcsine / In
- Arcsine / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  ASIN  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Sine](Trigonometry.md#sine) | [Arccosine](Trigonometry.md#arccosine) | [Index](README.md)

<a id="arccosine"></a>

## Arccosine

`arccosine` | Lit / Screen Filter | Vertex (Lit) or fragment

Recovers an angle in [0, π] from a cosine.

![Arccosine](/media/shader-graph/arccosine.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Use the dot of two unit directions. Opposite vectors give π radians.

**Shader equivalent**

```hlsl
out = acos(clamp(In, -1, 1))
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Arccosine / In
- Arccosine / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  ACOS  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Dot Product](Vector.md#dot) | [Arcsine](Trigonometry.md#arcsine) | [Index](README.md)

<a id="atan2"></a>

## Atan2

`atan2` | Lit / Screen Filter | Vertex (Lit) or fragment

Returns the signed angle around the origin in radians.

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | Y | `a` | Dynamic | `0` |
| In | X | `b` | Dynamic | `1` |
| Out | Out | `out` | Dynamic | — |

Connect Y first, X second. The origin yields zero. The jump at ±π forms a seam in a direct color ramp.

**Shader equivalent**

```hlsl
out = Y == 0 ? (X < 0 ? PI : 0) : atan2(Y, X)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Atan2 / Y
- UV / V → Atan2 / X
- Atan2 / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  ATAN2  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[Polar Coordinates](UV.md#polar) | [Rotate](UV.md#rotate) | [Index](README.md)

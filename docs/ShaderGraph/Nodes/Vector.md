# Vector

[Node Library](README.md) | [Port types and defaults](../Types.md) | [Compiler listings](../Performance.md)

Pack, unpack and measure vectors. Use Dot Product for alignment and Cross Product for a perpendicular direction.

<a id="split"></a>

## Split

`split` | Lit / Screen Filter | Vertex (Lit) or fragment

Reads individual lanes as scalars.

![Split a packed vector into individually addressable values.](/media/shader-graph/split.svg)

_Split a packed vector into individually addressable values._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | Wire required |
| Out | X | `x` | Float | — |
| Out | Y | `y` | Float | — |
| Out | Z | `z` | Float | — |
| Out | W | `w` | Float | — |

Use X and Y on a Vector2. Connecting Z or W on that input fails compilation. For alpha use a four-lane source.

**Shader equivalent**

```hlsl
x = In.x, y = In.y, z = In.z, w = In.w
```

<details><summary>Lit wiring and actual compiler output</summary>

- Vertex Color / RGBA → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  1 instructions
000  SWZ  R0, VertexColor  aux=0  [node]
Metallic = R0
```

</details>

[Combine](Vector.md#combine) | [Color to Vector](Color.md#asVector) | [Index](README.md)

<a id="combine"></a>

## Combine

`combine` | Lit / Screen Filter | Vertex (Lit) or fragment

Packs individual scalars into a vector or RGB color.

![The RGB output takes X, Y and Z. W contributes only to XYZW.](/media/shader-graph/combine.svg)

_The RGB output takes X, Y and Z. W contributes only to XYZW._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | X | `x` | Float | `0` |
| In | Y | `y` | Float | `0` |
| In | Z | `z` | Float | `0` |
| In | W | `w` | Float | `0` |
| Out | XY | `xy` | Vector2 | — |
| Out | XYZ | `xyz` | Vector3 | — |
| Out | XYZW | `out` | Vector4 | — |
| Out | RGB | `rgb` | Color | — |

Use XY for UV, XYZ for a direction or RGB for color. Unused input lanes are omitted from that output's evaluation.

**Shader equivalent**

```hlsl
v = float4(X, Y, Z, W)
```

<details><summary>Lit wiring and actual compiler output</summary>

- Combine / Z = `0.5`
- UV / U → Combine / X
- UV / V → Combine / Y
- Combine / XY → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=260  [node]
001  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[Split](Vector.md#split) | [Vector to Color](Color.md#asColor) | [Index](README.md)

<a id="dot"></a>

## Dot Product

`dot` | Lit / Screen Filter | Vertex (Lit) or fragment

Sums pairwise products into a scalar.

![For unit directions, the dot product falls from 1 to −1 as the angle opens.](/media/shader-graph/dot.svg)

_For unit directions, the dot product falls from 1 to −1 as the angle opens._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | A | `a` | Numeric vector or scalar¹ | Wire required |
| In | B | `b` | Numeric vector or scalar¹ | Wire required |
| Out | Out | `out` | Float | — |

¹ At least one input must be a vector. Two vectors must match in width.

Two normalized directions produce 1 when aligned and 0 when perpendicular. One scalar can adopt the other vector's width.

**Shader equivalent**

```hlsl
out = dot(A, B)
```

<details><summary>Lit wiring and actual compiler output</summary>

- World Normal / Out → Dot Product / A
- View Direction / Out → Dot Product / B
- Dot Product / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  1 instructions
000  DOT  R0, NormalWS, ViewWS  aux=3  [node]
Metallic = R0
```

</details>

[Normalize](Vector.md#normalize) | [Cross Product](Vector.md#cross) | [Index](README.md)

<a id="cross"></a>

## Cross Product

`cross` | Lit / Screen Filter | Vertex (Lit) or fragment

Returns a perpendicular Vector3 with magnitude proportional to the spanned area.

![In this right-handed basis, the cross product of A and B points along the red normal.](/media/shader-graph/cross.svg)

_In this right-handed basis, the cross product of A and B points along the red normal._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | A | `a` | Vector3 | Wire required |
| In | B | `b` | Vector3 | Wire required |
| Out | Out | `out` | Vector3 | — |

Swapping inputs reverses direction. Parallel inputs produce zero. Normalize before using as an axis.

**Shader equivalent**

```hlsl
out = cross(A, B)
```

<details><summary>Lit wiring and actual compiler output</summary>

- World Normal / Out → Cross Product / A
- View Direction / Out → Cross Product / B
- Cross Product / Out → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  CROSS  R0, NormalWS, ViewWS  aux=0  [node]
001  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[Dot Product](Vector.md#dot) | [Normalize](Vector.md#normalize) | [Index](README.md)

<a id="length"></a>

## Length

`length` | Lit / Screen Filter | Vertex (Lit) or fragment

Measures the magnitude of a numeric vector.

![The length of (3, 4) is 5.](/media/shader-graph/length.svg)

_The length of (3, 4) is 5._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Numeric vector | Wire required |
| Out | Out | `out` | Float | — |

Subtract (0.5, 0.5) from UV and use Length to form a radial ramp. Multiply by 8 and take Fraction for rings. A scalar needs Absolute instead.

**Shader equivalent**

```hlsl
out = length(In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- World Normal / Out → Length / In
- Length / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  1 instructions
000  LENGTH  R0, NormalWS  aux=3  [node]
Metallic = R0
```

</details>

[Distance](Vector.md#distance) | [Normalize](Vector.md#normalize) | [Index](README.md)

<a id="distance"></a>

## Distance

`distance` | Lit / Screen Filter | Vertex (Lit) or fragment

Measures straight-line distance between two numeric vectors.

![The points differ by 3 horizontally and 4 vertically. Their distance is 5.](/media/shader-graph/distance.svg)

_The points differ by 3 horizontally and 4 vertically. Their distance is 5._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | A | `a` | Numeric vector or scalar¹ | Wire required |
| In | B | `b` | Numeric vector or scalar¹ | Wire required |
| Out | Out | `out` | Float | — |

¹ At least one input must be a vector. Two vectors must match in width.

Use world coordinates on both inputs for world units. A scalar expands to match a supplied vector.

**Shader equivalent**

```hlsl
out = length(A - B)
```

<details><summary>Lit wiring and actual compiler output</summary>

- World Normal / Out → Distance / A
- View Direction / Out → Distance / B
- Distance / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  1 instructions
000  DISTANCE  R0, NormalWS, ViewWS  aux=3  [node]
Metallic = R0
```

</details>

[Length](Vector.md#length) | [Subtract](Math.md#subtract) | [Index](README.md)

<a id="normalize"></a>

## Normalize

`normalize` | Lit / Screen Filter | Vertex (Lit) or fragment

Preserves direction while setting a nonzero vector's length to one.

![The gold arrow is (0.6, 0.8). Its length is 1 and its direction matches (3, 4).](/media/shader-graph/normalize.svg)

_The gold arrow is (0.6, 0.8). Its length is 1 and its direction matches (3, 4)._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Numeric vector | Wire required |
| Out | Out | `out` | Numeric vector | — |

Zero remains zero. Use a numeric vector. Convert RGB with Color to Vector before normalizing it.

**Shader equivalent**

```hlsl
out = safeNormalize(In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- World Normal / Out → Normalize / In
- Normalize / Out → Split / In
- Split / X → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  NORMALIZE  R0, NormalWS  aux=3  [node]
001  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[Length](Vector.md#length) | [Dot Product](Vector.md#dot) | [Index](README.md)

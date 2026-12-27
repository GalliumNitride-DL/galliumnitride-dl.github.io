# UV

[All nodes](README.md) | [Port types and defaults](../Types.md) | [Compiler listings](../Performance.md)

The equations are HLSL-style pseudocode. Expand an example to see actual instructions for the entire wiring, including any conversion nodes. Results depend on connections and constants.

[Tiling and Offset](#tilingOffset) / [Pan](#pan) / [Rotate](#rotate) / [Polar Coordinates](#polar) / [Flipbook](#flipbook)

<a id="tilingOffset"></a>

## Tiling and Offset

`tilingOffset` | Lit / Screen Filter | Vertex (Lit) or fragment

Scales UV around the origin, then translates it.

![Checker with tiling (2, 3).](/media/shader-graph/tilingOffset.png)

_Checker with tiling (2, 3)._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | UV | `uv` | Vector2 | UV0 |
| In | Tiling | `tiling` | Vector2 | `(1, 1)` |
| In | Offset | `offset` | Vector2 | `(0, 0)` |
| Out | Out | `out` | Vector2 | — |

Set Tiling to (2, 3) to repeat a wrapping texture twice across and three times up. A clamped texture extends its border.

**Shader equivalent**

```hlsl
out = uv * tiling + offset
```

<details><summary>Lit wiring and actual compiler output</summary>

- Tiling and Offset / Tiling = `(2, 3)`
- Tiling and Offset / Out → Split / In
- Split / X → Output / Metallic

```text
CPU uniforms
K0 = (2, 3, 0, 0)

Vertex  0 instructions

Fragment  2 instructions
000  MUL  R0, UV0, K0  aux=0  [node]
001  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[Pan](UV.md#pan) | [UV](Input.md#uv) | [Index](README.md)

<a id="pan"></a>

## Pan

`pan` | Lit / Screen Filter | Vertex (Lit) or fragment

Slides the sampling coordinates at a constant rate.

![Checker at 0.2 seconds and speed (1, 0).](/media/shader-graph/pan.png)

_Checker at 0.2 seconds and speed (1, 0)._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | UV | `uv` | Vector2 | UV0 |
| In | Speed | `speed` | Vector2 | `(1, 0)` |
| In | Time | `time` | Float | Level Time |
| Out | Out | `out` | Vector2 | — |

Speed uses UV units per second. Positive X samples farther right, so the visible pattern moves left.

**Shader equivalent**

```hlsl
out = uv + speed * time
```

<details><summary>Lit wiring and actual compiler output</summary>

- Pan / Out → Split / In
- Split / X → Output / Metallic

```text
CPU uniforms
K0 = (1, 0, 0, 0)

Vertex  0 instructions

Fragment  3 instructions
000  MUL  R0, K0, LevelSeconds  aux=0  [node]
001  ADD  R0, UV0, R0  aux=0  [node]
002  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[Level Time](Input.md#time) | [Tiling and Offset](UV.md#tilingOffset) | [Index](README.md)

<a id="rotate"></a>

## Rotate

`rotate` | Lit / Screen Filter | Vertex (Lit) or fragment

Rotates sampling coordinates around a center.

![Checker sampled with a rotation of 0.65 radians.](/media/shader-graph/rotate.png)

_Checker sampled with a rotation of 0.65 radians._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | UV | `uv` | Vector2 | UV0 |
| In | Center | `center` | Vector2 | `(0.5, 0.5)` |
| In | Radians | `angle` | Float | `0` |
| Out | Out | `out` | Vector2 | — |

Use π/2 for a quarter turn. Sampling coordinates rotate counterclockwise for a positive angle. The visible pattern turns the opposite way.

**Shader equivalent**

```hlsl
out = center + rotate2D(uv - center, radians)
```

<details><summary>Lit wiring and actual compiler output</summary>

- Rotate / Radians = `0.65`
- Rotate / Out → Split / In
- Split / X → Output / Metallic

```text
CPU uniforms
K0 = (0.5, 0.5, 0, 0)
K1 = (-1, 1, 0, 0)

Vertex  0 instructions

Fragment  7 instructions
000  SUB  R0, UV0, K0  aux=0  [node]
001  SWZ  R1, R0  aux=257  [node]
002  MUL  R1, R1, K1  aux=0  [node]
003  MULI  R0, R0, 0.7960838  aux=0  [node]
004  MAD_RIR  R0, R1, 0.6051864, R0  aux=0  [node]
005  ADD  R0, R0, K0  aux=0  [node]
006  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[Polar Coordinates](UV.md#polar) | [Sine](Trigonometry.md#sine) | [Index](README.md)

<a id="polar"></a>

## Polar Coordinates

`polar` | Lit / Screen Filter | Vertex (Lit) or fragment

Converts UV to radius and angle in radians.

![Checker sampled using radius and angle.](/media/shader-graph/polar.png)

_Checker sampled using radius and angle._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | UV | `uv` | Vector2 | UV0 |
| In | Center | `center` | Vector2 | `(0.5, 0.5)` |
| Out | Out | `out` | Vector2 | — |

X is radius. Y jumps at the negative X axis. Divide the angle by 2π and add 0.5 to get a unit ramp.

**Shader equivalent**

```hlsl
out = float2(length(uv - center), atan2(uv.y - center.y, uv.x - center.x))
```

<details><summary>Lit wiring and actual compiler output</summary>

- Polar Coordinates / Out → Split / In
- Split / X → Output / Metallic

```text
CPU uniforms
K0 = (0.5, 0.5, 0, 0)

Vertex  0 instructions

Fragment  7 instructions
000  SUB  R0, UV0, K0  aux=0  [node]
001  LENGTH  R1, R0  aux=2  [node]
002  SWZ  R2, R0  aux=1  [node]
003  SWZ  R0, R0  aux=0  [node]
004  ATAN2  R0, R2, R0  aux=0  [node]
005  JOIN  R0, R1, R0  aux=0  [node]
006  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[Atan2](Trigonometry.md#atan2) | [Length](Vector.md#length) | [Index](README.md)

<a id="flipbook"></a>

## Flipbook

`flipbook` | Lit / Screen Filter | Vertex (Lit) or fragment

Selects a cell from a regularly divided texture sheet.

![Frame 6 of a 4 × 4 grid over a checker.](/media/shader-graph/flipbook.png)

_Frame 6 of a 4 × 4 grid over a checker._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | UV | `uv` | Vector2 | UV0 |
| In | Columns, Rows | `size` | Vector2 | `(4, 4)` |
| In | Frame | `index` | Float | `0` |
| Out | Out | `out` | Vector2 | — |

Frame 0 starts at the bottom left. Columns advance first. Use nonnegative frames. At four columns, frame 6 is column 3, row 2 counting from one. A 4 × 4 sheet wraps at frame 16.

**Shader equivalent**

```hlsl
out = (uv + tileXY(floor(frame))) / max(1, floor(grid))
```

<details><summary>Lit wiring and actual compiler output</summary>

- Flipbook / Frame = `6`
- Flipbook / Out → Split / In
- Split / X → Output / Metallic

```text
CPU uniforms
K0 = (2, 1, 0, 0)
K1 = (4, 4, 0, 0)

Vertex  0 instructions

Fragment  3 instructions
000  ADD  R0, UV0, K0  aux=0  [node]
001  DIV  R0, R0, K1  aux=0  [node]
002  SWZ  R0, R0  aux=0  [channel]
Metallic = R0
```

</details>

[Floor](Math.md#floor) | [Level Time](Input.md#time) | [Index](README.md)

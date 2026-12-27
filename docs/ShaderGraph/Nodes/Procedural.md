# Procedural

[All nodes](README.md) | [Port types and defaults](../Types.md) | [Compiler listings](../Performance.md)

The equations are HLSL-style pseudocode. Expand an example to see actual instructions for the entire wiring, including any conversion nodes. Results depend on connections and constants.

[Wave 01](#wave01) / [Gradient](#gradient) / [Checkerboard](#checkerboard) / [Hash](#hash) / [Value Noise](#noise)

<a id="wave01"></a>

## Wave 01

`wave01` | Lit / Screen Filter | Vertex (Lit) or fragment

Generates a moving sine wave between zero and one.

![Wave at 0.2 seconds with U driving X.](/media/shader-graph/wave01.png)

_Wave at 0.2 seconds with U driving X._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | X | `x` | Float | `0` |
| In | Time | `time` | Float | Level Time |
| In | Frequency | `frequency` | Float | `25.132742` |
| In | Rate | `rate` | Float | `-3.2` |
| Out | Out | `out` | Float | — |

Frequency is radians per unit and Rate is radians per second. The default frequency gives four cycles across U. Set Rate to zero to freeze.

**Shader equivalent**

```hlsl
out = 0.5 + 0.5 * sin(X * frequency + time * rate)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Wave 01 / X
- Wave 01 / Out → Output / Metallic

```text
CPU uniforms
K0 = (25.1327419, -3.2, 0, 0)

Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  OSC01  R0, R0, LevelSeconds, K0  aux=0  [node]
Metallic = R0
```

</details>

[Level Time](Input.md#time) | [Fourth Power](Math.md#fourthPower) | [Index](README.md)

<a id="gradient"></a>

## Gradient

`gradient` | Lit / Screen Filter | Vertex (Lit) or fragment

Blends two colors using a clamped ramp.

![U drives T, with brightness shown from dark to cyan.](/media/shader-graph/gradient.png)

_U drives T, with brightness shown from dark to cyan._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | Start | `a` | Color | `(0, 0, 0)` |
| In | End | `b` | Color | `(1, 1, 1)` |
| In | T | `t` | Float | `0.5` |
| Out | Out | `out` | Color | — |

Feed Screen Position Y into T to draw a vertical sky gradient. T below zero keeps Start and above one keeps End.

**Shader equivalent**

```hlsl
out = lerp(start, end, saturate(T))
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Gradient / T
- Gradient / Out → Output / Base Color

```text
CPU uniforms
K0 = (0, 0, 0, 0)
K1 = (1, 1, 1, 0)

Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SAT  R0, R0  aux=0  [node]
002  LERP  R0, K0, K1, R0  aux=0  [node]
BaseColor = R0
```

</details>

[Lerp](Range.md#lerp) | [Saturate](Range.md#saturate) | [Index](README.md)

<a id="checkerboard"></a>

## Checkerboard

`checkerboard` | Lit / Screen Filter | Vertex (Lit) or fragment

Alternates zeros and ones across a rectangular grid.

![Eight cells per axis.](/media/shader-graph/checkerboard.png)

_Eight cells per axis._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | UV | `uv` | Vector2 | UV0 |
| In | Scale | `scale` | Vector2 | `(8, 8)` |
| Out | Out | `out` | Float | — |

The default has eight cells per axis. Use as a Lerp mask to inspect stretching or mirrored UV islands.

**Shader equivalent**

```hlsl
out = fmod(abs(floor(U * scale.x) + floor(V * scale.y)), 2)
```

<details><summary>Lit wiring and actual compiler output</summary>

- Checkerboard / Out → Output / Metallic

```text
CPU uniforms
K0 = (8, 8, 0, 0)

Vertex  0 instructions

Fragment  7 instructions
000  MUL  R0, UV0, K0  aux=0  [node]
001  FLOOR  R0, R0  aux=0  [node]
002  SWZ  R1, R0  aux=0  [node]
003  SWZ  R0, R0  aux=1  [node]
004  ADD  R0, R1, R0  aux=0  [node]
005  ABS  R0, R0  aux=0  [node]
006  REMI  R0, R0, 2  aux=0  [node]
Metallic = R0
```

</details>

[Tiling and Offset](UV.md#tilingOffset) | [Floor](Math.md#floor) | [Index](README.md)

<a id="hash"></a>

## Hash

`hash` | Lit / Screen Filter | Vertex (Lit) or fragment

Produces a repeatable value in [0, 1) for each integer cell.

![Hash of UV0 multiplied by 16.](/media/shader-graph/hash.png)

_Hash of UV0 multiplied by 16._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | UV | `uv` | Vector2 | UV0 |
| Out | Out | `out` | Float | — |

Ordinary UV0 mostly falls inside one cell. Multiply UV by 16 to reveal a 16 × 16 patchwork.

**Shader equivalent**

```hlsl
out = hash2(floor(uv))
```

<details><summary>Lit wiring and actual compiler output</summary>

- Hash / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  1 instructions
000  HASH2  R0, UV0  aux=0  [node]
Metallic = R0
```

</details>

[Value Noise](Procedural.md#noise) | [Floor](Math.md#floor) | [Index](README.md)

<a id="noise"></a>

## Value Noise

`noise` | Lit / Screen Filter | Vertex (Lit) or fragment

Blends four hashed corners using smooth cubic weights.

![Value Noise at scale 8.](/media/shader-graph/noise.png)

_Value Noise at scale 8._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | UV | `uv` | Vector2 | UV0 |
| In | Scale | `scale` | Float | `8` |
| Out | Out | `out` | Float | — |

Scale controls cell density. Feed Pan into UV for drifting clouds. This costs more arithmetic than a single Hash.

**Shader equivalent**

```hlsl
out = smoothValueNoise(uv * scale)
```

<details><summary>Lit wiring and actual compiler output</summary>

- Value Noise / Out → Output / Metallic

```text
CPU uniforms
K0 = (1, 0, 0, 0)
K1 = (0, 1, 0, 0)
K2 = (1, 1, 0, 0)

Vertex  0 instructions

Fragment  16 instructions
000  MULI  R0, UV0, 8  aux=0  [node]
001  FLOOR  R1, R0  aux=0  [node]
002  FRAC  R0, R0  aux=0  [node]
003  SMOOTH01  R0, R0  aux=0  [node]
004  HASH2  R2, R1  aux=0  [node]
005  ADD  R3, R1, K0  aux=0  [node]
006  HASH2  R3, R3  aux=0  [node]
007  SWZ  R4, R0  aux=0  [node]
008  LERP  R2, R2, R3, R4  aux=0  [node]
009  ADD  R3, R1, K1  aux=0  [node]
010  HASH2  R3, R3  aux=0  [node]
011  ADD  R1, R1, K2  aux=0  [node]
012  HASH2  R1, R1  aux=0  [node]
013  LERP  R1, R3, R1, R4  aux=0  [node]
014  SWZ  R0, R0  aux=1  [node]
015  LERP  R0, R2, R1, R0  aux=0  [node]
Metallic = R0
```

</details>

[Hash](Procedural.md#hash) | [Smoothstep](Range.md#smoothstep) | [Index](README.md)

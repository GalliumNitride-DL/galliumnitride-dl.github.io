# Derivative

[All nodes](README.md) | [Port types and defaults](../Types.md) | [Compiler listings](../Performance.md)

The equations are HLSL-style pseudocode. Expand an example to see actual instructions for the entire wiring, including any conversion nodes. Results depend on connections and constants.

[DDX](#ddx) / [DDY](#ddy) / [Fwidth](#fwidth)

<a id="ddx"></a>

## DDX

`ddx` | Lit / Screen Filter | Fragment

Estimates signed change between neighboring fragments along screen X.

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Try a U ramp. Its slope depends on projection and resolution. A derivative cannot depend on another derivative.

**Shader equivalent**

```hlsl
out = ddx(In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → DDX / In
- DDX / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  DDX  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[DDY](Derivative.md#ddy) | [Fwidth](Derivative.md#fwidth) | [Index](README.md)

<a id="ddy"></a>

## DDY

`ddy` | Lit / Screen Filter | Fragment

Estimates signed change between neighboring fragments along screen Y.

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Use Absolute if you only need the magnitude. Nesting DDX, DDY or Fwidth is rejected.

**Shader equivalent**

```hlsl
out = ddy(In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → DDY / In
- DDY / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  DDY  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[DDX](Derivative.md#ddx) | [Fwidth](Derivative.md#fwidth) | [Index](README.md)

<a id="fwidth"></a>

## Fwidth

`fwidth` | Lit / Screen Filter | Fragment

Estimates the width of a pixel in the input signal.

![Fwidth of a 13 × 13 checker evaluated in 2 × 2 pixel groups.](/media/shader-graph/fwidth.png)

_Fwidth of a 13 × 13 checker evaluated in 2 × 2 pixel groups._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

For a soft outline, use this width to separate the two Smoothstep edges around a threshold. Compute it before turning the signal into a binary mask.

**Shader equivalent**

```hlsl
out = abs(ddx(In)) + abs(ddy(In))
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Fwidth / In
- Fwidth / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  6 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  DDX  R1, R0  aux=0  [node]
002  ABS  R1, R1  aux=0  [node]
003  DDY  R0, R0  aux=0  [node]
004  ABS  R0, R0  aux=0  [node]
005  ADD  R0, R1, R0  aux=0  [node]
Metallic = R0
```

</details>

[DDX](Derivative.md#ddx) | [Smoothstep](Range.md#smoothstep) | [Index](README.md)

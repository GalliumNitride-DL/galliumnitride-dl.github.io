# Range

[Node Library](README.md) | [Port types and defaults](../Types.md) | [Compiler listings](../Performance.md)

Limit, remap and blend values. Clamp stops at the ends of a range. Remap can extrapolate beyond them.

<a id="minimum"></a>

## Minimum

`minimum` | Lit / Screen Filter | Vertex (Lit) or fragment

Takes the smaller value in each lane.

![Values above 0.5 flatten at the ceiling. Lower values pass through.](/media/shader-graph/minimum.svg)

_Values above 0.5 flatten at the ceiling. Lower values pass through._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | A | `a` | Dynamic | `0` |
| In | B | `b` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

For white-on-black masks, keep their intersection. Use a constant B for a ceiling.

**Shader equivalent**

```hlsl
out = min(A, B)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Minimum / A
- UV / V → Minimum / B
- Minimum / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  MIN  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[Maximum](Range.md#maximum) | [Clamp](Range.md#clamp) | [Index](README.md)

<a id="maximum"></a>

## Maximum

`maximum` | Lit / Screen Filter | Vertex (Lit) or fragment

Takes the larger value in each lane.

![Values below 0.5 rise to the floor. Higher values pass through.](/media/shader-graph/maximum.svg)

_Values below 0.5 rise to the floor. Higher values pass through._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | A | `a` | Dynamic | `0` |
| In | B | `b` | Dynamic | `1` |
| Out | Out | `out` | Dynamic | — |

Combine two masks without adding their overlap. Use a constant B for a lower bound.

**Shader equivalent**

```hlsl
out = max(A, B)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Maximum / A
- UV / V → Maximum / B
- Maximum / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  MAX  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[Minimum](Range.md#minimum) | [Clamp](Range.md#clamp) | [Index](README.md)

<a id="clamp"></a>

## Clamp

`clamp` | Lit / Screen Filter | Vertex (Lit) or fragment

Limits values between two endpoints, sorting reversed bounds.

![The ramp stays between 0.2 and 0.8. Only the middle changes.](/media/shader-graph/clamp.svg)

_The ramp stays between 0.2 and 0.8. Only the middle changes._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| In | Min | `b` | Dynamic | `0` |
| In | Max | `c` | Dynamic | `1` |
| Out | Out | `out` | Dynamic | — |

Limit a moving opacity to 0.2–0.8. Reversing the endpoints does not invert a ramp.

**Shader equivalent**

```hlsl
out = clamp(In, min(lo, hi), max(lo, hi))
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Clamp / In
- Clamp / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SAT  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Saturate](Range.md#saturate) | [Remap](Range.md#remap) | [Index](README.md)

<a id="saturate"></a>

## Saturate

`saturate` | Lit / Screen Filter | Vertex (Lit) or fragment

Clamps each lane to [0, 1].

![Saturate](/media/shader-graph/saturate.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

After dividing Eye depth by a fade distance, use Saturate before Lerp to end the transition.

**Shader equivalent**

```hlsl
out = saturate(In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Saturate / In
- Saturate / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SAT  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Clamp](Range.md#clamp) | [One Minus](Math.md#oneMinus) | [Index](README.md)

<a id="lerp"></a>

## Lerp

`lerp` | Lit / Screen Filter | Vertex (Lit) or fragment

Mixes A and B with a scalar or matching numeric mask.

![Mixing the two endpoints at T = 0.5 gives equal red and blue values.](/media/shader-graph/lerp.svg)

_Mixing the two endpoints at T = 0.5 gives equal red and blue values._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | A | `a` | Dynamic | `0` |
| In | B | `b` | Dynamic | `1` |
| In | T | `c` | Dynamic | `0.5` |
| Out | Out | `out` | Dynamic | — |

T = 1.5 extrapolates past B. Gradient clamps its factor. For RGB channel weights use a numeric Vector3.

**Shader equivalent**

```hlsl
out = A + (B - A) * T
```

<details><summary>Lit wiring and actual compiler output</summary>

- Lerp / B = `0.75`
- UV / U → Lerp / T
- Lerp / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  LERP_RIR  R0, Zero, 0.75, R0  aux=0  [node]
Metallic = R0
```

</details>

[Gradient](Procedural.md#gradient) | [Smoothstep](Range.md#smoothstep) | [Index](README.md)

<a id="step"></a>

## Step

`step` | Lit / Screen Filter | Vertex (Lit) or fragment

Switches from zero to one at the edge.

![Step](/media/shader-graph/step.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | Edge | `a` | Dynamic | `0.5` |
| In | In | `b` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Edge is the first port. With Edge 0.5, an input of exactly 0.5 gives 1. Use Smoothstep for a soft edge.

**Shader equivalent**

```hlsl
out = In >= Edge ? 1 : 0
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Step / In
- Step / Out → Output / Metallic

```text
CPU uniforms
K0 = (0.5, 0.5, 0.5, 0.5)

Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  STEP  R0, K0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Smoothstep](Range.md#smoothstep) | [Compare](Logic.md#compare) | [Index](README.md)

<a id="smoothstep"></a>

## Smoothstep

`smoothstep` | Lit / Screen Filter | Vertex (Lit) or fragment

Produces a smooth cubic transition with flat ends.

![Smoothstep](/media/shader-graph/smoothstep.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| In | Min | `b` | Dynamic | `0` |
| In | Max | `c` | Dynamic | `1` |
| Out | Out | `out` | Dynamic | — |

The ports are In, Min, Max. Equal or descending bounds switch at Min. Invert a rising ramp with One Minus.

**Shader equivalent**

```hlsl
out = hi <= lo ? step(lo, In) : smoothstep(lo, hi, In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Smoothstep / In
- Smoothstep / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SMOOTH01  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Step](Range.md#step) | [Fwidth](Derivative.md#fwidth) | [Index](README.md)

<a id="remap"></a>

## Remap

`remap` | Lit / Screen Filter | Vertex (Lit) or fragment

Converts a scalar or every vector lane between two ranges.

![Remap](/media/shader-graph/remap.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| In | In Range | `from` | Vector2 | `(0, 1)` |
| In | Out Range | `to` | Vector2 | `(-1, 1)` |
| Out | Out | `out` | Dynamic | — |

Defaults send 0, 0.5, 1 to −1, 0, 1. Outside values extrapolate. Reverse the output endpoints to invert. Equal input endpoints give the first output endpoint.

**Shader equivalent**

```hlsl
out = to.x + safeDiv(In - from.x, from.y - from.x) * (to.y - to.x)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Remap / In
- Remap / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  MAD_RII  R0, R0, 2, -1  aux=0  [node]
Metallic = R0
```

</details>

[Saturate](Range.md#saturate) | [Lerp](Range.md#lerp) | [Index](README.md)

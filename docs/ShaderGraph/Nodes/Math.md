# Math

[Node Library](README.md) | [Port types and defaults](../Types.md) | [Compiler listings](../Performance.md)

Calculate each component independently. Use Multiply for a gain, Fraction to repeat a ramp and Fourth Power to narrow a bright band.

<a id="add"></a>

## Add

`add` | Lit / Screen Filter | Vertex (Lit) or fragment

Adds matching components.

![Adding 0.25 shifts the entire ramp upward.](/media/shader-graph/add.svg)

_Adding 0.25 shifts the entire ramp upward._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | A | `a` | Dynamic | `0` |
| In | B | `b` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Add an accent to the existing Emission. A scalar brightens all three channels equally.

**Shader equivalent**

```hlsl
out = A + B
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Add / A
- UV / V → Add / B
- Add / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  ADD  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[Subtract](Math.md#subtract) | [Multiply](Math.md#multiply) | [Index](README.md)

<a id="subtract"></a>

## Subtract

`subtract` | Lit / Screen Filter | Vertex (Lit) or fragment

Measures a signed difference.

![Subtracting 0.5 centers the ramp. The right half stays positive.](/media/shader-graph/subtract.svg)

_Subtracting 0.5 centers the ramp. The right half stays positive._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | A | `a` | Dynamic | `0` |
| In | B | `b` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Subtract (0.5, 0.5) from UV to center it. Swap A and B to reverse the direction.

**Shader equivalent**

```hlsl
out = A - B
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Subtract / A
- UV / V → Subtract / B
- Subtract / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  SUB  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[Add](Math.md#add) | [Absolute](Math.md#absolute) | [Index](README.md)

<a id="multiply"></a>

## Multiply

`multiply` | Lit / Screen Filter | Vertex (Lit) or fragment

Multiplies component by component.

![At a gain of two, a mask reaches one halfway across the ramp.](/media/shader-graph/multiply.svg)

_At a gain of two, a mask reaches one halfway across the ramp._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | A | `a` | Dynamic | `0` |
| In | B | `b` | Dynamic | `1` |
| Out | Out | `out` | Dynamic | — |

Multiply RGB by a mask to darken it. To sum the products, convert colors to numeric vectors and use Dot Product.

**Shader equivalent**

```hlsl
out = A * B
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Multiply / A
- UV / V → Multiply / B
- Multiply / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  MUL  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[Divide](Math.md#divide) | [Dot Product](Vector.md#dot) | [Index](README.md)

<a id="divide"></a>

## Divide

`divide` | Lit / Screen Filter | Vertex (Lit) or fragment

Divides each lane, returning zero for a zero divisor.

![Dividing eye depth by 10 makes a distance of 10 units equal to one.](/media/shader-graph/divide.svg)

_Dividing eye depth by 10 makes a distance of 10 units equal to one._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | A | `a` | Dynamic | `0` |
| In | B | `b` | Dynamic | `1` |
| Out | Out | `out` | Dynamic | — |

Eye depth divided by 10 reaches 1 at ten units. Protect very small denominators with Maximum if spikes are undesirable.

**Shader equivalent**

```hlsl
out = safeDiv(A, B)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Divide / A
- UV / V → Divide / B
- Divide / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  DIV  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[Reciprocal](Math.md#reciprocal) | [Remap](Range.md#remap) | [Index](README.md)

<a id="oneMinus"></a>

## One Minus

`oneMinus` | Lit / Screen Filter | Vertex (Lit) or fragment

Inverts a unit mask around its midpoint.

![One Minus](/media/shader-graph/oneMinus.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

0.2 becomes 0.8. Values above one go negative. Saturate first for a bounded inversion.

**Shader equivalent**

```hlsl
out = 1 - In
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → One Minus / In
- One Minus / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SUB  R0, One, R0  aux=0  [node]
Metallic = R0
```

</details>

[Negate](Math.md#negate) | [Subtract](Math.md#subtract) | [Index](README.md)

<a id="negate"></a>

## Negate

`negate` | Lit / Screen Filter | Vertex (Lit) or fragment

Reverses the sign of each lane.

![Negation reverses the sign on both sides of zero.](/media/shader-graph/negate.svg)

_Negation reverses the sign on both sides of zero._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Negate a Pan speed to reverse motion. A zero stays zero.

**Shader equivalent**

```hlsl
out = -In
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Negate / In
- Negate / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  NEG  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[One Minus](Math.md#oneMinus) | [Absolute](Math.md#absolute) | [Index](README.md)

<a id="absolute"></a>

## Absolute

`absolute` | Lit / Screen Filter | Vertex (Lit) or fragment

Returns the magnitude of each component separately.

![Absolute](/media/shader-graph/absolute.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Subtract 0.5 from U, then take Absolute to mirror a horizontal ramp around the center.

**Shader equivalent**

```hlsl
out = abs(In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Absolute / In
- Absolute / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  ABS  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Sign](Math.md#sign) | [Subtract](Math.md#subtract) | [Index](README.md)

<a id="sign"></a>

## Sign

`sign` | Lit / Screen Filter | Vertex (Lit) or fragment

Returns −1, 0 or +1 for each component.

![Sign](/media/shader-graph/sign.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Use on centered coordinates to choose a direction. The exact center returns zero.

**Shader equivalent**

```hlsl
out = sign(In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Sign / In
- Sign / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SIGN  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Absolute](Math.md#absolute) | [Step](Range.md#step) | [Index](README.md)

<a id="power"></a>

## Power

`power` | Lit / Screen Filter | Vertex (Lit) or fragment

Raises each base component to a shared scalar exponent.

![Power](/media/shader-graph/power.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | Base | `a` | Dynamic | `0` |
| In | Exponent | `b` | Float | `2` |
| Out | Out | `out` | Dynamic | — |

Use an exponent above one to tighten a unit mask. Even with an integer exponent, a negative base returns zero unless the exponent is zero.

**Shader equivalent**

```hlsl
out = exponent == 0 ? 1 : (base <= 0 ? 0 : pow(base, exponent))
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Power / Base
- Power / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  POWI  R0, R0, 2  aux=0  [node]
Metallic = R0
```

</details>

[Fourth Power](Math.md#fourthPower) | [Square Root](Math.md#squareRoot) | [Index](README.md)

<a id="fourthPower"></a>

## Fourth Power

`fourthPower` | Lit / Screen Filter | Vertex (Lit) or fragment

Squares twice and preserves the contribution of negative inputs.

![Fourth Power](/media/shader-graph/fourthPower.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

At −0.5 the result is 0.0625. Follow Wave 01 with this node for a narrower crest.

**Shader equivalent**

```hlsl
out = (In * In) * (In * In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Fourth Power / In
- Fourth Power / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  POW4  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Power](Math.md#power) | [Wave 01](Procedural.md#wave01) | [Index](README.md)

<a id="squareRoot"></a>

## Square Root

`squareRoot` | Lit / Screen Filter | Vertex (Lit) or fragment

Computes the nonnegative square root.

![Square Root](/media/shader-graph/squareRoot.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

A mask value of 0.25 becomes 0.5. Negative values become zero.

**Shader equivalent**

```hlsl
out = sqrt(max(0, In))
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Square Root / In
- Square Root / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SQRT  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Power](Math.md#power) | [Absolute](Math.md#absolute) | [Index](README.md)

<a id="reciprocal"></a>

## Reciprocal

`reciprocal` | Lit / Screen Filter | Vertex (Lit) or fragment

Returns the reciprocal of each component.

![The reciprocal changes sign across zero. At exactly zero DLFC returns zero.](/media/shader-graph/reciprocal.svg)

_The reciprocal changes sign across zero. At exactly zero DLFC returns zero._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Use to convert a positive repeat count to tile size. Exactly zero returns zero.

**Shader equivalent**

```hlsl
out = safeDiv(1, In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Reciprocal / In
- Reciprocal / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  DIV  R0, One, R0  aux=0  [node]
Metallic = R0
```

</details>

[Divide](Math.md#divide) | [Maximum](Range.md#maximum) | [Index](README.md)

<a id="exp2"></a>

## Exponential (Base 2)

`exp2` | Lit / Screen Filter | Vertex (Lit) or fragment

Raises two to each input component, subject to the VM bounds.

![Exponential (Base 2)](/media/shader-graph/exp2.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Multiply Emission by this result. An input of 1 doubles brightness and −1 halves it.

**Shader equivalent**

```hlsl
out = In < -126 ? 0 : exp2(min(20, In))
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Exponential (Base 2) / In
- Exponential (Base 2) / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  EXP2  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Logarithm (Base 2)](Math.md#log2) | [Multiply](Math.md#multiply) | [Index](README.md)

<a id="log2"></a>

## Logarithm (Base 2)

`log2` | Lit / Screen Filter | Vertex (Lit) or fragment

Reports the base-two logarithm.

![Logarithm (Base 2)](/media/shader-graph/log2.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

8 maps to 3. Zero and negative inputs return −126. Clamp to a useful lower value before displaying.

**Shader equivalent**

```hlsl
out = log2(max(In, exp2(-126)))
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Logarithm (Base 2) / In
- Logarithm (Base 2) / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  LOG2  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Exponential (Base 2)](Math.md#exp2) | [Maximum](Range.md#maximum) | [Index](README.md)

<a id="floor"></a>

## Floor

`floor` | Lit / Screen Filter | Vertex (Lit) or fragment

Rounds toward negative infinity.

![Floor](/media/shader-graph/floor.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Use Floor on scaled UV for integer cell IDs. −1.2 becomes −2.

**Shader equivalent**

```hlsl
out = floor(In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Floor / In
- Floor / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  FLOOR  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Ceiling](Math.md#ceiling) | [Fraction](Math.md#fraction) | [Index](README.md)

<a id="ceiling"></a>

## Ceiling

`ceiling` | Lit / Screen Filter | Vertex (Lit) or fragment

Rounds toward positive infinity.

![Ceiling](/media/shader-graph/ceiling.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Use for the next grid boundary. −1.2 becomes −1 and 1.2 becomes 2.

**Shader equivalent**

```hlsl
out = ceil(In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Ceiling / In
- Ceiling / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  CEIL  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Floor](Math.md#floor) | [Truncate](Math.md#truncate) | [Index](README.md)

<a id="round"></a>

## Round

`round` | Lit / Screen Filter | Vertex (Lit) or fragment

Rounds to the nearest integer, with ties going to even.

![Round](/media/shader-graph/round.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Both 1.5 and 2.5 give 2. Use Floor when a frame must never advance early.

**Shader equivalent**

```hlsl
out = round(In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Round / In
- Round / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  ROUND  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Floor](Math.md#floor) | [Truncate](Math.md#truncate) | [Index](README.md)

<a id="truncate"></a>

## Truncate

`truncate` | Lit / Screen Filter | Vertex (Lit) or fragment

Drops the fractional part toward zero.

![Truncate](/media/shader-graph/truncate.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

−1.9 becomes −1. Floor would choose the preceding cell at −2.

**Shader equivalent**

```hlsl
out = trunc(In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Truncate / In
- Truncate / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  TRUNC  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Floor](Math.md#floor) | [Remainder](Math.md#remainder) | [Index](README.md)

<a id="fraction"></a>

## Fraction

`fraction` | Lit / Screen Filter | Vertex (Lit) or fragment

Repeats any coordinate in the half-open range [0, 1).

![Fraction](/media/shader-graph/fraction.svg)

_Raw output against U with the other inputs at their defaults._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | In | `a` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Fraction of −0.2 is 0.8. Apply it to time for a one-second ramp.

**Shader equivalent**

```hlsl
out = In - floor(In)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Fraction / In
- Fraction / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  FRAC  R0, R0  aux=0  [node]
Metallic = R0
```

</details>

[Floor](Math.md#floor) | [Remainder](Math.md#remainder) | [Index](README.md)

<a id="remainder"></a>

## Remainder

`remainder` | Lit / Screen Filter | Vertex (Lit) or fragment

Returns a remainder with the dividend's sign.

![Remainder keeps the sign of A. Each complete unit starts a new ramp.](/media/shader-graph/remainder.svg)

_Remainder keeps the sign of A. Each complete unit starts a new ramp._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | A | `a` | Dynamic | `0` |
| In | B | `b` | Dynamic | `1` |
| Out | Out | `out` | Dynamic | — |

−5 with divisor 2 gives −1. A zero divisor or an absolute quotient of at least 8,388,608 gives zero.

**Shader equivalent**

```hlsl
out = safeFmod(A, B)
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Remainder / A
- UV / V → Remainder / B
- Remainder / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  REM  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[Fraction](Math.md#fraction) | [Truncate](Math.md#truncate) | [Index](README.md)

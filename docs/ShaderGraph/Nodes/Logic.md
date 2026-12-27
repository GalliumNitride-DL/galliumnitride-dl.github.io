# Logic

[Node Library](README.md) | [Port types and defaults](../Types.md) | [Compiler listings](../Performance.md)

Turn a comparison into a numeric mask or choose between two values. Both branches of Select can still cost texture reads.

<a id="compare"></a>

## Compare

`compare` | Lit / Screen Filter | Vertex (Lit) or fragment

Tests the chosen relation component by component and returns numeric masks.

![In Greater or Equal mode, a value exactly at 0.5 produces one.](/media/shader-graph/compare.svg)

_In Greater or Equal mode, a value exactly at 0.5 produces one._

**Modes**　`0` Equal / `1` Not Equal / `2` Less / `3` Less or Equal / `4` Greater / `5` Greater or Equal. Mode 0 is the default.

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | A | `a` | Dynamic | `0` |
| In | B | `b` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

The formula shows Equal. For approximate equality, test whether Absolute(A − B) is less than a small tolerance.

**Shader equivalent**

```hlsl
out = (A == B) ? 1 : 0
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Compare / A
- UV / V → Compare / B
- Compare / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  3 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SWZ  R1, UV0  aux=1  [coord]
002  CMP  R0, R0, R1  aux=0  [node]
Metallic = R0
```

</details>

[Step](Range.md#step) | [Select](Logic.md#select) | [Index](README.md)

<a id="select"></a>

## Select

`select` | Lit / Screen Filter | Vertex (Lit) or fragment

Chooses between two values using a numeric condition.

![With True set to 8 and False set to 2, a negative condition also chooses 8.](/media/shader-graph/select.svg)

_With True set to 8 and False set to 2, a negative condition also chooses 8._

| Role | Port | Key | Type | Unconnected input |
|---|---|---|---|---|
| In | Condition | `a` | Dynamic | `0` |
| In | True | `b` | Dynamic | `1` |
| In | False | `c` | Dynamic | `0` |
| Out | Out | `out` | Dynamic | — |

Any nonzero value, including a negative number, selects True. Both inputs can still incur sampling costs.

**Shader equivalent**

```hlsl
out = condition != 0 ? whenTrue : whenFalse
```

<details><summary>Lit wiring and actual compiler output</summary>

- UV / U → Select / Condition
- Select / Out → Output / Metallic

```text
Vertex  0 instructions

Fragment  2 instructions
000  SWZ  R0, UV0  aux=0  [coord]
001  SELECT_RII  R0, R0, 1, 0  aux=0  [node]
Metallic = R0
```

</details>

[Compare](Logic.md#compare) | [Lerp](Range.md#lerp) | [Index](README.md)

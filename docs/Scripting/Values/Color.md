# Color

Color components are `r`, `g`, `b` and `a`. Authored script property colors start opaque. Individual destinations can clamp channels even when the source is HDR.

| Expression | Result | Behavior |
| --- | --- | --- |
| `Color(r, g, b, a?)` | `Color` | RGBA table with `r`, `g`, `b` and `a`. Alpha defaults to 1. Use 0–1 for normal channels. HDR values can exceed 1 when the destination allows it. |

`?` indicates an optional argument or nullable result.

Arguments for vector, color, rotation and interpolation helpers must be finite. Components must lie within ±1,000,000.

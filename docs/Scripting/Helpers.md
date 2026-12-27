# Lua Helpers

Browse [basic helpers](Values/Basic.md), [strings](Values/String.md), [math](Values/Math.md), [Vector3](Values/Vector3.md), [Quaternion](Values/Quaternion.md) and [Color](Values/Color.md), or search all functions below.

This is the complete built-in helper set for the 0.5 playtest environment. Use periods when calling library functions. `?` marks an optional argument or nullable result. Numeric inputs must be finite. Vector, color, quaternion and interpolator arguments use single-precision components in the range ±1,000,000.

## Basic helpers

| Signature | Result | Behavior |
|---|---|---|
| `assert(value, message?)` | `value` | Returns the first argument if truthy. Otherwise raises a callback error. Optional message up to 512 UTF-16 units. |
| `error(message)` | `never` | Raises an error with a string up to 512 UTF-16 units. See [failure behavior](Limits.md). |
| `ipairs(list)` | `iterator` | Iterate consecutive integer slots from 1 until the first `nil`. Use `for i, v in ipairs(list) do … end`. For named fields use direct access. |
| `type(value)` | `string` | Lowercase runtime type, for example `"number"`, `"table"`, `"function"` or `"nil"`. A vector is a table. |
| `tonumber(value)` | `number?` | Accepts a number or a numeric string up to 128 UTF-16 units. Use a period for decimals. An invalid numeric string returns `nil`. Other argument types raise an error. |
| `tostring(value)` | `string` | Formats a finite number, bounded string, Boolean or `nil`. For a handle pass `obj.name` or `obj.id`. |
| `string.len(text)` | `int` | Count UTF-16 code units, up to 4,096. A supplementary character can occupy two units. |
| `string.lower(text)` | `string` | Invariant lowercase. Accepts up to 4,096 UTF-16 units. |
| `string.upper(text)` | `string` | Invariant uppercase. Accepts up to 4,096 UTF-16 units. |

Lua control flow, local functions, tables and arithmetic work normally. Use `list[#list + 1] = value` to append. The environment omits `pairs`, `print`, `require`, `table.insert`, general string formatting, system libraries and direct Unity calls. Use `ctx.log` for diagnostics.

## Math

| Expression | Result | Behavior |
|---|---|---|
| `math.pi` | `number` | π. One full turn is `2 * math.pi` radians. |
| `math.sin(x)` | `number` | Sine of radians. |
| `math.cos(x)` | `number` | Cosine of radians. |
| `math.tan(x)` | `number` | Tangent of radians. Avoid odd multiples of π/2. |
| `math.rad(degrees)` | `number` | Degrees to radians. |
| `math.deg(radians)` | `number` | Radians to degrees. |
| `math.abs(x)` | `number` | Absolute value. |
| `math.sqrt(x)` | `number` | Square root. Keep x nonnegative to avoid a nonfinite result. |
| `math.floor(x)` | `number` | Round toward negative infinity. |
| `math.ceil(x)` | `number` | Round toward positive infinity. |
| `math.min(a, b)` | `number` | Smaller of two numbers. |
| `math.max(a, b)` | `number` | Larger of two numbers. |
| `math.clamp(x, low, high)` | `number` | Restrict x to an inclusive interval. Keep low ≤ high. |
| `math.lerp(a, b, t)` | `number` | Linear interpolation from a to b. Clamps t to 0–1. |
| `math.smoothstep(a, b, t)` | `number` | Ease from a to b using a cubic curve with zero end slopes. Clamps t to 0–1. |
| `math.random()` | `number` | Next value from this instance's own stream, 0 inclusive to 1 exclusive. No range or seed argument. Retry continues the sequence. Restart creates new streams in attachment order. |

For a one-second pulse, use `0.5 + 0.5 * math.sin(2 * math.pi * ctx.time)`. For a die roll, use `1 + math.floor(6 * math.random())`. Calls made from `OnRender` can advance the same random sequence used by gameplay.

## Vector, rotation and color

| Expression | Result | Behavior |
|---|---|---|
| `Vector3(x, y, z)` | `Vector3` | New vector with fields `x`, `y` and `z`. Supports `a + b`, `a - b`, `-a`, `a * n`, `n * a` and `a / n` for vectors a and b and scalar n. Avoid division by zero. |
| `v.magnitude` | `number` | Length of a Vector3. |
| `v.normalized` | `Vector3` | Unit direction. Tiny vectors produce a zero vector. |
| `Vector3.lerp(a, b, t)` | `Vector3` | Interpolate between two vectors. Clamps t to 0–1. |
| `Vector3.dot(a, b)` | `number` | Scalar dot product. For unit vectors it is the cosine of their angle. |
| `Vector3.cross(a, b)` | `Vector3` | Vector perpendicular to both inputs. Reversing input order reverses the direction. |
| `Quaternion.euler(angles)` | `Quaternion` | Convert a Vector3 of Euler **degrees** into a rotation with fields `x`, `y`, `z` and `w`. |
| `Quaternion.slerp(a, b, t)` | `Quaternion` | Spherical interpolation of two rotations. Clamps t to 0–1. Rotation arguments are normalized and near-zero quaternions are rejected. |
| `Color(r, g, b, a?)` | `Color` | RGBA table with `r`, `g`, `b` and `a`. Alpha defaults to 1. Use 0–1 for normal channels. HDR values can exceed 1 when the destination allows it. |

Change a copy, then assign the whole value back. For example, inside a writable callback on a Mesh, read `local p = ctx.owner.transform.localPosition`, change `p.y = 2` and write `ctx.owner.transform.localPosition = p`. Mutating a temporary vector alone leaves the object unchanged.

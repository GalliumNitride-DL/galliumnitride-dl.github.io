# Vector3

A Vector3 contains `x`, `y` and `z`. Operations produce new values. A property read returns a copy. Assign the entire vector to commit a change.

| Expression | Result | Behavior |
| --- | --- | --- |
| `Vector3(x, y, z)` | `Vector3` | New vector with fields `x`, `y` and `z`. Supports `a + b`, `a - b`, `-a`, `a * n`, `n * a` and `a / n` for vectors a and b and scalar n. Avoid division by zero. |
| `v.magnitude` | `number` | Length of a Vector3. |
| `v.normalized` | `Vector3` | Unit direction. Tiny vectors produce a zero vector. |
| `Vector3.lerp(a, b, t)` | `Vector3` | Interpolate between two vectors. Clamps t to 0–1. |
| `Vector3.dot(a, b)` | `number` | Scalar dot product. For unit vectors it is the cosine of their angle. |
| `Vector3.cross(a, b)` | `Vector3` | Vector perpendicular to both inputs. Reversing input order reverses the direction. |

Arguments for vector, color, rotation and interpolation helpers must be finite. Components must lie within ±1,000,000.

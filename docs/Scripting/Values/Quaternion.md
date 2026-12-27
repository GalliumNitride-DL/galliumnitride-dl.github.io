# Quaternion

A rotation contains `x`, `y`, `z` and `w`. Euler input uses degrees. Store the whole result when assigning a transform rotation.

| Expression | Result | Behavior |
| --- | --- | --- |
| `Quaternion.euler(angles)` | `Quaternion` | Convert a Vector3 of Euler **degrees** into a rotation with fields `x`, `y`, `z` and `w`. |
| `Quaternion.slerp(a, b, t)` | `Quaternion` | Spherical interpolation of two rotations. Clamps t to 0–1. Rotation arguments are normalized and near-zero quaternions are rejected. |

Arguments for vector, color, rotation and interpolation helpers must be finite. Components must lie within ±1,000,000.

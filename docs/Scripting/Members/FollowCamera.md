# Follow Camera

**Kind** — `camera`

The camera follows a Line. Its transform rotation controls the viewing angle. Position and scale are read-only.

`obj` is the [object handle](Common.md). `R` means read-only. `RW` permits assignment in a writable callback.

## Type-specific members

| Member | Type | Behavior |
| --- | --- | --- |
| `obj.camera.fov` | `number RW` | Perspective vertical field of view, 1–179 degrees. Both camera types. |
| `obj.camera.distance` | `number RW` | Follow Camera. Distance behind the pivot along the camera's view axis. |
| `obj.camera.followDistance` | `number RW` | Alias of `distance`. Both names address one value. |
| `obj.camera.pivotOffset` | `Vector3 RW` | Follow Camera. World offset added to the followed point. |
| `obj.camera.smoothTime` | `number RW` | Follow Camera. Nonnegative follow smoothing time in seconds. |

## Transform

| Member | Type | Behavior |
| --- | --- | --- |
| `obj.transform.localPosition` | `Vector3 R` | Position relative to the parent. |
| `obj.transform.localEulerAngles` | `Vector3 RW` | Orientation relative to the parent, in Euler degrees. |
| `obj.transform.localRotation` | `Quaternion RW` | Same orientation as local Euler angles, represented as a quaternion. |
| `obj.transform.localScale` | `Vector3 R` | Scale relative to the parent. |
| `obj.transform.worldPosition` | `Vector3 R` | Absolute position in world units. |
| `obj.transform.worldRotation` | `Quaternion RW` | Absolute orientation as a quaternion. |

## Handle

| Member | Type | Behavior |
| --- | --- | --- |
| `obj.id` | `string R` | Stable object ID. Use for identity comparisons. |
| `obj.kind` | `string R` | Lowercase type ID. |
| `obj.name` | `string R` | Display name, which can repeat. |
| `obj.parent` | `Object? R` | Parent in the authored hierarchy. A root has no parent. |
| `obj.isAlive` | `bool R` | True for a valid handle in this run. Check `obj.line.dead` for a Line's gameplay status. |
| `obj.enabled` | `bool RW` | Local activation flag. Hiding an object leaves enabled script attachments and animation tracks running. |
| `obj.activeInHierarchy` | `bool R` | Effective active state, including ancestors. |

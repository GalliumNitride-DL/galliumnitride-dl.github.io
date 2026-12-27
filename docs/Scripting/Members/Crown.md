# Crown

**Kind** — `crown`

A collected Crown stays collected when used as a destination. [Checkpoint events](../Callbacks/OnCheckpointPick.md) supply timing and Line details.

`obj` is the [object handle](Common.md). `R` means read-only. `RW` permits assignment in a writable callback.

## Type-specific members

| Member | Type | Behavior |
| --- | --- | --- |
| `obj.collected` | `bool? R` | Whether this pickup has been collected. Available on pickup components. |

## Transform

| Member | Type | Behavior |
| --- | --- | --- |
| `obj.transform.localPosition` | `Vector3 RW` | Position relative to the parent. |
| `obj.transform.localEulerAngles` | `Vector3 RW` | Orientation relative to the parent, in Euler degrees. |
| `obj.transform.localRotation` | `Quaternion RW` | Same orientation as local Euler angles, represented as a quaternion. |
| `obj.transform.localScale` | `Vector3 RW` | Scale relative to the parent. |
| `obj.transform.worldPosition` | `Vector3 RW` | Absolute position in world units. |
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

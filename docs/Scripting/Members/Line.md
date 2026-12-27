# Line

**Kind** — `line`

Position writes teleport a running Line and require `ctx.player.canAct`. The run controls facing and scale. The next turn direction uses local Euler angles.

`obj` is the [object handle](Common.md). `R` means read-only. `RW` permits assignment in a writable callback.

## Type-specific members

| Member | Type | Behavior |
| --- | --- | --- |
| `obj.line.speed` | `number RW` | 0–10,000 world units per level second. Changing speed maintains the motion anchor. |
| `obj.line.controllable` | `bool RW` | Enables input turns. Grounding and run state still apply. |
| `obj.line.nextWay` | `Vector3 RW` | Local Euler degrees used for the next successful turn. The turn swaps this with the previous local heading. |
| `obj.line.grounded` | `bool R` | Result of the latest ground probe. |
| `obj.line.dead` | `bool R` | Whether the Line has died. A nonfatal death can leave the run active. |

## Transform

| Member | Type | Behavior |
| --- | --- | --- |
| `obj.transform.localPosition` | `Vector3 RW` | Position relative to the parent. |
| `obj.transform.localEulerAngles` | `Vector3 R` | Orientation relative to the parent, in Euler degrees. |
| `obj.transform.localRotation` | `Quaternion R` | Same orientation as local Euler angles, represented as a quaternion. |
| `obj.transform.localScale` | `Vector3 R` | Scale relative to the parent. |
| `obj.transform.worldPosition` | `Vector3 RW` | Absolute position in world units. |
| `obj.transform.worldRotation` | `Quaternion R` | Absolute orientation as a quaternion. |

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

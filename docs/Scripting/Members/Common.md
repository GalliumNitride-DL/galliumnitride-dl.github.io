# Common members

An object handle identifies one object for the current run. `obj` denotes that handle. `R` means read-only. `RW` permits assignment in a [writable callback](../Lifecycle.md). A trailing `?` means the value can be `nil`.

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

## Transform

| Member | Type | Behavior |
| --- | --- | --- |
| `obj.transform.localPosition` | `Vector3 RW` | Parent-space position. A running Line teleports. Follow Camera position is read-only. |
| `obj.transform.localEulerAngles` | `Vector3 RW` | Local Euler angles in degrees. Line facing is read-only. |
| `obj.transform.localRotation` | `Quaternion RW` | Same orientation as local Euler angles, as a quaternion. Read-only on Lines. |
| `obj.transform.localScale` | `Vector3 RW` | Local scale. Read-only on Lines and Follow Cameras. |
| `obj.transform.worldPosition` | `Vector3 RW` | Absolute world position. A running Line teleports. Follow Camera position is read-only. |
| `obj.transform.worldRotation` | `Quaternion RW` | Absolute orientation. Read-only on Lines. |

Individual pages below reflect the Line and Follow Camera restrictions. A missing component returns `nil`. A missing field within an existing component can raise an error.

## Object types

| Inspector | Kind ID |
| --- | --- |
| [Empty](Empty.md) | `group` |
| [Mesh](Mesh.md) | `mesh` |
| [Sprite](Sprite.md) | `sprite` |
| [Text](Text.md) | `text` |
| [Light](Light.md) | `light` |
| [Water](Water.md) | `water` |
| [Particle System](ParticleSystem.md) | `particles` |
| [Particle Force Field](ParticleForceField.md) | `particlefield` |
| [Line](Line.md) | `line` |
| [Trigger](Trigger.md) | `trigger` |
| [Crown](Crown.md) | `crown` |
| [Crown Icon](CrownIcon.md) | `crownicon` |
| [Diamond](Diamond.md) | `diamond` |
| [Follow Camera](FollowCamera.md) | `camera` |
| [Keyframe Camera](KeyframeCamera.md) | `keyframecamera` |

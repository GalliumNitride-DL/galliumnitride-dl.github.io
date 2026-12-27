# Object and component members

[Lua API](README.md) / [Creator guide](../README.md)

Use `ctx.owner`, a reference such as `ctx.props.runner` or `ctx.scene:find(id)`. In the tables, replace `obj` with that handle. `R` means read-only, `RW` allows writes during [writable callbacks](Lifecycle.md), and `?` allows `nil`. Unavailable components return `nil`. Accessing an unavailable field on an existing component can raise an error.

Only the five component groups below are exposed. An animation path or Inspector caption alone does not create a Lua member. Numbers passed as floats and vector components must be finite and within ±1,000,000 unless a narrower range is given. Out-of-range scalar writes raise errors. Assign a complete vector, rotation or color after editing its components.

## Object handle

| Member | Type | Behavior |
|---|---|---|
| `obj.id` | `string R` | Stable object ID. Use for identity comparisons. |
| `obj.kind` | `string R` | Lowercase type ID. See the list below. |
| `obj.name` | `string R` | Display name, which can repeat. |
| `obj.parent` | `Object? R` | Parent in the authored hierarchy. A root has no parent. |
| `obj.isAlive` | `bool R` | True for a valid handle in this run. Check `obj.line.dead` for a Line's gameplay status. |
| `obj.enabled` | `bool RW` | Local activation flag. Hiding an object leaves enabled script attachments and animation tracks running. |
| `obj.activeInHierarchy` | `bool R` | Effective active state, including ancestors. |
| `obj.collected` | `bool? R` | Whether this pickup has been collected. Available on pickup components. |
| `obj.consumed` | `bool? R` | Whether a Trigger has been consumed. Repeatable triggers can fire again. |

The type IDs are `group`, `mesh`, `sprite`, `text`, `light`, `water`, `particlefield`, `particles`, `line`, `trigger`, `crown`, `crownicon`, `diamond`, `camera` (Follow Camera) and `keyframecamera` (Keyframe Camera).

## Transform

Use local coordinates for edits relative to a parent. For world writes, keep the parent transform invertible. Avoid writing the same pose in two coordinate systems in one callback. The runtime can stage local and world fields separately.

| Member | Type | Behavior |
|---|---|---|
| `obj.transform.localPosition` | `Vector3 RW` | Parent-space position. A running Line teleports. Follow Camera position is read-only. |
| `obj.transform.localEulerAngles` | `Vector3 RW` | Local Euler angles in degrees. Line facing is read-only. |
| `obj.transform.localRotation` | `Quaternion RW` | Same orientation as local Euler angles, as a quaternion. Read-only on Lines. |
| `obj.transform.localScale` | `Vector3 RW` | Local scale. Read-only on Lines and Follow Cameras. |
| `obj.transform.worldPosition` | `Vector3 RW` | Absolute world position. A running Line teleports. Follow Camera position is read-only. |
| `obj.transform.worldRotation` | `Quaternion RW` | Absolute orientation. Read-only on Lines. |

Line position writes require `ctx.player.canAct`. Use [teleport](Commands.md) to queue the move instead of applying it at callback commit. Keyframe Cameras have full transform access.

## Line

| Member | Type | Behavior |
|---|---|---|
| `obj.line.speed` | `number RW` | 0–10,000 world units per level second. Changing speed maintains the motion anchor. |
| `obj.line.controllable` | `bool RW` | Enables input turns. Grounding and run state still apply. |
| `obj.line.nextWay` | `Vector3 RW` | Local Euler degrees used for the next successful turn. The turn swaps this with the previous local heading. |
| `obj.line.grounded` | `bool R` | Result of the latest ground probe. |
| `obj.line.dead` | `bool R` | Whether the Line has died. A nonfatal death can leave the run active. |

## Camera

Check `obj.kind == "camera"` before reading follow settings. A Keyframe Camera exposes only `fov` in this group.

| Member | Type | Behavior |
|---|---|---|
| `obj.camera.fov` | `number RW` | Perspective vertical field of view, 1–179 degrees. Both camera types. |
| `obj.camera.distance` | `number RW` | Follow Camera. Distance behind the pivot along the camera's view axis. |
| `obj.camera.followDistance` | `number RW` | Alias of `distance`. Both names address one value. |
| `obj.camera.pivotOffset` | `Vector3 RW` | Follow Camera. World offset added to the followed point. |
| `obj.camera.smoothTime` | `number RW` | Follow Camera. Nonnegative follow smoothing time in seconds. |

## Light

| Member | Type | Behavior |
|---|---|---|
| `obj.light.color` | `Color RW` | Light color. Components clamp to 0–1. Increase intensity for a brighter light. |
| `obj.light.intensity` | `number RW` | Nonnegative brightness multiplier. |
| `obj.light.range` | `number RW` | Point and spot lights. At least 0.01 world units. |
| `obj.light.spotAngle` | `number RW` | Spotlight only. Cone angle in degrees, 1–179. |
| `obj.light.shadows` | `bool RW` | Enables shadow casting where supported. |
| `obj.light.shadowStrength` | `number RW` | Shadow strength, 0–1. |

## Particle System

These values affect the current emitter. A multiplier or shape setting can be valid but have no visible effect until its module or a compatible shape is in use. Use `ctx.actions:emit(obj, count)` to queue a burst. A Particle Force Field is a different object kind.

| Member | Type | Behavior |
|---|---|---|
| `obj.particles.emissionRate` | `number RW` | 0–2,000. Multiplies the time emission profile. |
| `obj.particles.distanceMultiplier` | `number RW` | 0–100. Multiplies distance-based emission. |
| `obj.particles.startColor` | `Color RW` | Birth tint for new particles. RGBA clamps to 0–1. |
| `obj.particles.sizeMultiplier` | `number RW` | 0–100. Scales the birth size of new particles. |
| `obj.particles.speedMultiplier` | `number RW` | 0–100. Scales the birth speed of new particles. |
| `obj.particles.radius` | `number RW` | 0–500. Radius of shapes that use one. |
| `obj.particles.angle` | `number RW` | 0–90 degrees. Cone angle. |
| `obj.particles.velocity` | `Vector3 RW` | Linear velocity offset in the configured velocity space, or simulation space by default. |
| `obj.particles.orbital` | `Vector3 RW` | Orbital velocity offset around each axis. |
| `obj.particles.radial` | `number RW` | −500 to 500. Radial velocity offset. |
| `obj.particles.gravity` | `Vector3 RW` | World-space acceleration added to particle forces. |
| `obj.particles.forceMultiplier` | `number RW` | −100 to 100. Scales force curves separately from gravity. |
| `obj.particles.drag` | `number RW` | 0–100. Drag added to the velocity limit profile. |
| `obj.particles.noiseStrength` | `number RW` | 0–100. Strength multiplier for enabled noise curves. |
| `obj.particles.noiseFrequency` | `number RW` | 0–50. Frequency used by the Noise module. |
| `obj.particles.fieldStrength` | `number RW` | −10 to 10. Multiplies the influence of external force fields. |

## When an animation writes the same field

A successful callback commits edits to the live run. Later callbacks can read them. Within one callback, reading back the same field sees the staged value. Derived fields such as `activeInHierarchy` and other coordinate spaces can still reflect the previous pose.

The next animation sample wins again on channels it writes, including a held end value. A script write to a free channel survives unrelated animation and can reappear when a track releases that channel. Use a fixed baseline for a pulse. Repeatedly adding to an unanimated field accumulates over time.

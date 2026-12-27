# Particle System

**Kind** — `particles`

Some values affect only newly emitted particles or require the corresponding module. Use [emit](../Commands/Actions.md) to queue a burst.

`obj` is the [object handle](Common.md). `R` means read-only. `RW` permits assignment in a writable callback.

## Type-specific members

| Member | Type | Behavior |
| --- | --- | --- |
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

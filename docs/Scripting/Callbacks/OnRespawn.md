# OnRespawn

`OnRespawn(ctx, e)`

Once after a successful `Retry` or `Jump` and before the first waiting frame. Adjust private history here.

**Recipients** — All enabled attachments with this callback.

## Arguments

`ctx` is the [current attachment context](../Context.md).

| Argument | Type | Meaning |
| --- | --- | --- |
| `e.time` | `number` | Event timestamp in level seconds. Delivery can occur later. |
| `e.sequence` | `int` | Cursor ordering events, including events with equal timestamps. |
| `e.attempt` | `int` | Current attempt, starting at 1. Increments on a successful restore. |
| `e.crown` | `Crown` | The [Crown](../Members/Crown.md) whose checkpoint this event describes. |
| `e.reason` | `string` | `Retry` after death or `Jump` to a collected Crown in Playtest. |
| `e.previousTime` | `number` | Level time immediately before the restore. |
| `e.pickupTime` | `number` | Level time at collection, in seconds. |
| `e.targetTime` | `number` | Requested level time, equal to the pickup time for automatic timing. |
| `e.resumeTime` | `number` | Level time after restore. Use together with `e.cutSequence` to trim private history. |
| `e.cutSequence` | `int` | Last surviving event cursor at the destination. |
| `e.manualLineData` | `bool` | The destination uses manually configured Line data. |
| `e.usedFallback` | `bool` | The editor used the pickup sample while the fixed sample was unavailable. |

## Permissions

World and writable property changes are allowed. Gameplay actions return `false`. Drawing is unavailable.

[Which state survives a restore?](../Checkpoints.md)

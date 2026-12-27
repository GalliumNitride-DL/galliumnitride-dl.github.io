# OnCheckpointPick

`OnCheckpointPick(ctx, e)`

A Line collects a Crown. `count` is the resulting number of Crowns. A fixed destination may still be pending.

**Recipients** — All enabled attachments with this callback.

## Arguments

`ctx` is the [current attachment context](../Context.md). A trailing `?` means the value can be `nil`.

| Argument | Type | Meaning |
| --- | --- | --- |
| `e.time` | `number` | Event timestamp in level seconds. Delivery can occur later. |
| `e.sequence` | `int` | Cursor ordering events, including events with equal timestamps. |
| `e.attempt` | `int` | Current attempt, starting at 1. Increments on a successful restore. |
| `e.crown` | `Crown` | The [Crown](../Members/Crown.md) whose checkpoint this event describes. |
| `e.line` | `Line` | Participating [Line](../Members/Line.md). A script broadcast can omit it. |
| `e.count` | `int` | Resulting number of collected items of this type. |
| `e.pickupTime` | `number` | Level time at collection, in seconds. |
| `e.targetTime` | `number` | Requested level time, equal to the pickup time for automatic timing. |
| `e.resumeTime` | `number?` | Actual usable destination in level seconds. A pending sample may have no destination yet. |
| `e.pending` | `bool` | The fixed sample is still outstanding. A temporary fallback can be usable. |
| `e.usedFallback` | `bool` | The editor used the pickup sample while the fixed sample was unavailable. |
| `e.manualLineData` | `bool` | The destination uses manually configured Line data. |

## Permissions

World and writable property changes are allowed. Actions queue while `ctx.player.canAct` is true and otherwise return `false`. Drawing is unavailable.

[Pending destinations and fallbacks](../Checkpoints.md)

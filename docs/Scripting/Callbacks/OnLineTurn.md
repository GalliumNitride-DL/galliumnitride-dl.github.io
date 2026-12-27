# OnLineTurn

`OnLineTurn(ctx, e)`

Successful turn. Origin is `Player`, `Trigger` or `Script`. Only player turns have a request ID. `buffered` marks a delayed turn. Both rotations are world Euler degrees. The *next* heading is local Euler degrees.

**Recipients** — Scene scripts and scripts on the affected Line.

## Arguments

`ctx` is the [current attachment context](../Context.md). A trailing `?` means the value can be `nil`.

| Argument | Type | Meaning |
| --- | --- | --- |
| `e.time` | `number` | Event timestamp in level seconds. Delivery can occur later. |
| `e.sequence` | `int` | Cursor ordering events, including events with equal timestamps. |
| `e.attempt` | `int` | Current attempt, starting at 1. Increments on a successful restore. |
| `e.line` | `Line` | Participating [Line](../Members/Line.md). A script broadcast can omit it. |
| `e.origin` | `string` | `Player`, `Trigger` or `Script`. |
| `e.requestId` | `int?` | ID shared by the accepted input and any resulting player turns. Absent for non-player turns. |
| `e.buffered` | `bool` | Whether the accepted turn waited in a buffer. |
| `e.previousRotation` | `Vector3` | Orientation before turning, in world Euler degrees. |
| `e.rotation` | `Vector3` | Orientation after turning, in world Euler degrees. |
| `e.nextWay` | `Vector3` | Heading for the next turn, in local Euler degrees. |

## Permissions

World and writable property changes are allowed. Actions queue while `ctx.player.canAct` is true and otherwise return `false`. Drawing is unavailable.

[Move an object on each successful turn](../../Scripting.md)

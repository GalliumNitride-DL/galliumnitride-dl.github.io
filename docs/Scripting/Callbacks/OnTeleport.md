# OnTeleport

`OnTeleport(ctx, e)`

Positions before and after a teleport in world space. A teleport refreshes the ground baseline without a landing event.

**Recipients** — Scene scripts and scripts on the affected Line.

## Arguments

`ctx` is the [current attachment context](../Context.md).

| Argument | Type | Meaning |
| --- | --- | --- |
| `e.time` | `number` | Event timestamp in level seconds. Delivery can occur later. |
| `e.sequence` | `int` | Cursor ordering events, including events with equal timestamps. |
| `e.attempt` | `int` | Current attempt, starting at 1. Increments on a successful restore. |
| `e.line` | `Line` | Participating [Line](../Members/Line.md). A script broadcast can omit it. |
| `e.previousPosition` | `Vector3` | World position before the teleport. |
| `e.position` | `Vector3` | Line position in world units at the event. |

## Permissions

World and writable property changes are allowed. Actions queue while `ctx.player.canAct` is true and otherwise return `false`. Drawing is unavailable.

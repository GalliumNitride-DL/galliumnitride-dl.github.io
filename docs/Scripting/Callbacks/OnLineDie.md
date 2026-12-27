# OnLineDie

`OnLineDie(ctx, e)`

Cause is `Obstacle`, `Water`, `Air` or `Custom`. `fatal` says whether this death ends the run. Other Lines may survive a nonfatal death.

**Recipients** — Scene scripts and scripts on the affected Line.

## Arguments

`ctx` is the [current attachment context](../Context.md).

| Argument | Type | Meaning |
| --- | --- | --- |
| `e.time` | `number` | Event timestamp in level seconds. Delivery can occur later. |
| `e.sequence` | `int` | Cursor ordering events, including events with equal timestamps. |
| `e.attempt` | `int` | Current attempt, starting at 1. Increments on a successful restore. |
| `e.line` | `Line` | Participating [Line](../Members/Line.md). A script broadcast can omit it. |
| `e.cause` | `string` | Reason for death or failure, if applicable. |
| `e.fatal` | `bool` | Whether the death ends the run. |

## Permissions

World and writable property changes are allowed. Actions queue while `ctx.player.canAct` is true and otherwise return `false`. Drawing is unavailable.

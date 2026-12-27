# OnTrigger

`OnTrigger(ctx, e)`

Once per accepted `Enter`, `Turn` or `Exit` activation, even with an empty native action list. Native actions have already run by the callback.

**Recipients** — Scene scripts and scripts on either participating object.

## Arguments

`ctx` is the [current attachment context](../Context.md).

| Argument | Type | Meaning |
| --- | --- | --- |
| `e.time` | `number` | Event timestamp in level seconds. Delivery can occur later. |
| `e.sequence` | `int` | Cursor ordering events, including events with equal timestamps. |
| `e.attempt` | `int` | Current attempt, starting at 1. Increments on a successful restore. |
| `e.trigger` | `Trigger` | The [Trigger](../Members/Trigger.md) that activated. |
| `e.line` | `Line` | Participating [Line](../Members/Line.md). A script broadcast can omit it. |
| `e.activation` | `string` | Accepted activation mode. One of `Enter`, `Turn` or `Exit`. |

## Permissions

World and writable property changes are allowed. Actions queue while `ctx.player.canAct` is true and otherwise return `false`. Drawing is unavailable.

# OnPlayerAction

`OnPlayerAction(ctx, e)`

One accepted `Start`, `Continue` or `Turn` input. The origin is `Player`. A turn request can affect several Lines or none.

**Recipients** — All enabled attachments with this callback.

## Arguments

`ctx` is the [current attachment context](../Context.md).

| Argument | Type | Meaning |
| --- | --- | --- |
| `e.time` | `number` | Event timestamp in level seconds. Delivery can occur later. |
| `e.sequence` | `int` | Cursor ordering events, including events with equal timestamps. |
| `e.attempt` | `int` | Current attempt, starting at 1. Increments on a successful restore. |
| `e.action` | `string` | Accepted input. One of `Start`, `Continue` or `Turn`. |
| `e.requestId` | `int` | ID shared by the accepted input and any resulting player turns. Absent for non-player turns. |
| `e.origin` | `string` | Always `Player`. |

## Permissions

World and writable property changes are allowed. Actions queue while `ctx.player.canAct` is true and otherwise return `false`. Drawing is unavailable.

[Compare a request and an actual turn](../Order.md)

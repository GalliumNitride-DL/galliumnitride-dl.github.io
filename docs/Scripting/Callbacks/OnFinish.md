# OnFinish

`OnFinish(ctx, e)`

First terminal result, `Failed` or `Completed`. The cause may be absent. A playtest may subsequently return to a Crown.

**Recipients** — All enabled attachments with this callback.

## Arguments

`ctx` is the [current attachment context](../Context.md). A trailing `?` means the value can be `nil`.

| Argument | Type | Meaning |
| --- | --- | --- |
| `e.time` | `number` | Event timestamp in level seconds. Delivery can occur later. |
| `e.sequence` | `int` | Cursor ordering events, including events with equal timestamps. |
| `e.attempt` | `int` | Current attempt, starting at 1. Increments on a successful restore. |
| `e.result` | `string` | Terminal state. Either `Completed` or `Failed`. |
| `e.cause` | `string?` | Reason for death or failure, if applicable. |

## Permissions

World and property writes and gameplay actions raise an error. Drawing is unavailable.

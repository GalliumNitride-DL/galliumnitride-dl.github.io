# OnUnload

`OnUnload(ctx, e)`

Best-effort cleanup on exit or before restarting. Its sequence is zero. A halted VM may skip cleanup.

**Recipients** — All enabled attachments with this callback.

## Arguments

`ctx` is the [current attachment context](../Context.md).

| Argument | Type | Meaning |
| --- | --- | --- |
| `e.time` | `number` | Event timestamp in level seconds. Delivery can occur later. |
| `e.sequence` | `int` | Always zero for this cleanup event. |
| `e.attempt` | `int` | Current attempt, starting at 1. Increments on a successful restore. |

## Permissions

World and property writes and gameplay actions raise an error. Drawing is unavailable.

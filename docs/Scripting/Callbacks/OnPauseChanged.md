# OnPauseChanged

`OnPauseChanged(ctx, e)`

Effective clock pause or resume. Start, audio hold and waiting for Continue are separate states.

**Recipients** — All enabled attachments with this callback.

## Arguments

`ctx` is the [current attachment context](../Context.md).

| Argument | Type | Meaning |
| --- | --- | --- |
| `e.time` | `number` | Event timestamp in level seconds. Delivery can occur later. |
| `e.sequence` | `int` | Cursor ordering events, including events with equal timestamps. |
| `e.attempt` | `int` | Current attempt, starting at 1. Increments on a successful restore. |
| `e.paused` | `bool` | True on entering pause, false on resuming. |

## Permissions

World and property writes and gameplay actions raise an error. Drawing is unavailable.

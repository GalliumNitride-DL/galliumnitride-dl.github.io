# OnGameStart

`OnGameStart(ctx, e)`

Follows the Start input and initial animation sample, before initial pickup checks. Earlier events do not replay when starting from Preview.

**Recipients** — All enabled attachments with this callback.

## Arguments

`ctx` is the [current attachment context](../Context.md).

| Argument | Type | Meaning |
| --- | --- | --- |
| `e.time` | `number` | Event timestamp in level seconds. Delivery can occur later. |
| `e.sequence` | `int` | Cursor ordering events, including events with equal timestamps. |
| `e.attempt` | `int` | Current attempt, starting at 1. Increments on a successful restore. |

## Permissions

World and writable property changes are allowed. Actions queue for the next advancing step. Drawing is unavailable.

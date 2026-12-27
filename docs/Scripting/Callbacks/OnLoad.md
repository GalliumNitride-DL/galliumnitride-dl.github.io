# OnLoad

`OnLoad(ctx, e)`

Handles and attachment properties are ready. Local Playtest sets `playtest` to true. Runs before the first tap, including on restart.

**Recipients** — All enabled attachments with this callback.

## Arguments

`ctx` is the [current attachment context](../Context.md).

| Argument | Type | Meaning |
| --- | --- | --- |
| `e.time` | `number` | Event timestamp in level seconds. Delivery can occur later. |
| `e.sequence` | `int` | Cursor ordering events, including events with equal timestamps. |
| `e.attempt` | `int` | Current attempt, starting at 1. Increments on a successful restore. |
| `e.playtest` | `bool` | True for an editor playtest. |

## Permissions

World and writable property changes are allowed. Gameplay actions return `false`. Drawing is unavailable.

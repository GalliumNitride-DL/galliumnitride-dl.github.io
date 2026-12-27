# OnBroadcast

`OnBroadcast(ctx, e)`

A Trigger sends its object ID and handle. A script sends its attachment ID, normally with `sender == nil`. A script may omit the Line.

**Recipients** — Only attachments with a matching Broadcast Input, in either scope.

## Arguments

`ctx` is the [current attachment context](../Context.md). A trailing `?` means the value can be `nil`.

| Argument | Type | Meaning |
| --- | --- | --- |
| `e.time` | `number` | Event timestamp in level seconds. Delivery can occur later. |
| `e.sequence` | `int` | Cursor ordering events, including events with equal timestamps. |
| `e.attempt` | `int` | Current attempt, starting at 1. Increments on a successful restore. |
| `e.channel` | `string` | Exact channel name shared by the sender and the matching Broadcast Input. |
| `e.line` | `Line?` | Participating [Line](../Members/Line.md). A script broadcast can omit it. |
| `e.senderId` | `string` | Trigger object ID or sending script attachment ID. |
| `e.sender` | `Trigger?` | Sending Trigger handle, normally `nil` for a script. |

## Permissions

World and writable property changes are allowed. Actions queue while `ctx.player.canAct` is true and otherwise return `false`. Drawing is unavailable.

[Sending a broadcast](../Commands/Actions.md)

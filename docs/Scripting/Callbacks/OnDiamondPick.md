# OnDiamondPick

`OnDiamondPick(ctx, e)`

`count` is the resulting number of Diamonds.

**Recipients** — Scene scripts and scripts on the Diamond or the collecting Line.

## Arguments

`ctx` is the [current attachment context](../Context.md).

| Argument | Type | Meaning |
| --- | --- | --- |
| `e.time` | `number` | Event timestamp in level seconds. Delivery can occur later. |
| `e.sequence` | `int` | Cursor ordering events, including events with equal timestamps. |
| `e.attempt` | `int` | Current attempt, starting at 1. Increments on a successful restore. |
| `e.diamond` | `Diamond` | The [Diamond](../Members/Diamond.md) just collected. |
| `e.line` | `Line` | Participating [Line](../Members/Line.md). A script broadcast can omit it. |
| `e.count` | `int` | Resulting number of collected items of this type. |

## Permissions

World and writable property changes are allowed. Actions queue while `ctx.player.canAct` is true and otherwise return `false`. Drawing is unavailable.

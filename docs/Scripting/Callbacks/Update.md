# Update

`Update(ctx, dt)`

Once per advancing simulation step while actions are accepted. Use positive level seconds, already speed-scaled. No updates during a pause, wait or restore.

**Recipients** — All enabled attachments with this callback.

## Arguments

`ctx` is the [current attachment context](../Context.md).

| Argument | Type | Meaning |
| --- | --- | --- |
| `dt` | `number` | Positive number of level seconds since the last advancing step, including playback speed. |

## Permissions

World and writable property changes are allowed. Actions queue while `ctx.player.canAct` is true and otherwise return `false`. Drawing is unavailable.

[Budgeting work](../Performance.md)

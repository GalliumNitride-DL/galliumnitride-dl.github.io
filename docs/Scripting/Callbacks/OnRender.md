# OnRender

`OnRender(ctx, frame)`

After resolving edits, including initialization and restore. Draw using the composed image's width divided by height and current phase. Cached drawings can be shown again without another call.

**Recipients** — Scene scripts and attachments whose owners are active in the hierarchy.

## Arguments

`ctx` is the [current attachment context](../Context.md).

| Argument | Type | Meaning |
| --- | --- | --- |
| `frame.aspect` | `number` | Width divided by height for the final camera image. |
| `frame.state` | `string` | Current scene state. See [Level and scene](../Context/Level.md). |

## Permissions

World and property writes and gameplay actions raise an error. This is the only callback with access to [drawing](../Commands/Draw.md).

[Draw the current Diamond count](../Examples.md)

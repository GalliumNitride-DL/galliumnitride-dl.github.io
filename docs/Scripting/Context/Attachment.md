# Attachment and time

Read `ctx` inside the current attachment’s callback. The owner can be absent, and drawing is available only during [OnRender](../Callbacks/OnRender.md). Use [script properties](Properties.md) to supply references, settings or broadcast channels per attachment.

| Member | Type | Behavior |
| --- | --- | --- |
| `ctx.time` | `number` | Current level seconds. While waiting to start this is the chosen start time. It can move backward on restore. |
| `ctx.attempt` | `int` | Starts at 1. Increments on a successful Crown restore. Restart resets it to 1. |
| `ctx.bindingId` | `string` | Stable ID of this attachment. Use it to identify a script broadcast sender. |
| `ctx.owner` | `Object?` | Object or Trigger that hosts this attachment. Scene scripts receive `nil`. |
| `ctx.props` | `Properties` | Values of this attachment, addressed by key. Unknown keys raise an error. |
| `ctx.actions` | `Actions` | Gameplay command queue. |
| `ctx.draw` | `Drawing?` | Available only in `OnRender`. |
| `ctx.log(value)` | `nil` | Log a finite number, string, Boolean or `nil` with attempt and time. Messages commit on successful return. |

Entries on `ctx` are read-only. `?` marks a result that may be `nil`. See [Objects and Members](../Objects.md) for writes through a returned handle.

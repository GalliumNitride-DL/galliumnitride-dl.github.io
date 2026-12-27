# Context

Use [Attachment and time](Context/Attachment.md) to identify who is running. Check [Level and scene](Context/Level.md) for state queries, [Player input](Context/Player.md) for recent actions or [Script properties](Context/Properties.md) for your own fields.

DLFC calls your functions with `ctx`. Read current values inside the callback. Use `ctx.log(value)` with a period, and `ctx.scene:find(id)`, `ctx.actions:…` and `ctx.draw:…` with a colon. The colon supplies the receiver as the first argument.

## Context members

All context entries are read-only. A returned object can expose writable members. A trailing `?` means the value may be `nil`.

| Member | Type or result | Use |
|---|---|---|
| `ctx.time` | `number` | Current level seconds. While waiting to start this is the chosen start time. It can move backward on restore. |
| `ctx.attempt` | `int` | Starts at 1. Increments on a successful Crown restore. Restart resets it to 1. |
| `ctx.bindingId` | `string` | Stable ID of this attachment. Use it to identify a script broadcast sender. |
| `ctx.owner` | `Object?` | Object or Trigger that hosts this attachment. Scene scripts receive `nil`. |
| `ctx.props` | `Properties` | Values of this attachment, addressed by key. Unknown keys raise an error. |
| `ctx.level.name` | `string` | Level name. |
| `ctx.level.duration` | `number` | Music length in seconds, or 0 without a known duration. |
| `ctx.level.startTime` | `number` | Run origin in level seconds, including Preview offset. Restoring a Crown keeps this origin. |
| `ctx.scene:find(id)` | `Object?` | Look up an object by stable string ID, up to 256 UTF-16 units. Missing IDs return `nil`. For reusable scripts prefer a declared reference over a hard-coded ID. |
| `ctx.scene.state` | `string` | One of `WaitingStart`, `WaitingContinue`, `WaitingAudio`, `Running`, `Paused`, `Failed`, `Completed`. |
| `ctx.scene.primaryCamera` | `Object?` | Current primary camera, if available. |
| `ctx.scene.crown` | `Crown?` | Active checkpoint, if available. |
| `ctx.scene.crowns` | `int` | Current Crown count, including any rewind. |
| `ctx.scene.diamonds` | `int` | Current Diamond count, including any rewind. |
| `ctx.player.canAct` | `bool` | True while the run and clock are advancing outside loading, audio and continue waits. Individual Lines have their own turn restrictions. |
| `ctx.player.action` | `string?` | Most recent dispatched `Start`, `Turn` or `Continue` input. Initially `nil`. This value persists between frames. |
| `ctx.player.requestId` | `int?` | Most recent player input ID, initially `nil`. Compare with `e.requestId` in `OnLineTurn`. |
| `ctx.actions` | `Actions` | Gameplay command queue. See [accepted phases](Lifecycle.md). |
| `ctx.draw` | `Drawing?` | Available only in `OnRender`. See [drawing](Commands.md). |
| `ctx.log(value)` | `nil` | Log a finite number, string, Boolean or `nil` with attempt and time. Messages commit on successful return. See [limits](Limits.md). |

## Declaring a field

Add a property in the Script sidebar. The label appears in the Inspector. The key is a unique, case-sensitive identifier using ASCII letters, digits and underscores. A digit cannot come first. Lua keywords are reserved. **Copy Accessor** gives an expression such as `ctx.props.runner`. Renaming a key requires updating the script.

Each attachment uses its override or inherits the asset default. Successful assignments affect this instance until restart. A reference stays wired to the same object, but the object itself can be edited. Assign whole vectors and colors after editing a copy.

| Property type ID | Lua value and access | Rules |
|---|---|---|
| `Number` | `number RW` | Finite number. |
| `Integer` | `int RW` | Whole number from −2,147,483,648 to 2,147,483,647. |
| `Boolean` | `bool RW` | Use `true` or `false`. Numbers are rejected. |
| `Text` | `string RW` | Up to 4,096 UTF-16 units. A required field needs nonblank text at startup. |
| `Vector3` | `Vector3 RW` | Three numeric components. Read a copy and assign it back. |
| `Color` | `Color RW` | Authored RGB, initially opaque. Use 0–1 channels for normal color. |
| `HDRColor` | `Color RW` | Authored RGB, initially opaque. Supports bright values above 1. The destination may clamp them. |
| `Object` | `Object? R` | Any existing object. Empty optional references give `nil`. |
| `Line` | `Line? R` | A Line handle. Empty optional references give `nil`. |
| `Broadcast` | `string R` | Broadcast Output. Declare the channel on this attachment before sending. |
| `BroadcastInput` | `string R` | Broadcast Input. Subscribes this instance to matching `OnBroadcast` events. |

A required reference must be assigned. A nonempty reference must resolve even if optional. Channel names are case-sensitive and limited to 256 UTF-16 units. Empty or whitespace-only channels do not connect. A required channel must be nonblank. The broadcast rename command updates declared fields only.

[Object members](Objects.md) / [Value constructors](Helpers.md) / [Attachment workflow](Attachments.md)

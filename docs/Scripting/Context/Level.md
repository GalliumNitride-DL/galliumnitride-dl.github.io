# Level and scene

The level describes the project and where the run started. The scene describes the current simulation. The run’s starting time stays fixed across a restore even when the current clock moves backward.

| Member | Type | Behavior |
| --- | --- | --- |
| `ctx.level.name` | `string` | Level name. |
| `ctx.level.duration` | `number` | Music length in seconds, or 0 without a known duration. |
| `ctx.level.startTime` | `number` | Run origin in level seconds, including Preview offset. Restoring a Crown keeps this origin. |
| `ctx.scene:find(id)` | `Object?` | Look up an object by stable string ID, up to 256 UTF-16 units. Missing IDs return `nil`. For reusable scripts prefer a declared reference over a hard-coded ID. |
| `ctx.scene.state` | `string` | One of `WaitingStart`, `WaitingContinue`, `WaitingAudio`, `Running`, `Paused`, `Failed`, `Completed`. |
| `ctx.scene.primaryCamera` | `Object?` | Current primary camera, if available. |
| `ctx.scene.crown` | `Crown?` | Active checkpoint, if available. |
| `ctx.scene.crowns` | `int` | Current Crown count, including any rewind. |
| `ctx.scene.diamonds` | `int` | Current Diamond count, including any rewind. |

Entries on `ctx` are read-only. `?` marks a result that may be `nil`. See [Objects and Members](../Objects.md) for writes through a returned handle.

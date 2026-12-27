# Player input

The latest dispatched input can persist for several frames. Use [OnPlayerAction](../Callbacks/OnPlayerAction.md) for a single accepted input and [OnLineTurn](../Callbacks/OnLineTurn.md) for a successful change of direction.

| Member | Type | Behavior |
| --- | --- | --- |
| `ctx.player.canAct` | `bool` | True while the run and clock are advancing outside loading, audio and continue waits. Individual Lines have their own turn restrictions. |
| `ctx.player.action` | `string?` | Most recent dispatched `Start`, `Turn` or `Continue` input. Initially `nil`. This value persists between frames. |
| `ctx.player.requestId` | `int?` | Most recent player input ID, initially `nil`. Compare with `e.requestId` in `OnLineTurn`. |

Entries on `ctx` are read-only. `?` marks a result that may be `nil`. See [Objects and Members](../Objects.md) for writes through a returned handle.

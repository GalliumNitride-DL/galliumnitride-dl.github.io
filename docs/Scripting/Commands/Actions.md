# Context actions

A method on `ctx.actions` accepts a request for the gameplay queue. Use a colon for method calls. Pass handles for Line and Particle System arguments. A trailing `?` marks an optional argument.

## Methods

| Signature | Result | Arguments and effect |
| --- | --- | --- |
| `ctx.actions:broadcast(channel, line?)` | `bool` | Pass an exact Broadcast Output string declared on this attachment, up to 256 UTF-16 units. Include a Line handle or omit it. Matching inputs receive `OnBroadcast` and matching tracks start from the send time. |
| `ctx.actions:requestTurn(line)` | `bool` | Request a normal turn on a Line. The Line must be alive, grounded, controllable and unfrozen to turn immediately. A live, unfrozen Line can buffer the request for up to 0.08 level seconds. Verify success in `OnLineTurn` with origin `Script`. |
| `ctx.actions:jump(line, velocity)` | `bool` | Add a number from −10,000 to 10,000 to the Line's world Y velocity in units per second. A positive value pushes up. A dead or frozen Line ignores the impulse. |
| `ctx.actions:teleport(line, position)` | `bool` | Move a live Line to a `Vector3` absolute world position and reset its movement anchor. Read the before and after positions in `OnTeleport`. |
| `ctx.actions:emit(emitter, count)` | `bool` | Queue a burst of 1–256 particles, integer only, on a Particle System object. The emitter and simulation budgets can limit the visible count. |
| `ctx.actions:complete()` | `bool` | Finish with `Completed`. The first terminal result wins and clears remaining queued work. |
| `ctx.actions:fail()` | `bool` | Finish with `Failed` and cause `Custom`. This is an explicit failure. Ordinary Retry is disabled. Editor playtest still permits jumping to an available Crown. |

## Queue behavior

`true` means the request can join the queue when the callback returns successfully. An expired turn window or a dead Line can still prevent its effect. `false` leaves the queue unchanged.

The queue drains once per advancing step in call order. Requests from the later batch of events wait until the next advancing step. A terminal result clears remaining requests.

## Permissions

`OnLoad`, `OnRestart` and `OnRespawn` return `false` for every action. `OnGameStart` and `OnContinue` can queue actions before advancement. Other writable callbacks require `ctx.player.canAct`.

In a read-only callback an action raises an error. Invalid arguments or an undeclared channel raise errors when an action can be queued. A fault discards the requests from that callback. See [Callbacks](../Lifecycle.md) and [Limits](../Limits.md).

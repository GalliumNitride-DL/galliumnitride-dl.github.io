# Gameplay actions and HUD drawing

[Lua API](README.md) / [Creator guide](../README.md)

Use a colon for every method on this page. `?` marks an optional trailing argument. A Line, Trigger or emitter argument is an **object handle**, such as `ctx.props.runner` or `e.line`. A component such as `e.line.line`, a name or a string ID is invalid.

## Actions

| Signature | Result | Arguments and effect |
|---|---|---|
| `ctx.actions:broadcast(channel, line?)` | `bool` | Pass an exact Broadcast Output string declared on this attachment, up to 256 UTF-16 units. Include a Line handle or omit it. Matching inputs receive `OnBroadcast` and matching tracks start from the send time. |
| `ctx.actions:requestTurn(line)` | `bool` | Request a normal turn on a Line. The Line must be alive, grounded, controllable and unfrozen to turn immediately. A live, unfrozen Line can buffer the request for up to 0.08 level seconds. Verify success in `OnLineTurn` with origin `Script`. |
| `ctx.actions:jump(line, velocity)` | `bool` | Add a number from −10,000 to 10,000 to the Line's world Y velocity in units per second. A positive value pushes up. A dead or frozen Line ignores the impulse. |
| `ctx.actions:teleport(line, position)` | `bool` | Move a live Line to a `Vector3` absolute world position and reset its movement anchor. Read the before and after positions in `OnTeleport`. |
| `ctx.actions:emit(emitter, count)` | `bool` | Queue a burst of 1–256 particles, integer only, on a Particle System object. The emitter and simulation budgets can limit the visible count. |
| `ctx.actions:complete()` | `bool` | Finish with `Completed`. The first terminal result wins and clears remaining queued work. |
| `ctx.actions:fail()` | `bool` | Finish with `Failed` and cause `Custom`. This is an explicit failure. Ordinary Retry is disabled. Editor playtest still permits jumping to an available Crown. |

### Accepted, rejected or invalid?

- `true` accepts a request into this callback's queue. A successful callback commits it. A game condition at execution time can still prevent its effect. The runtime flushes actions once per advancing step, in order.
- `false` means nothing was queued. This includes `OnLoad`, `OnRestart`, `OnRespawn` and calls outside accepted gameplay in other writable callbacks. `OnGameStart` and `OnContinue` can queue for the next advancing step.
- An attempt from a read-only callback raises an error. So do invalid handles, missing channel declarations or out-of-range arguments when a command can be queued. A fault discards this callback's queued actions. See [failure handling](Limits.md).

For a Trigger that opens a bridge, declare a Broadcast Output with key `open` and value `Bridge.Open`. Inside `OnTrigger`, call `ctx.actions:broadcast(ctx.props.open, e.line)`. A receiving script needs its own **Broadcast Input** pointing to `Bridge.Open`. An animation track can listen directly.

## HUD drawing

Only `OnRender(ctx, frame)` exposes `ctx.draw`. Coordinates run from `(0, 0)` at the upper left to `(1, 1)` at the lower right of the composed image. Coordinates and sizes in image fractions must each lie in 0–1. The overlay clips at the edges, preserves drawing order, and ignores input. Use `frame.aspect` to correct for the image proportions. For example, choose height `0.1` and width `0.1 / frame.aspect`.

| Signature | Result | Arguments and effect |
|---|---|---|
| `ctx.draw:rect(x, y, width, height, color?)` | `bool` | Fill a rectangle from its upper left. Width and height are fractions of the image. A zero dimension draws nothing. |
| `ctx.draw:line(x1, y1, x2, y2, color?, thickness?)` | `bool` | Draw between two endpoints. Thickness is 1–16 UI units, default 2. |
| `ctx.draw:text(x, y, text, color?, size?)` | `bool` | Plain string up to 256 UTF-16 units, anchored at the upper left. Font size is 8–64 UI units, default 16. Rich text is off. |

Color is a [Color value](Helpers.md) or hex string such as `"#39DFF4"` or `"#39DFF480"`. Omit it or pass `nil` for white. Drawing returns `true` on success. The overlay shares a budget of 64 commands per frame across all attachments. Redrawing a cached image need not run Lua again. Keep simulation state outside the rendering callback. [Try a HUD counter](Examples.md).

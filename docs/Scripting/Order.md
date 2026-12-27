# Order of execution

The game records an event when it happens and delivers it to interested scripts during a simulation step. A tap, a successful turn and a scripted response can each happen at different points in that step.

## Trace a turn

Attach this **Scene Script** in **Level Settings → Scripts**. It runs without custom properties. For a clear trace, use one Line on a flat floor.

```lua
return {
    OnPlayerAction = function(ctx, e)
        ctx.log(e.action)
    end,
    OnGameStart = function(ctx, e)
        ctx.log("Running")
    end,
    OnLineTurn = function(ctx, e)
        ctx.log("Turned by " .. e.origin)
    end,
}
```

Start the run, then tap once on the ground. Check **Diagnostics**. Expect `Start`, `Running`, `Turn` and `Turned by Player` in that order. A turn from a Trigger can produce `Turned by Trigger` on its own. An input request can also expire without turning the Line.

## Which script goes first?

At startup each attachment runs its top-level code to return its callback table. DLFC calls [OnLoad](Callbacks/OnLoad.md) before the first tap. An explicit restart creates fresh instances and delivers all load calls before [OnRestart](Callbacks/OnRestart.md).

For each event, eligible Scene attachments run first. Object attachments follow in Hierarchy order, parents before children. On the same owner, drag the grip next to an attachment to change the order. An enabled script can keep running when its owner is hidden. [OnRender](Callbacks/OnRender.md) skips hidden owners.

## An advancing step

![One simulation step proceeds from gameplay to callbacks, Update, queued actions, pickups and rendering. Later actions wait for the following step.](/media/lua/order.svg)

*The action queue runs once. An action requested by a late pickup callback waits for the next advancing step.*

1. Gameplay advances and animation supplies values. DLFC delivers waiting events and calls `Update` if the simulation is advancing.
2. Successful callbacks commit their edits. DLFC applies the resulting poses and processes queued actions in order.
3. The game checks pickups, delivers the resulting events and applies any further edits. A script can queue a reply without entering another callback recursively.
4. `OnRender` prepares the overlay. Displaying that cached overlay again does not imply an extra simulation step.

Use `e.time` for the event's timestamp and `ctx.time` for the current clock. Use `e.sequence` to distinguish events at the same time. See [Callbacks](Lifecycle.md) for exact delivery conditions.

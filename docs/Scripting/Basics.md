# Context, actions and callbacks

A **callback** is a function the game calls when something happens. The script tells DLFC which functions to use by returning a table of names. A callback receives a **context** called `ctx`. It provides access to the level and the attachment. Most callbacks also receive an event called `e` that describes what just happened.

## Jump after a turn

Use a **Scene Script** in **Level Settings → Scripts**. Test on a wide, flat section of Ground with one controllable Line. This script needs no custom properties.

```lua
return {
    OnLineTurn = function(ctx, e)
        ctx.actions:jump(e.line, 3)
    end,
}
```

![OnLineTurn receives ctx and e, then uses the action queue and the event's Line handle to request a jump.](/media/lua/anatomy.svg)

*The callback supplies the timing. The event identifies the Line. The context gives access to the command queue.*

Start the run and turn once on the ground. The Line should hop after it changes direction. Increase `3` to `6` to add more upward speed. Wait until the Line lands to try another turn.

## Read the call

- `OnLineTurn` is case-sensitive. A tap that doesn't result in a turn leaves this callback idle.
- `e.line` is the Line that actually turned. With several Lines, each successful turn generates its own event.
- `ctx.actions:jump` queues a request. DLFC handles that request once the callback returns successfully and the queue runs. The colon supplies the action receiver.

Use `ctx.log(value)` with a period to print a value to Diagnostics. Use a colon for [actions](Commands/Actions.md), [drawing](Commands/Draw.md) and `ctx.scene:find`. For the few callbacks with a different second argument, see [Update](Callbacks/Update.md) and [OnRender](Callbacks/OnRender.md).

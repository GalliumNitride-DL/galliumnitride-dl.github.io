# Performance and limitations

Do work when the event you need arrives. A turn counter only needs to change on a successful turn. Keeping one number also bounds its storage even in a long playtest.

## Count turns with one number

Attach this **Scene Script** in **Level Settings → Scripts**. It needs no custom properties.

```lua
local turns = 0
return {
    OnLineTurn = function(ctx, e)
        turns = turns + 1
    end,
    OnRender = function(ctx, frame)
        ctx.draw:text(0.04, 0.06, "Turns " .. tostring(turns))
    end,
}
```

Turn twice and check the upper left of the camera image. The count should be **2**. The number belongs to this attachment. It survives a return to a Crown and resets when you restart. To count just one surviving route, see the [bounded turn history](Examples.md#count-successful-turns-across-retries).

## Spend work where it matters

- Use a callback for a discrete event. Reserve [Update](Callbacks/Update.md) for behavior that needs every advancing step.
- Read repeated values into locals within a callback. Reading from the host or calling a helper consumes a shared budget.
- Limit the length of a list before appending. Long strings and nested tables can exhaust memory even if individual calls finish.
- Keep simulation changes out of [OnRender](Callbacks/OnRender.md). The overlay can be redrawn or reused independently of movement.

## Find the bottleneck

Check **Diagnostics** for the callback and source line. An individual script can exceed its instruction allowance, or many individually small scripts can run out of shared work in the same step. Disable attachments in groups to narrow down the cause. Review the [exact budgets and fault behavior](Limits.md) before raising any loop bound.

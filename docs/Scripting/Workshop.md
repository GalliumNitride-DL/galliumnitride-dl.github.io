# Three scripts with different jobs

Try one script at a time in a level with a Line, a floor and a camera. Use **Assets → + → Create → Script** and replace the new asset's source with one complete block. Attach it as indicated, validate, review the code and start a local playtest. Each script works without custom properties.

## Pulse a Light

Choose **Object Script**. Select a Light and attach the script in **Inspector → Scripts → + Add Script**. Aim the light at a nearby surface and start the run.

```lua
local elapsed = 0
return {
    Update = function(ctx, dt)
        elapsed = elapsed + dt
        ctx.owner.light.intensity = 1 + 0.25 * math.sin(elapsed * 4)
    end,
    OnRespawn = function(ctx, e)
        elapsed = e.resumeTime - ctx.level.startTime
    end,
}
```

Brightness oscillates between 0.75 and 1.25. `dt` counts the level seconds that elapsed in one step. A return to a Crown rebuilds elapsed time relative to the run's start, including a start from Preview. For a wave locked to the song instead, read `ctx.time` directly.

## Draw a Diamond counter

Choose **Scene Script** and attach it in **Level Settings → Scripts**. Pick up a Diamond and watch the upper left of the camera image.

```lua
return {
    OnRender = function(ctx, frame)
        ctx.draw:rect(0.03, 0.04, 0.22, 0.06, "#142736")
        ctx.draw:line(0.03, 0.10, 0.25, 0.10, "#4ADCF4", 2)
        ctx.draw:text(0.04, 0.05, "Diamonds " .. ctx.scene.diamonds, "#FFFFFF", 16)
    end,
}
```

The rectangle goes down first. The line marks its lower edge and the text sits on top. The counter reads the current collection on each redraw, so returning to an earlier Crown automatically shows the corresponding count. See [Drawing on the camera image](Commands/Draw.md) for the coordinate system.

## Keep just the turns before a Crown

Choose **Scene Script** and attach it in **Level Settings → Scripts**. For this short exercise, use a level with a few turns and a Crown.

```lua
local turns = {}
return {
    OnLineTurn = function(ctx, e)
        turns[#turns + 1] = { time = e.time, sequence = e.sequence }
    end,
    OnRespawn = function(ctx, e)
        local kept = {}
        for _, turn in ipairs(turns) do
            if turn.time <= e.resumeTime and turn.sequence <= e.cutSequence then
                kept[#kept + 1] = turn
            end
        end
        turns = kept
    end,
}
```

This script stores a list instead of drawing anything. After returning to a Crown, it keeps each turn only if both its time and its event sequence survive. Two events can share the same time. See the [bounded version with a visible counter](Examples.md#count-successful-turns-across-retries) before using this on a longer route.

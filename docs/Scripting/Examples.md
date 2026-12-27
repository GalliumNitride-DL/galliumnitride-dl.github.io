# Three scripts to try

[Lua API](README.md) / [Creator guide](../README.md)

These are complete **Scene** scripts. Each runs on its own without custom properties. Create a blank Scene script in **Assets**, replace its source with one block, and attach it in **Level Settings → Scripts**. **Validate** checks syntax. Review the source before approving a local Playtest. Scrubbing Preview does not run Lua.

## Check the load sequence

```lua
return {
    OnLoad = function(ctx, e)
        ctx.log("Ready " .. tostring(ctx.attempt))
    end,
    OnRestart = function(ctx, e)
        ctx.log("Fresh script instance")
    end,
}
```

Open Diagnostics. The first load prints `Ready 1` before the initial tap. Restart prints `Ready 1` again followed by `Fresh script instance`. Jumping to a Crown does neither. If you need to restore an effect there, use `OnRespawn`.

## Display the current Diamond count

```lua
return {
    OnRender = function(ctx, frame)
        ctx.draw:text(0.04, 0.06, "Diamonds " .. tostring(ctx.scene.diamonds),
                      "#F2FAFF", 18)
    end,
}
```

Check the upper left of Camera Preview. A fresh run starts at `Diamonds 0`. Pick up a Diamond, then return to a Crown from before that pickup. The count follows the restored collection automatically because the HUD reads live state.

## Count successful turns across retries

```lua
local turns = {}

return {
    OnLineTurn = function(ctx, e)
        if #turns < 32 then
            turns[#turns + 1] = { time = e.time, sequence = e.sequence }
        end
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
    OnRender = function(ctx, frame)
        ctx.draw:text(0.04, 0.12, "Turns " .. tostring(#turns))
    end,
}
```

Start at `Turns 0`. With one Line, turn twice before an **On Pickup** Crown and once after. Jump back to see `Turns 2`. Continue leaves the count unchanged. This counts successful turns from all Lines and origins, capped at 32 to bound the cost of restoring the history. For a single player-controlled Line, guard the append with `e.origin == "Player"` and a comparison against an assigned Line ID.

Try the built-in **Open Bridge** example for a [Trigger and Broadcast Output](../Scripting.md), or compare [what survives a retry](Checkpoints.md).

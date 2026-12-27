# DLFC 0.5 Lua patterns

## Pick a target and state policy

- A Scene asset attaches once under **Level Settings → Scripts**. Filter events by a declared Line reference when multiple Lines exist. Object and Trigger scripts attach in **Inspector → Scripts** on compatible owners. Editing an asset affects every attachment. Changing an attachment's override affects that instance.
- The built-in Turn Meter uses a Scene script. Open Bridge uses a Trigger, a Line reference, a visit threshold and a Broadcast Output. Enable repeatable activation to count more than one entry. Native actions run before the Lua Trigger callback.
- A hidden owner can still run simulation callbacks. Its rendering is skipped. Disabled attachments never start.
- Use `OnLineTurn` for successful turns. `OnPlayerAction` also includes Start and Continue. One input may turn multiple Lines. Filter on `e.origin` and `e.line.id` when that distinction matters.
- Use `ctx.time` for absolute motion and `Update(ctx, dt)` for advancing time. Preview scrubbing does not execute Lua. A playtest from Preview can start at a nonzero time without replaying earlier events.

## Decide what survives

A Crown restore keeps private Lua state, property values and random progression. Gameplay rewinds Lines, collections, trigger consumption and active animation starts. Ordinary unanimated writes can survive. Pending commands are discarded. Restored animation tracks reclaim their channels. Explicit Restart creates fresh instances.

For a lifetime counter do nothing on restore. For a combo set it to zero. For a rewindable turn history use the pattern below in a **Scene** script. It counts up to 32 turns across all Lines. The cap is intentional.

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

Test with one Line and an On Pickup Crown. Turn twice before pickup and once after. Jump back and expect 2, then Continue and expect 2. Restart and expect 0. For fixed destinations, compare against `resumeTime` even when it differs from pickup time. Events on either side of the checkpoint may share a timestamp.

## Diagnose a failed run

1. Check enabled attachments, target, declared fields and overrides. Use `level_checks` for wiring. **Validate** checks syntax. Neither executes the script. Inspect only trusted code in a locally approved playtest.
2. If an event never fires, check recipients, owner, input channel and Trigger consumption. If an assignment disappears, look for a track that writes the same channel at the next sample. Read, modify and assign the entire Vector3 or Color.
3. An accepted action queues work and returns `true`. A subsequent gameplay condition can still prevent it. Calls during load, restart or respawn return `false`. World writes and actions in pause, finish, unload and render callbacks can fault. Only `OnRender` can draw.
4. A callback fault discards its staged edits and disables that instance. Inspect the first diagnostic before later failures. The runtime stops after four callback faults or shared budget exhaustion. `run_events` exposes up to 20 recent messages during playtest. Prompt for a fresh local review after changing source or attachment settings.

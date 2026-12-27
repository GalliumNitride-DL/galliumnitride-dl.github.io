-- The Scene attachment counts turns and listens for the relay channel.
-- Keep each event's position in the run so the counters can rewind.
local turns = {}
local pulses = {}

local function remember(list, e)
    list[#list + 1] = { time = e.time, sequence = e.sequence }
end

local function rewind(list, e)
    local kept = {}
    for _, entry in ipairs(list) do
        if entry.time <= e.resumeTime and entry.sequence <= e.cutSequence then
            kept[#kept + 1] = entry
        end
    end
    return kept
end

return {
    OnLineTurn = function(ctx, e)
        if e.line.id == ctx.props.runner.id then remember(turns, e) end
    end,

    OnBroadcast = function(ctx, e)
        if e.channel ~= ctx.props.pulse then return end
        remember(pulses, e)
        if #pulses == ctx.props.threshold then
            ctx.actions:broadcast(ctx.props.lift, e.line)
            ctx.log("Lift requested")
        end
    end,

    OnRespawn = function(ctx, e)
        turns = rewind(turns, e)
        pulses = rewind(pulses, e)
        ctx.log("Restored " .. #pulses .. " pulses")
    end,

    OnRender = function(ctx, frame)
        local draw = ctx.draw
        draw:rect(0.03, 0.13, 0.29, 0.097, "#0C203A")
        draw:line(0.03, 0.13, 0.03, 0.227, "#5AF3E0", 3)
        draw:text(0.044, 0.14, "Pulses " .. #pulses .. "     Turns " .. #turns, "#E7FBFF", 14)
        for i = 1, 3 do
            local tint = i <= #pulses and "#5AF3E0" or "#324E66"
            draw:rect(0.044 + (i - 1) * 0.09, 0.201, 0.082, 0.009, tint)
        end
    end,
}

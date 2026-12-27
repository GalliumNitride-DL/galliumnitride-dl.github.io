-- A point light pulsing in level time stays in phase across retries.
local function glow(ctx)
    local phase = ctx.time * 2 * math.pi * ctx.props.hz
    ctx.owner.light.intensity = 2.5 + 2 * math.sin(phase)
end

return {
    OnLoad = glow,
    Update = glow,
    OnRespawn = glow,
}

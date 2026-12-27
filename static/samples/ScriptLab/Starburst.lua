-- Each Diamond points at its own stationary Particle System.
return {
    OnDiamondPick = function(ctx, e)
        ctx.actions:emit(ctx.props.sparkles, ctx.props.count)
        ctx.log("Diamond " .. e.count)
    end,
}

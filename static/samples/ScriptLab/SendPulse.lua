-- Attach a copy to each relay Trigger. All three send to the same channel.
return {
    OnTrigger = function(ctx, e)
        if e.line.id ~= ctx.props.runner.id then return end
        ctx.actions:broadcast(ctx.props.pulse, e.line)
        ctx.log(ctx.owner.name)
    end,
}

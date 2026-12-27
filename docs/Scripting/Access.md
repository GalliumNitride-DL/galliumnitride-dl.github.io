# Accessing and modifying members

A **handle** identifies an object in the current run. An Object script receives its own handle as `ctx.owner`. Scene scripts can get a handle through a declared Object property or an event. An object’s name can repeat. Use its ID for comparisons.

## Raise a Mesh

Create an **Object Script**. Select a decorative Mesh with no Position animation. Attach the script in **Inspector → Scripts** and start a playtest.

```lua
return {
    OnGameStart = function(ctx, e)
        local pose = ctx.owner.transform
        local p = pose.localPosition
        p.y = p.y + 2
        pose.localPosition = p
    end,
}
```

On the first tap, the Mesh moves two units along its parent's Y axis. If you omit the last assignment, only the local copy changes. Vectors and colors need the same read, edit and assign sequence.

## Choose the coordinate system

![A parent at world X 4 and a child at world X 6 are two units apart.](/media/lua/position.svg)

*With zero parent rotation and unit scale, the child has a local X of 2 and a world X of 6.*

Use `localPosition` to move relative to a parent. Use `worldPosition` for a fixed location in the level. A rotated or scaled parent changes how local units map to the world. Keep the parent transform invertible when assigning a world pose.

## Check that a member is available

Find the object's type in [Objects and Members](Objects.md). A Mesh has no `light` component, so `obj.light` returns `nil`. A directional Light has a light component but no usable `range` field. Reading that field can raise an error. A property visible in the Inspector may have no scripting equivalent.

A successful callback commits its changes for later callbacks. Reading a field you just assigned returns the staged value, while derived values such as another coordinate space can still show the old pose. An active animation can overwrite that field at the next sample. Use a free channel for a lasting change.

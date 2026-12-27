# Light

The **Sun** in a new level is a Light object. You can edit it in the Hierarchy just like a light you add yourself. **Create → Light** adds a Point light by default.

## Type

| Type | Where the light comes from | Which Transform fields matter |
|---|---|---|
| **Directional** | Parallel rays across the level, like sunlight. | **Rotation** determines the direction. Moving the object leaves the illumination unchanged. |
| **Point** | A single point that shines in all directions, like a bulb. | **Position** determines the center. Rotation has no effect on a sphere of light. |
| **Spot** | A cone of light, like a flashlight. | **Position** sets the tip. **Rotation** aims the local forward axis down the center of the cone. |

Only a Directional light can act as the [Sun Source](lighting.md) for the level. A light’s name has no bearing on that choice.

## Light settings

| Field | What it controls |
|---|---|
| **Color** | Color of the light falling on the scene. White leaves the surface colors untinted. |
| **Intensity** | Brightness multiplier. The default is 1. At 0 the light contributes nothing. Negative values render as 0. |
| **Range** | Point and Spot only. Distance in level units at which the light fades out. Defaults to 10, with a rendering minimum of 0.01. Use this to change the reach of a lamp independently of its brightness. |
| **Spot Angle** | Spot only. Full opening angle of the cone, in degrees. Defaults to 30°. The renderer limits it to 1° through 179°. |
| **Shadows** | Requests hard shadows from this light. The surface blocking the light must also cast shadows. |
| **Shadow Strength** | How much direct light a shadow blocks, from 0 (no visible shadow) to 1 (full strength). Has an effect only when Shadows is on. |

When you change **Type**, the Inspector hides any fields that no longer apply. It keeps their values for when you switch back.

> A full-strength shadow can still look quite bright. Other lights and [ambient lighting](lighting.md) can illuminate the shaded area. If a particular object casts no shadow at all, check its [material’s rendering mode](materials.md).

You can [animate](properties.md) the appearance of a light, including its shadow settings. The light type stays fixed.

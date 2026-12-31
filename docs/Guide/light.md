# Light

When you create a level, there’s already a Light in the Hierarchy called **Sun**. Try moving it. You’ll find that no matter where you put it, the level looks exactly the same. Rotate it and you’ll see the lighting change.

This is because the Sun is a **Directional** light. A light you add with **Create → Light** is a **Point** light by default.

## Type

| Type | Where the light comes from | Which Transform fields matter |
|---|---|---|
| **Directional** | Parallel rays across the level, like sunlight. | **Rotation** determines the direction. Moving the object leaves the illumination unchanged. |
| **Point** | A single point that shines in all directions, like a bulb. | **Position** determines the center. Rotation has no effect on a sphere of light. |
| **Spot** | A cone of light, like a flashlight. | **Position** sets the tip. **Rotation** aims the local forward axis down the center of the cone. |

<!-- Screenshot
ID: light-type-comparison
Subject: Directional, Point and Spot lights
Show: Three views of the same cube and floor with one light enabled. Include the light’s position, direction and the area it illuminates in each view.
-->

> Only a Directional light can serve as the [Sun Source](lighting.md) for the level. Calling a light “Sun” doesn’t assign it to that field.

## Light settings

**Intensity** controls the brightness of a light. **Range** controls how far a Point or Spot light reaches. If you want a lamp to light a larger part of the road, you can increase its Range without changing its Intensity.

| Field | What it controls |
|---|---|
| **Color** | Color of the light falling on the scene. White leaves the surface colors untinted. |
| **Intensity** | Brightness multiplier. The default is 1. At 0 the light contributes nothing. Negative values render as 0. |
| **Range** | Point and Spot only. Distance in level units at which the light fades out. Defaults to 10, with a rendering minimum of 0.01. |
| **Spot Angle** | Spot only. Full opening angle of the cone, in degrees. Defaults to 30°. The renderer limits it to 1° through 179°. |
| **Shadows** | Requests hard shadows from this light. The surface blocking the light must also cast shadows. |
| **Shadow Strength** | How much direct light a shadow blocks, from 0 (no visible shadow) to 1 (full strength). Has an effect only when Shadows is on. |

When you change **Type**, the Inspector hides any fields that no longer apply. It keeps their values for when you switch back.

> A full-strength shadow can still look quite bright. Other lights and [ambient lighting](lighting.md) can illuminate the shaded area. If a particular object casts no shadow at all, check its [material’s rendering mode](materials.md).

You can [animate](properties.md) the appearance of a light, including its shadow settings. The light type stays fixed.

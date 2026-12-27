# Light

A new level includes a directional light named **Sun** in the Hierarchy. Select it to adjust the direction of sunlight. To add a lamp, choose **Create → Light** and change **Type**.

| Type | Placement | Useful controls |
|---|---|---|
| Directional | Rotation directs light across the whole scene. Moving the object does not change the lighting. | Color, Intensity, Shadows |
| Point | Position the light near the object it should illuminate. | Color, Intensity, Range |
| Spot | Position the light above a target and rotate its cone toward it. | Range and Spot Angle control the extent of the cone. |

## Light a finish gate

Create a Spot light above the gate. Point its local forward axis down with X rotation `90`. Set **Range** greater than the distance from the lamp to the floor. Increase **Spot Angle** until both halves of the gate are lit. Check the result in **Camera Preview**.

Turn on **Shadows** and adjust **Shadow Strength**. If a wall casts no shadow, check its material. Blended materials skip shadow casting. If the whole scene is dim, check [ambient lighting](lighting.md) before adding more lights.

For a flash, add a [Game Start track](animation.md) to the light. Animate Intensity up and back down with consecutive nodes. A Broadcast track can start the same flash when the Line reaches a Trigger.

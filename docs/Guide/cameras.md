# Cameras

Use **Camera Preview** to judge the final picture. The camera you move in the editor Viewport is independent of both level camera types.

## Follow Camera

Select a **Follow Line** or leave **None (first line)** to use the first Line. Without a Line the camera uses its authored position. While following, its position comes from the Line and the following settings.

![The Follow Camera Inspector with Follow Line, Distance and Pivot Offset](/media/first-light/camera-settings.png)

*Follow Line sets the target. Distance controls how far the camera sits behind it.*

| Control | Effect |
|---|---|
| Rotation | Turns the view around the point being followed |
| Distance | Moves the camera back along its viewing direction |
| Pivot Offset | Moves the point the camera aims at, in world axes |
| Smooth Time | Seconds of follow smoothing. Set zero for an immediate response, or increase it to soften the turn. |

To show more of the route ahead, offset the pivot toward that route. Try **Camera Preview** with [recorded waypoints](line.md) before adjusting smoothing. Rotation, Distance, Pivot Offset, Smooth Time and Field Of View can each use a property node. Use [Camera Follow](triggers.md) to detach and reattach the view during play.

![Follow Camera selected in First Light with a Transform Rotation node](/media/first-light/orbit.png)

*First Light animates the orbit toward (35, −20, 0) over 12 seconds. The Follow Camera keeps tracking the Line throughout the move.*

## Keyframe Camera

Use a Keyframe Camera for a stationary view or an independent camera path. Its transform follows its parent like a Mesh. It can key position, rotation, scale and lens settings such as Field Of View.

Try [recording a camera move](keyframes.md#move-the-camera-independently). To switch shots, animate **Enabled** on the upper camera. Both types support [Camera Shake](animation.md#special-nodes).

## Compose several views

Higher **Depth** draws later. If depths match, the later camera in hierarchy order draws later. Choose **Clear Mode** on that camera to decide what survives from earlier views.

| Clear Mode | Starting image |
|---|---|
| Skybox | The level’s sky |
| Solid Color | The camera’s **Background** color |
| Depth | Keep the earlier picture and reset depth for new geometry |
| Nothing | Keep the earlier picture and depth |

A full sky or color clear can hide the camera underneath. Disable the top camera temporarily to see which view it replaced. [Screen filters](post-processing.md#read-depth-and-normals-in-a-screen-filter) that use depth or normals need a compatible camera composition.

## Adjust the lens

**Field Of View** is the vertical angle in degrees. A smaller value narrows the shot. **Near Clip** and **Far Clip** set the closest and farthest visible distances. Change the editor camera's [far clip](editor.md#see-farther-in-the-viewport) separately.

# Cameras

The camera you move around in the **Viewport** is the editor camera. A level has its own cameras. **Camera Preview** shows their combined view, which is what the player sees in Playtest.

Choose **Create → Follow Camera** if the view should travel with a Line, or **Create → Keyframe Camera** if you want to control its position yourself. Both have the same lens and rendering settings. Use **Enabled** to switch a camera on or off.

## Camera settings {#adjust-the-lens}

| Inspector field | What it controls |
|---|---|
| **Depth** | The order in which cameras draw. Lower values draw first. Defaults to 0. See [Compose several views](#compose-several-views). |
| **Follow Line** | Follow Camera only. Select the Line to follow. **None (first line)** uses the first Line in the level. |
| **Field Of View** | Vertical viewing angle, in degrees. A smaller angle narrows the view and magnifies the subject without moving the camera. Defaults to 60° and renders between 1° and 179°. |
| **Near Clip** | Closest visible distance in front of the camera, in world units. Defaults to 0.1. Values below 0.01 render as 0.01. |
| **Far Clip** | Farthest visible distance. Defaults to 1000. The renderer keeps it at least 0.01 units beyond Near Clip. The [Viewport’s far clip](editor.md#see-farther-in-the-viewport) is a separate preference. |
| **Clear Mode** | Which parts of the previous camera’s picture survive when this camera draws. Defaults to Skybox. |
| **Background** | Color to fill the frame with before drawing the scene. Appears only when Clear Mode is **Solid Color**. |

## Follow Camera

The Line supplies a point to follow. **Transform → Rotation** determines the direction we look in. The camera moves back from the followed point along that direction, so changing Rotation also moves the camera around the Line.

![The Follow Camera Inspector with Follow Line, Distance and Pivot Offset](/media/first-light/camera-settings.png)

*Choose a specific Follow Line if the level has several Lines and you want to keep the view on one of them.*

| Field | What it controls |
|---|---|
| **Distance** | How far behind the point the camera sits, in world units. Defaults to 10. Increasing it backs the camera away and changes perspective. |
| **Pivot Offset** | Offset to add to the followed point in world X, Y, Z units. Defaults to `(0, 0, 0)`. The offset stays in the same world direction when the Line turns. |
| **Smooth Time** | How long the followed point takes to catch up with the Line, in seconds. Defaults to 0.3. Use 0 to follow immediately. Larger values make the camera trail the Line more noticeably. |

While the camera follows a Line, adjusting its original **Position** won’t change the follow distance. With no Line in the level, Playtest uses the camera’s authored pose. A [Camera Follow action](triggers.md#action-reference) can also freeze the followed point during a run and release it later.

Use individual [animation nodes](properties.md) to change Rotation, Field Of View, Distance, Pivot Offset or Smooth Time. A Follow Camera doesn’t accept a Keyframe node.

![Follow Camera selected with a Transform Rotation node](/media/first-light/orbit.png)

*Here the camera rotates toward (35, −20, 0) over 12 seconds. It keeps tracking the Line throughout the move.*

## Keyframe Camera

This camera uses the Position and Rotation of its own [Transform](transforms.md), including movement inherited from a parent. You can leave it where it is for a stationary shot. It needs no Line or animation to work.

A [Keyframe node](keyframes.md#move-the-camera-independently) can control Position, Rotation, Scale and Field Of View. Scale changes the Transform and affects children. To zoom in, reduce Field Of View. Both camera types also support [Camera Shake](animation.md#special-nodes).

## Compose several views

Every active camera covers the whole frame. For equal **Depth** values, the camera later in Hierarchy order draws later. A camera with a larger Depth can replace the picture beneath it or draw on top of it.

| Clear Mode | What the camera starts with |
|---|---|
| **Skybox** | Clear the previous picture and depth, then use the level’s sky as the background. |
| **Solid Color** | Clear the previous picture and depth, then use **Background** for the empty areas. |
| **Depth** | Keep the earlier picture but start a fresh depth buffer. Earlier objects won’t block geometry from this camera. |
| **Nothing** | Keep both the picture and depth. Geometry already drawn can hide parts of the new view. |

The **depth buffer** stores the distance to visible surfaces at each pixel. If the first camera uses Depth or Nothing, it starts against black. The next full clear replaces everything drawn before it. Check [screen filter limits](post-processing.md#read-depth-and-normals-in-a-screen-filter) when a filter needs depth or normals from several cameras.

# Cameras

The **Viewport** shows the view from the editor camera. Moving this camera around has no effect on what the player sees.

The level can have several cameras of its own. You can see their combined view in **Camera Preview**, both when editing and during a Playtest.

- A **Follow Camera** moves with a Line. Its Rotation determines the angle from which you see the Line.
- A **Keyframe Camera** uses its own position and rotation. It can stay where you put it for the entire level or follow a path you animate.

## Camera settings {#adjust-the-lens}

Choose **Create → Follow Camera** or **Create → Keyframe Camera**. Both have the same lens and rendering settings. Only a Follow Camera has a **Follow Line** field.

Clear **Enabled** to leave a camera out of the picture.

| Inspector field | What it controls |
|---|---|
| **Depth** | The order in which cameras draw. Lower values draw first. Defaults to 0. See [Compose several views](#compose-several-views). |
| **Follow Line** | Follow Camera only. Select the Line to follow. **None (first line)** uses the first Line in the level. |
| **Field Of View** | Vertical viewing angle, in degrees. A smaller angle narrows the view and magnifies the subject without moving the camera. Defaults to 60° and renders between 1° and 179°. |
| **Near Clip** | Closest visible distance in front of the camera, in world units. Defaults to 0.1. Values below 0.01 render as 0.01. |
| **Far Clip** | Farthest visible distance. Defaults to 1000. The renderer keeps it at least 0.01 units beyond Near Clip. The Viewport has its own [Editor Camera Far Clip](interface.md) setting in Preferences → General. |
| **Clear Mode** | Which parts of the previous camera’s picture survive when this camera draws. Defaults to Skybox. |
| **Background** | Color to fill the frame with before drawing the scene. Appears only when Clear Mode is **Solid Color**. |

## Follow Camera

How does a Follow Camera determine its position? The camera follows a point on the Line, with **Pivot Offset** added to it. **Transform → Rotation** determines which way the camera looks. The camera then moves back by **Distance** so that it looks directly at the point.

This is why rotating a Follow Camera also moves it around the Line. To move closer to the Line, decrease **Distance**. Changing the camera’s Position in the Inspector won’t bring it any closer.

![The Follow Camera Inspector with Follow Line, Distance and Pivot Offset](/media/first-light/camera-settings.png)

*Choose a specific Follow Line if the level has several Lines and you want to keep the view on one of them.*

| Field | What it controls |
|---|---|
| **Distance** | How far behind the point the camera sits, in world units. Defaults to 10. Increasing it backs the camera away and changes perspective. |
| **Pivot Offset** | Offset to add to the followed point in world X, Y, Z units. Defaults to `(0, 0, 0)`. The offset stays in the same world direction when the Line turns. |
| **Smooth Time** | How long the followed point takes to catch up with the Line, in seconds. Defaults to 0.3. Use 0 to follow immediately. Larger values make the camera trail the Line more noticeably. |

> With no Line in the level, Playtest uses the Position and Rotation you set on the camera. A [Camera Follow action](triggers.md#action-reference) can also freeze the followed point during a run and release it later.

Use individual [animation nodes](properties.md) to change Rotation, Field Of View, Distance, Pivot Offset or Smooth Time. A Follow Camera doesn’t accept a Keyframe node.

![Follow Camera selected with a Transform Rotation node](/media/first-light/orbit.png)

*Here the camera rotates toward (35, −20, 0) over 12 seconds. It keeps tracking the Line throughout the move.*

## Keyframe Camera

This camera uses the Position and Rotation of its own [Transform](transforms.md), including movement inherited from a parent. You can leave it where it is for a stationary shot. It needs no Line or animation to work.

A [Keyframe node](keyframes.md#move-the-camera-independently) can control Position, Rotation, Scale and Field Of View. Scale changes the Transform and affects children. To zoom in, reduce Field Of View. Both camera types also support [Camera Shake](animation.md#special-nodes).

## Compose several views

If you enable two cameras, which one will you see?

Every active camera covers the whole frame. The editor draws them in order of increasing **Depth**. If two have the same Depth, the one farther down the Hierarchy draws later. What you see depends on the **Clear Mode** of the later camera.

<!-- Screenshot
ID: camera-depth-clear-mode
Subject: Combining two cameras
Show: Compare the Camera Preview with the second camera disabled, enabled with Solid Color, and enabled with Depth. Keep the first camera and both Depth values the same.
-->

| Clear Mode | What the camera starts with |
|---|---|
| **Skybox** | Clear the previous picture and depth, then use the level’s sky as the background. |
| **Solid Color** | Clear the previous picture and depth, then use **Background** for the empty areas. |
| **Depth** | Keep the earlier picture but start a fresh depth buffer. Earlier objects won’t block geometry from this camera. |
| **Nothing** | Keep both the picture and depth. Geometry already drawn can hide parts of the new view. |

The **depth buffer** stores the distance to visible surfaces at each pixel. The camera’s **Depth** field sets the drawing order. These are two different uses of the word *depth*.

> If the first camera uses **Depth** or **Nothing** as its Clear Mode, it starts against black. A later camera set to **Skybox** or **Solid Color** replaces everything drawn before it.

Check [screen filter limits](post-processing.md#read-depth-and-normals-in-a-screen-filter) when a filter needs depth or normals from several cameras.

# Your First Level

We will go through the basic controls and concepts of DLFC Level Editor by creating a simple level.

## DLFC Level Editor UI

The default layout for the [editor interface](interface.md) is shown below.

![The editor with the toolbar, Hierarchy, Viewport, Inspector and Timeline labeled A through E.](/media/reference/editor/EditorWorkspaceAnnotated.png)

- **(A) Toolbar** contains tools to manipulate the scene and buttons to change editor state (such as playtest and preview).
- **(B) Hierarchy** lists all objects in the level in a tree view.
- **(C) Viewport** lets you navigate the level scene and move objects.
- **(D) Inspector** shows the properties of the selected object. You can edit them here.
- **(E) Timeline** indicates the current global level time.

## Create a Floor

1. Choose **Create → Mesh**. This will create a default cube object in the scene.
2. Select the new Mesh in the **Hierarchy** (or by clicking it in the Viewport).
3. After selection, you can modify the cube's properties in the Inspector. For example, you can change its **Name** to `Floor`. Since we want to make it a flat floor, we will adjust its [**Transform** properties](transforms.md#position-rotation-and-scale). For example, the following values will create a large flat floor just below the origin:

| Field | X | Y | Z |
|---|---:|---:|---:|
| Position | 0 | -0.1 | 0 |
| Rotation | 0 | 0 | 0 |
| Scale | 75 | 1 | 75 |

4. In the **Mesh** section, make sure **Collision** is set to **Ground**. This will allow our line to move on top of it. Other fields can be left at their default values for now.

>**Tip:** Move the pointer over the Viewport and press `F` to frame the selected floor into view. Use the scroll wheel to zoom. Hold the right mouse button and move the mouse to look around. See [Desktop controls](editor.md) for more ways to move around the scene.

![Floor selected in the Hierarchy.](/media/first-light/floor.png)

## Add the Line

Now for our player, which is the Line.

Choose **Create → Line**. This creates a new Line object in the scene. Select it (via the Hierarchy or Viewport) and set its position to be at the world origin, `(0, 0, 0)`. This is where the Line will start moving when the level begins.

> You can move the Line anywhere to where you want it to start, but it should (ideally) be right above the floor to avoid falling off immediately. You can also adjust [the Line’s speed](line.md#set-the-starting-pose) in the Inspector.

![The Line at the world origin with Speed set to 10 and Controllable checked.](/media/first-light/line.png)

## Add a Follow Camera

If you are the curious one and hit the Playtest button now, you will see that the Line moves in the Viewport, but the camera does not follow it. We will need a dedicated [Follow Camera](cameras.md#follow-camera) to follow the Line.

1. Choose **Create → Follow Camera**. Select it in the Hierarchy.
2. The Follow Camera's **Rotation** defines the angle at which it looks at the Line.   We can set it to a proper angle, say, `(35, 20, 0)`.
3. If you toggle on **Preview** at the top-right, you will see the camera moving to the defined position and rotation and the Line is always in its view.

> For the camera's rotation, typically we will want its X to be between 0 and 90 (otherwise the camera will either be below the ground or upside down, which is rarely useful) and Z between -90 and 90.

![The Follow Camera](/media/first-light/camera.png)

## Play the Level

Click **Playtest** in the top toolbar. The Viewport will switch to the **Camera Preview** window, showing the view from the Follow Camera. Click inside the game view or press **Space** once to start.

If everything went well, the Line should move forward and the follow camera follows it smoothly. If the line moves outside the floor, it falls.

Click the highlighted **Playtest** button again to leave Playtest mode.

> Playtesting the level will bring up the **Camera Preview** window. After playtesting, remember to switch back to Viewport in the tabs to continue editing the level.

## Save the Level

Congratulations! Now you have a (*seriously*) simple level with a floor, a line and a camera. Let's save the level so we can continue editing it later.

1. Choose **File → Save as Bundle**. Give the level a name and save it.
2. You can find the saved level file with the `.dlfclevel` extension in your file system. You can also open it later by choosing **File → Open Bundle**. See [Saving and sharing](files.md) when you’re ready to send your level to someone else.

> `Ctrl+S` is the shortcut for saving the level.

After saving the level, you can [assign a music track](settings.md#music) to it in the **Level Settings** tab near the top-right, if you have one.
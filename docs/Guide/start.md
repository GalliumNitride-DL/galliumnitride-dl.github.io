# Your First Level

By the end of this lesson, the Line will travel along a platform with a camera following it. Select any screenshot to enlarge it.

## Save a new level

1. Choose **File → New Level**. Leave the **Sun** in the Hierarchy.
2. Choose **File → Save as Bundle**. Save the file as `First Light.dlfclevel` in a folder you can find again.
3. If you have a song you can use, open **Level Settings** on the right. Under **Music**, click **Import** and choose a WAV, OGG or MP3 file at least 16 seconds long. Leave the timing at its default. You can also continue in silence.
4. Click the **Inspector** tab again. Leave **Preview** off while you place objects.

Use **File → Save Level** (Ctrl+S) after each lesson. Your imported music travels with the bundle.

## Turn a cube into a floor

1. Choose **Create → Mesh**. A Mesh gives an object its shape. This one starts as a cube.
2. Select the new Mesh in the **Hierarchy**. In the **Inspector**, change **Name** to `Floor`.
3. Under **Transform**, enter the following values. Click a number, replace it and press **Tab** to move to the next box. **Y** is height. **Z** points down our course.

| Field | X | Y | Z |
|---|---:|---:|---:|
| Position | 0 | -0.5 | 30 |
| Rotation | 0 | 0 | 0 |
| Scale | 16 | 1 | 76 |

In the **Mesh** section, set **Collision** to **Ground**. This lets the Line travel on the cube.

Move the pointer over the Viewport and press **F** to see the selected floor. Use the scroll wheel to zoom. Hold the right mouse button and move the mouse to look around.

![Floor selected in the Hierarchy, showing the three Transform rows and Ground collision in the Inspector.](/media/first-light/floor.png)

*The floor is one unit thick. Its center is half a unit below zero, so its top is at Y = 0. This screenshot also shows the next two objects.*

## Add the Line

Choose **Create → Line**. Set **Position** to `(0, 0.5, 0)` and **Rotation** to `(0, 0, 0)`. Coordinates in this manual always appear in **X, Y, Z** order. Leave Scale at `(1, 1, 1)`.

In the **Line** section set **Speed** to `4`. The Line will move four units each second. Press **F** over the Viewport to see the start.

![Line selected at the start with Y at 0.5, speed 4 and Controllable checked.](/media/first-light/line.png)

*The Line rests on the top face of the floor. You can leave Waypoints empty.*

## Add a Follow Camera

1. Choose **Create → Follow Camera**. Select it in the Hierarchy.
2. Set **Rotation** to `(35, 20, 0)` and **Distance** to `12`.
3. Click the small circle at the right of **Follow Line**, select **Line** and click **Choose**. The camera now follows that Line.

Each object should appear at the same indentation in the Hierarchy. If one is nested inside another, drag its name into the empty space below the list to move it back to the top level.

## Try a run

Click **Playtest** in the top toolbar. Click inside the game view or press **Space** once to start. Watch the camera travel with the Line. Try a second click to turn. The Line will fall if it leaves the platform. That’s expected.

Click the highlighted **Playtest** button again to leave the run. You’re back in the editor. Save the level.

**If the Line falls immediately**, check Floor’s **Ground** collision and both Y positions. If the camera faces the wrong way, check that you entered the angles in **Rotation** on the Follow Camera.

[Download this stage](/tutorial/01-floor.dlfclevel) or continue to [Adding More Objects](Beginner/Objects.md).

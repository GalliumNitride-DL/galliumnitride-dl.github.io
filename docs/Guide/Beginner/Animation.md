# Animating Objects

The Line reaches the wall in about eight seconds. Give the wall six seconds to slide out of the way. Then turn the camera gently as the player passes.

Continue with your level or [download the starting point](/tutorial/02-obstacle.dlfclevel).

## Move the wall

A **track** decides when an animation starts. A **node** describes one change. Each animation in this lesson needs just one of each.

1. Turn **Preview** off. Select **Wall** in the Hierarchy and open **Animation** beside the Inspector.
2. Choose **Add Track → Game Start**. This track starts when the player starts the run.
3. On the new track, choose **+ Add Node**. Search for `Position` and choose **Transform / Position**. Click the node’s name if its details are closed.
4. Set **Duration** to `6` and **Value** to `(4, 1, 32)`. Leave **Delay** at `0` and **Use Delta** off. Set **Interpolation** to **In Out Sine** for a gentle start and stop.

![Position node on Wall with Duration 6, Value 4, 1, 32 and Use Delta unchecked.](/media/first-light/animation.png)

*The Inspector holds the starting position. Value on the node is where the wall ends up. Only X changes.*

## Check the motion

Turn on **Preview** in the top toolbar. Drag the Timeline playhead from 0 to 6 seconds. The wall should move sideways until the middle of the floor is clear. Drag back to 0 and switch **Preview** off.

If the wall jumps forward or rises into the air, check all three numbers under **Value**. With **Use Delta** off, the last two numbers must still be `1` and `32`.

## Turn the Follow Camera

1. Select **Follow Camera** in the Hierarchy. The Animation panel now shows that camera’s tracks.
2. Choose **Add Track → Game Start**, then **+ Add Node → Transform / Rotation**.
3. Set **Duration** to `12` and **Value** to `(35, -20, 0)`. Use **In Out Sine** again and leave **Use Delta** off.

![Follow Camera Rotation node showing a 12-second move with a final Y angle of negative 20 degrees.](/media/first-light/rotation.png)

*The camera starts at Y = 20° and swings to Y = -20° while it keeps following the Line.*

## Play past the wall

With Preview off, click **Playtest** and start the run. Let the Line go straight. The wall should already be out of the way when you reach it. Leave Playtest before the Line runs off the end and save.

[Download this stage](/tutorial/03-animation.dlfclevel) or continue to [The Ending Pyramid](Pyramid.md).

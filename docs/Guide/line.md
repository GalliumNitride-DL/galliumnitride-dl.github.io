# Line and Road Maker

A Line moves continuously along its current heading. The player's turns set the route. A recording lets you preview a particular run and build ground beneath it. It never steers the player during normal play.

## Set the starting pose

Turn **Preview** off. Select a Line and edit its Transform. The object’s **Position** is the center of the head and **Rotation** sets its first direction. At unit scale the head is a one-unit cube with a centered `0.4 × 1 × 0.4` collider. A floor with its top at Y = 0 supports a Line centered at Y = 0.5.

| Inspector field | Effect |
|---|---|
| Speed | Horizontal travel in level units per second. At 10, a straight run covers 20 units in two seconds. |
| Next Way | The rotation to use on the next successful turn, relative to the parent. The previous heading becomes the new Next Way. |
| Controllable | Allows the Line to accept turns. One player input can turn several eligible Lines. |
| Over When Die | Ends the run if this Line dies. Turn it off when losing a secondary Line should allow play to continue. |
| Material | Shared appearance of the head and the cubes left behind it |

For an unparented Line, try Rotation `(0, 0, 0)` and Next Way `(0, 90, 0)`. Start the run. The Line moves along +Z. Turn once for +X and again for +Z. Repeated taps alternate the two headings.

A turn needs a live, controllable Line on the ground. A tap just before landing can be buffered for up to 0.08 seconds. Use [Trigger actions](triggers.md#action-reference) to switch headings, jump, teleport or change speed during play.

## Record a path

1. On a broad Ground mesh, select the Line and open **Inspector → Waypoints**. Enable **Record On Next Run**.
2. With **Preview** off, start **Playtest**. Make two turns, then stop the test.
3. Turn on **Preview** and drag the Timeline playhead. Check the path in the Viewport and the framing in **Camera Preview**.

The recording stores world positions and level times at events such as turns, speed changes, takeoffs, landings and teleports. Changing the Line’s parent or starting position leaves these points in place.

**To redo the last section**, seek to a point on the recorded path with Preview on, enable **Record On Next Run** again and playtest. Music and Game Start tracks start at the playhead. The path supplies the starting position, heading and speed. You steer from there. The recording keeps earlier points and replaces the path from that time onward. Undo reverses the recording as one edit.

## Edit waypoints

Click a waypoint marker to select it, then drag the **Move** handle. Press **Esc** during a drag to cancel, or after a drag to release the point. You can also expand a row and enter **Position** and **Time** directly.

| Edit | Result |
|---|---|
| Move a point | Later points move by the same offset. An ordinary incoming segment changes duration to preserve speed. Later times shift with it. |
| Right-click a row and choose **Insert Waypoint Before** or **Insert Waypoint After** | Insert a midpoint in position and time between adjacent travel points |
| Enable **Teleport** on the arrival | Its time locks to the departure time. Both endpoints are marked. Moving the arrival leaves the timing intact. |
| Remove a point with its trash button | Check the segment linking its neighbors in Preview. |

A teleport needs a departure, so the first point cannot be an arrival. Two consecutive arrivals are invalid. A teleport marker describes a recorded jump. To cross a gap instantly during gameplay, add a **Teleport** action to a Trigger.

### Sketch a path by hand

For a precise corner like the one below, use a fresh Line with Speed `4`, starting at `(0, 0.5, 0)` and facing +Z. Choose **+ Add Waypoint** once for each row. Complete each row before adding the next one. Set **Position** first and **Time** last because editing position can rescale the time.

| Waypoint | World position | Time |
|---|---|---|
| 0 | `(0, 0.5, 0)` | 0 s |
| 1 | `(0, 0.5, 10)` | 2.5 s |
| 2 | `(5, 0.5, 10)` | 3.75 s |

The first waypoint starts at the Line's current world position. Each new point initially extends the last heading by one second of travel. In Preview, seek just past 2.5 seconds to check the corner.

## Generate a road

Select **one** Line with at least **two** waypoints. Expand **Waypoints → Road Maker**. Choose **Generate Road** to create a group of ordinary Ground cubes named after the Line.

![Road Maker in the Line Inspector, set to generate a road from waypoint 0 through waypoint 2.](/media/first-light/road.png)

*The three markers form one turn. Use First Point and Last Point to build just this stretch.*

![Top view of six numbered points. Points 0 to 2 share a straight, 2 to 3 turn, 3 to 4 teleport across a gap, and 4 to 5 continue.](/media/advanced/road.svg)

*Road Maker joins the two straight segments into one cube, fits the corner at point 2 and leaves the teleport gap between 3 and 4 empty.*

| Control | What to check |
|---|---|
| Width | Road width across the path. Start with `2` for a unit Line. |
| Height | Thickness beneath the driving surface. Start with `1`. |
| Material | One material for the generated pieces. An empty field gives a white road. |
| Y Offset | Vertical shift of the road. At zero the surface follows the waypoint centers minus half the Line’s world height. |
| First Point / Last Point | Inclusive waypoint indices. Use `2` and `3` for just the corner’s outgoing segment in the diagram. |
| Join Straights | Combine consecutive segments that continue in the same direction, including slope. |
| Fit Corners | Trim edges at slope changes and ordinary horizontal right angles. Short or oblique turns can still overlap. |

The tool skips teleport gaps and segments with no horizontal travel. An all-vertical or all-gap range produces no road. Once generated, the group is independent. Later waypoint edits leave it unchanged. Undo the generation or remove the old group before rebuilding the same stretch.

**Test the result.** Disable the broad practice floor and play from zero with Preview off. An extra floor can conceal missing road segments. Check turns and both sides of every teleport. A recording of a jump supplies points, so inspect the generated slopes and remove any pieces across a gap you want the player to clear.

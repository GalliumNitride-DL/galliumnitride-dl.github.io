# Line and Road Maker

The **Line** is the cube you control in Dancing Line. A level can have more than one Line. The same click or tap turns every Line that can turn at that moment.

**Waypoints** describe a route you can preview. You can record them in Playtest or enter them yourself. **Road Maker** builds a road along that route. Even with a complete set of waypoints, it's still up to the player to turn.

## Line settings {#set-the-starting-pose}

With **Preview** off, the [Transform](transforms.md) shows the starting pose you gave the Line. **Position** is the center of its head. **Rotation** determines which way it faces. At its original scale the head is a one-unit cube with a centered `0.4 × 1 × 0.4` collider. If the top of your floor is at Y = 0, place the center of the Line at Y = 0.5.

| Field | What it does |
|---|---|
| **Speed** | Horizontal speed in level units per second. The default is 10. Gravity controls vertical motion separately. |
| **Next Way** | The rotation to use on the next turn, in degrees relative to the Line's parent. The default is `(0, 90, 0)`. |
| **Controllable** | Allows the Line to turn. Turning this off leaves the Line moving along its current heading. |
| **Over When Die** | Ends the run when this Line dies. Turn it off for a secondary Line if you want the player to continue without it. |
| **Material** | Applies to both the head and the cubes it leaves behind. **None (white)** gives you a white Line. |
| **Waypoints** | The recorded or hand-edited path, in world coordinates. The number in the header is the number of points. |

What happens after the first turn? The previous rotation becomes **Next Way**. A Line at the root of the Hierarchy with zero rotation starts along +Z. With the default Next Way it turns toward +X, then back toward +Z, and so on.

A Line can turn while it's alive, controllable and on the ground. A turn requested just before landing can take effect up to 0.08 seconds later. To give the player a new pair of directions, change speed or jump during the level, see [Trigger actions](triggers.md#action-reference).

## Recording and previewing a path {#record-a-path}

Expand **Inspector → Waypoints** to see the recording controls.

| Control | What it does |
|---|---|
| **Record On Next Run** | Records this Line during the next Playtest. The path includes positions and level times at turns, speed changes, takeoffs, landings and teleports. Leaving Playtest applies the recording as an undoable edit. |
| **Clear** | Removes all waypoints from the Line. Generated roads stay in the level. |
| **Road Maker** | Appears when you've selected one Line with at least two waypoints. [Generate a road](#generate-a-road) from all or part of the path. |
| **+ Add Waypoint** | Starts an empty path at the Line's world position at time 0. From then on it extends the last heading by one second of travel, using the Line’s settings if the path has no heading or speed yet. |

With **Preview** on, drag the Timeline playhead to follow the path. Between ordinary waypoints the Line travels in a straight line. Before the first point and after the last, it stays at the nearest endpoint. A [Follow Camera](cameras.md#follow-camera) lets you check the framing in **Camera Preview**.

### Where does Playtest start?

With Preview off, Playtest starts at time 0. With Preview on, it starts at the playhead, including the music and Game Start tracks. The editor doesn't simulate every Trigger the player might have crossed before that time.

If the Line has waypoints, Playtest uses the path at the starting time, **even at time 0**. It takes the position, heading and horizontal speed from the path where possible and looks ahead for the next change in direction. Where the path doesn't supply these values, it uses the Line's own settings. With no waypoints, the starting pose comes from the Transform.

This is why moving a Line in the Viewport may leave it starting in the same place in Playtest. Waypoints are in world coordinates. Moving the Line or its parent leaves the path where it was.

To record just the last stretch again, turn on Preview, move the playhead to the point you want to start from and enable **Record On Next Run**. The new recording keeps earlier waypoints and replaces the path from that moment on. You can start halfway along a segment.

## Editing waypoints {#edit-waypoints}

Expand a waypoint in the Inspector or select a marker in the Viewport and drag its **Move** handle. **Esc** cancels a drag in progress. Press it after the drag to release the point.

| Field | What it does |
|---|---|
| **Position** | World position of the center of the head. Moving a point also moves every point after it by the same distance and direction. |
| **Time** | Level time in seconds. The first point can start at 0 or later. The editor keeps a gap of at least 0.001 seconds between ordinary points when you edit the time. |
| **Teleport** | Makes this point the arrival of a teleport. The preceding point is the departure. Both have markers, and the arrival's **Time** is locked to the departure's. |

When you move a point, the editor adjusts the duration of the incoming segment to keep its pace. Twice the distance takes twice the time. Later times shift together, so the later segments keep their durations. Moving the first point or a teleport arrival leaves the timing alone. If you want a particular position *and* time, edit **Position** first.

A teleport needs a departure. You can't turn on **Teleport** for the first point or for two consecutive points. This setting describes the jump in Preview. To teleport the player during the run, use a [Teleport action](triggers.md#action-reference).

### Inserting, removing and copying

Right-click a row and choose **Insert Waypoint Before** or **Insert Waypoint After**. The new point is halfway between the two neighbors in both position and time. Both neighbors must be ordinary waypoints. Use the trash button to remove a point and check the segment that now joins its neighbors.

Waypoints stay in time order. You can copy and paste the whole path from the **Waypoints** header. Pasting replaces the destination path and preserves the world positions. To edit multiple Lines together, their lists need the same number of points with teleports in the same places.

## Road Maker {#generate-a-road}

Select one Line with at least two waypoints and expand **Waypoints → Road Maker**. **Generate Road** creates a group of ordinary [Ground meshes](mesh.md) named after the Line.

![Road Maker in the Line Inspector, set to generate a road from waypoint 0 through waypoint 2.](/media/first-light/road.png)

*The three markers form one turn. First Point and Last Point let you build just this stretch.*

| Field | What it does |
|---|---|
| **Width** | Width across the path in level units. Defaults to 2 and must be greater than 0. |
| **Height** | Thickness of the road beneath its surface. Defaults to 1 and must be greater than 0. |
| **Material** | One material for all the generated pieces. Leave it at **None (white)** for a white road. |
| **Y Offset** | Raises or lowers the road along world Y. At 0 the surface follows the waypoint centers minus half the Line's world height. |
| **First Point** and **Last Point** | The first and last waypoint numbers to include, counting from 0. The last must come after the first. By default the entire path is included. |
| **Join Straights** | Combines consecutive segments that continue in exactly the same direction, including slope. On by default. |
| **Fit Corners** | Trims the ends of blocks where a slope changes or a level road turns at a right angle. Short or oblique turns can still overlap. On by default. |

![Top view of six numbered points. Points 0 to 2 share a straight, 2 to 3 turn, 3 to 4 teleport across a gap, and 4 to 5 continue.](/media/advanced/road.svg)

*Road Maker joins the two straight segments into one cube, fits the corner at point 2 and leaves the teleport gap between 3 and 4 empty.*

Road Maker skips teleport gaps and segments with no horizontal travel. If you recorded a jump, the points describing it can produce ramps. Remove any pieces across a gap the player should jump over.

The road is independent of the Line. You can change its individual pieces like any other Mesh. Editing the path won't update the road, and generating it again creates another group. Undo the first generation or remove the old group if you want to replace it.

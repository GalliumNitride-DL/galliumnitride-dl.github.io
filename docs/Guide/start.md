# Your first level

Start with a short stretch of flat ground. Once the Line can move and turn, add a soundtrack and record a path to inspect in Preview.

## Get a level ready

1. Choose **File → New Level**. Save it to its own folder or use **File → Save as Bundle** before importing music or assets.
2. Use **Create** to add a Line, a Follow Camera and Mesh objects. The viewport places a new object on the surface under the center of the view, or ahead of the camera. Check its position in the Inspector.
3. Give a floor **Ground** collision and a lethal wall **Obstacle**. Use **None** for decoration. A material's appearance never changes the collision shape.
4. In **Level Settings → Music**, import the track. Preview lets you scrub the Timeline without moving the authored starting pose. Press **Space** to play or pause at the current time. During playtest, Space controls the Line.
5. Run **Level Settings → Level Checks** before sharing. Check missing references and unpaired broadcasts. Use **File → Export Bundle** to share one file, or copy the entire folder including `geometry` and the media directories.

## Check the starting pose

Turn off **Preview**. Place the Line over the floor and assign it to the Follow Camera. Use **Camera Preview** to check that the Line is in view. Start **Playtest** and click the play area or press Space to begin. Once the Line is grounded, click again or press Space to turn. If the Line falls, check whether the floor has Ground collision and sits under the Line's starting position.

The visible Line head is a one-unit cube. Its centered collider measures **0.4 × 1 × 0.4** in local units. The head and trail share the Line's material.

## Record a path

Select the Line, enable **Record On Next Run** and play through a few turns. Stop the playtest, enable Preview and drag the timeline. The Line now follows the recorded waypoints while you inspect your shot.

With Preview off, playtest begins at time zero. With Preview on, it starts at the playhead. The path supplies the initial position, heading and speed, then you take control. A recording started midway replaces the path from that time onward and preserves earlier points. Undo rolls the recording back in one step.

## Adjust a waypoint

Select a waypoint marker, then drag its Move handle. Moving an ordinary point also moves the rest of the path. The incoming duration changes to preserve speed. A teleport arrival shares its departure time. Moving the arrival keeps the timing intact.

Waypoints use world coordinates. Moving or reparenting the Line leaves the recorded path in place. To edit the starting transform, release the marker with Esc and turn off Preview.

Next, try [camera keyframes](keyframes.md) or [save a bundle](files.md).

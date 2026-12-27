# Animation System

A **track** decides when an animation starts and what to do at the end. Its **nodes** describe the changes along the way. For a gate that opens once, one track and one Position node are enough.

## Choose the target

| Selection | What you can animate |
|---|---|
| Hierarchy object | Its supported transform and component properties |
| Material in Assets | Material inputs and exposed shader values, shared by every object using that material |
| **Edit → Deselect All** | Scene settings, including fog, lighting and post-processing values |

In **Animation**, choose **Add Track → Game Start** for a fixed place on the song. Choose **Broadcast** for motion that depends on a [named event](triggers.md#open-a-gate-with-a-broadcast). Use the track menu to change **Trigger** or **End Behavior**.

## Lift a platform and return it

1. Select a Mesh and add a **Game Start** track. Choose **Add Node** and search for **Position**.
2. Set **Delay** to `1`, **Duration** to `2`, **Interpolation** to Linear and **Value** to `(0, 4, 0)`. Turn on **Use Delta**.
3. Add a second Position node below it. Set Delay to `0.5`, Duration to `1` and Value to `(0, -4, 0)`. Enable Use Delta.
4. Turn on **Preview**. Drag the Timeline to two seconds. The platform should be two units above its original position. It reaches the top at second 3, waits there until second 3.5 and returns at second 4.5.

![Platform rises from zero to four units in two seconds after a one-second delay, holds for half a second, then returns in one second.](/media/advanced/animation.svg)

*The second delay starts when the first motion ends. Each delta adds to the position reached by the previous motion.*

## Read a property node

- **Delay** is the wait before the node starts. **Duration** is the length of its change in level seconds. A duration of zero makes an instant change.
- **Value** is the destination. With **Use Delta**, a numeric or vector value is added to the starting value. Turn delta off to move to an exact local position.
- Under **Interpolation**, **Ease** or **Curve** changes how far the value has traveled at each moment. Use [Easing and curves](curves.md) to shape the motion.
- An **Enabled** node switches instantly after its delay. An object with Enabled off can still receive a broadcast and animate itself back on.

A diamond beside an Inspector field identifies an animated property. Right-click an eligible field and choose **Animate Property** to start there. See [Animation properties](properties.md) for types and restrictions. A Line's pose comes from gameplay or waypoints. A Follow Camera's Rotation changes its orbit.

![The Wall Game Start track in First Light, with the Transform Position node open](/media/first-light/animation.png)

*The First Light wall uses an absolute destination of (4, 1, 32) and takes six seconds to reach it. Use Delta is off.*

## Special nodes

The top-level list runs in order. Insert a container for a group of operations and choose **Add Node** inside that container to add its children.

| Node | How it runs | Example |
|---|---|---|
| Sequence | Run children one after another, including each child’s delay | Raise, wait and lower a platform as one branch inside Parallel |
| Parallel | Count each child’s delay from the same start. Wait for the last child to finish. | Rotate while lifting |
| Loop | Run its child sequence for the chosen number of **Iterations**. Each pass starts where the previous one finished. | Repeat a rise and fall three times |
| Transform | Set position, rotation and scale together over one duration on compatible targets | Move and shrink a prop |
| Keyframe | Animate multiple properties at precise local times | [Record a camera move](keyframes.md) |
| Camera Shake | Add temporary camera-local position and rotation offsets with **Frequency (Hz)** and optional **Fade Out** | Add a brief impact after a gate drops |

A Loop containing just the upward delta from the example will climb four more units on every pass. Include the return node for a repeating cycle.

## Resolve overlapping changes

**Hold** keeps the last contribution after a track finishes. **Restore** releases it at the end, revealing the underlying value. Camera Shake naturally ends in either mode. When two active tracks write the same property, the later track in the list has priority. Later branches within Parallel can also overwrite earlier ones. Prefer separate properties for simultaneous motion.

If the pose looks wrong, turn off Preview and inspect the original transform. Turn Preview back on and scrub past each node in sequence. The Timeline shows Game Start tracks for the current target. For an event-driven track, test the actual [Trigger](triggers.md) in Playtest.

## Reuse an animation

Right-click a track or node to copy it. Select the destination track or node before pasting. Some targets reject incompatible properties. To edit values on several objects at once, select objects with matching track and node structures. A mixed field changes on all selected targets when you enter a value.

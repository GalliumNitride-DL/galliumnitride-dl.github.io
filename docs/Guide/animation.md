# Animation System

In [Animating Objects](Beginner/Animation.md#animate-the-wall), we made a wall move out of the way of the Line. We gave the wall an **animation track** and added a **Position** node to it.

What happens if we give the wall several movements?

- Within a track, animation nodes are evaluated one after another by default.
- Each track starts independently. Several tracks can be playing on the same object at the same time.

An animation **node** describes what should change. The **track** determines when its nodes start playing and what happens when they finish.

## Choose the target

Open **Window → Animation**. The contents of the Animation window depend on what you have selected.

| Selection | What you can animate |
|---|---|
| Object in the Hierarchy | Supported Transform and component properties of that object. A Line follows its gameplay or waypoint path. A Follow Camera’s Rotation changes its orbit. |
| Material in Assets | Material inputs and exposed shader properties. The change is visible on every object using that material. |
| Nothing selected (**Edit → Deselect All**) | Level properties, including fog, lighting and individual post-processing effects. |

The **Add Node** menu lists the properties and special nodes available for this target. Use the search box to narrow the list. A diamond beside an Inspector field indicates animation. See [Animation properties](properties.md) for the property names, types and restrictions.

> If you're looking at a field in the Inspector, you can also right-click it and choose **Animate Property** where available.

## Tracks

Choose **Add Track**. There are currently two types of animation tracks.

- **Game Start** tracks start at level time zero. You can see them in the Timeline and scrub through them with **Preview** on.
- **Broadcast** tracks start when they receive a [broadcast](triggers.md) with the specified **Broadcast ID**. This ID is case-sensitive. Several tracks can listen to the same ID. Each time the message is sent, all of them start over.

<!-- Screenshot
ID: animation-track-types
Subject: Animation window
Show: One Game Start track and one Broadcast track on the same object, each with one property node. Show the Broadcast ID and different end behaviors.
Annotations: A — Trigger, B — Broadcast ID, C — End Behavior
-->

The **Trigger** setting in the track's menu lets you change its type later. The arrow beside the title expands or collapses the track. This has no effect on playback.

> The editor can't predict when a Trigger or script will send a broadcast. To test the actual event, start a Playtest and check **Window → Broadcasts**. For a [Keyframe](keyframes.md) node you can also use **Broadcast at** to preview the clip as if the message arrived at a given time.

When you respawn from a Crown, the level clock rewinds. The editor discards broadcasts sent after the restored point. If the same message had already been sent before that point, the track resumes at the time it had reached since that earlier broadcast. See [Respawning in Playtest](checkpoints.md#check-a-crown-rewind).

### End Behavior

Suppose an object is initially at (0, 0, 0). We give it a single Game Start track that moves it to (0, 10, 0) in 5 seconds. What happens after the 5 seconds?

| End Behavior | Result |
|---|---|
| **Hold** (default) | The object stays at (0, 10, 0). |
| **Restore** | The object returns to (0, 0, 0) as soon as the track finishes. |

**End Behavior** applies to the entire track. Restore stops the track from affecting the object. If another track is also changing the position, you may see a different result. See [Animation evaluation order](#resolve-overlapping-changes).

## Property nodes {#read-a-property-node}

Click the title of a node to expand its settings. You can keep several nodes expanded at a time.

![Wall Game Start track with the Transform Position node open.](/media/first-light/animation.png)

*Here the wall slides sideways to (4, 1, 32). In [Animating Objects](Beginner/Animation.md#animate-the-wall) we changed Y to lift it. Both movements use the same property.*

### Timing

The time shown beside the node is the length of the change itself. A node with a **Delay** of 1 second and a **Duration** of 2 seconds therefore occupies 3 seconds in the track.

| Field | Meaning |
|---|---|
| **Delay** | Seconds to wait after the previous node finishes. For the first node, count from the start of the track or container. Inside a Parallel node, every child counts from the same start. |
| **Duration** | Seconds the change takes after Delay. Zero makes the change instantaneous. A Boolean changes as soon as the delay ends and has no Duration field. |
| **Interpolation** | How the property changes over the course of the animation. Choose a built-in **Ease** or edit a **Curve**. See [Easing and curves](curves.md). |

### Property and Value

The button displaying the property name lets you change which property the node animates. When you change it, the editor fills in **Value** with the new property's starting value and clears **Use Delta**. Check Duration again if you switch from a Boolean property to a numeric one.

**Value** determines the destination of the animation. You can also use it to specify a relative change for numbers and vectors. Colors and Booleans always use absolute values.

For example, if an object's local Y coordinate is 5, what does a Position node with Y set to 2 do?

| Use Delta | Result |
|---|---|
| Off | Move **to** Y = 2. |
| On | Move **up** 2 units, ending at Y = 7. |

Position, Rotation and Scale are relative to the object's parent. A vector is animated as a whole. When using a delta, set the other components to 0 if you want them to stay the same.

> The editor applies a delta to the value supplied by the preceding nodes and tracks at the current time. If that value is already moving, the offset moves with it.

## Special nodes

### Sequence, Parallel and Loop

These three nodes can contain other animation nodes. **+ Add Node** inside the container adds a child. The one outside adds another node at the same level as the container.

<!-- Screenshot
ID: animation-nested-nodes
Subject: Parallel and Sequence nodes
Show: A Parallel node containing a Sequence of two Position nodes and one Rotation node alongside the Sequence. Keep the child and parent Add Node buttons visible.
-->

| Node | Fields and behavior |
|---|---|
| Sequence | Runs children in order, including each child’s Delay. Use it for a series of changes that should run together as one branch of a Parallel node. The top level of a track already works this way. |
| Parallel | Starts all child delays together. The next node outside Parallel waits for the longest branch, including its delays. |
| Loop | **Iterations** sets the total number of passes, from 1 to 1,000. Each pass runs the children in sequence. The container’s delay runs once. A child’s delay runs on every pass. Relative changes can accumulate. |

The container's **Delay** applies before its children start. The children determine how long the container takes, so there are no separate Duration or Interpolation fields on the container.

> A Loop containing only an upward Position delta raises the object a little farther on every pass. To return to the same starting height, include a downward change in the Loop as well.

### Transform

Changes **Position**, **Rotation** and **Scale** together over one **Duration** with the same **Interpolation**. **Use Delta** applies to all three. Scale deltas are added, so a zero scale delta preserves the current scale. This node is available on targets that support all three Transform properties.

### Keyframe

A **Keyframe** node lets you specify the values of several properties at particular times. **Delay** offsets the whole clip. **Duration** must include all existing keys. **Edit Keyframes** opens the [Keyframes window](keyframes.md).

### Camera Shake

Both types of cameras support this node. It adds a temporary offset to the camera's position and rotation.

| Field | Meaning |
|---|---|
| Delay / Duration | Wait before shaking and length of the shake, in seconds. The offset ends when Duration expires, even on a track set to Hold. |
| Position | Strength of the displacement along the camera’s local X, Y and Z axes, in level units. |
| Rotation | Angular strength around each local axis in degrees. |
| Frequency (Hz) | How rapidly the offset varies. Range 0–120. Zero or a zero Duration produces no shake. |
| Fade Out | Reduces the strength toward zero over the duration. With it off, the shake keeps its strength until it ends. |

## Animation evaluation order {#resolve-overlapping-changes}

The editor evaluates tracks from top to bottom. When two active tracks animate the same property, the later track takes priority. Use **Move Up** and **Move Down** in the track menu to change the order. The same rule applies to the children of a Parallel node.

This also applies to vector properties. Two Position nodes both change the entire vector, even if you only changed X on one and Y on the other.

- A track set to **Hold** can continue to affect the result even after all of its nodes have finished.
- A track set to **Restore** stops affecting the result as soon as it ends. An instantaneous change at the very end of such a track has no time to show up.

> Disabling an object with the **Enabled** property hides it. Its tracks can still run and receive broadcasts, so you can use another node to enable the object again.

To see the object's original values, turn off **Preview**.

## Reuse an animation

| Operation | Result |
|---|---|
| Copy and paste | Right-click a track or node. A copied track includes its trigger, end behavior and descendants. Select the destination before pasting. The editor checks whether the target supports the pasted properties. |
| Duplicate | Makes a separate copy of the selected track or node. Changing the copy leaves the original intact. |
| Reorder | Use the track’s Move commands or drag a node by its dotted handle. In a sequence this changes when the node runs. |
| Expand All / Collapse All | Changes what’s visible in the list. The title and the container’s chevron control the node’s own fields and its children separately. |
| Remove | Removes the item and its contents. Removing a container also removes its children. Undo restores the edit. |
| Edit several objects | Matching tracks and nodes can share field edits. A mixed field indicates differing values. Select a single target to change the structure, switch the property or edit a clip. |

A track accepts up to 16,384 stored keys across its clips. Deeply nested containers and loops are also limited by how many operations they expand into. The editor can reject a higher iteration count even if the number is below 1,000.

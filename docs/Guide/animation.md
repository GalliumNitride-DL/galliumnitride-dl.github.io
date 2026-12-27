# Animation System

A **track** belongs to the object, material or scene you want to animate. It determines when its animation starts and what happens when it finishes. A **node** describes a change or groups other nodes. An object can have several tracks running at the same time.

You’ll find both in **Window → Animation**. If you know the field you want to change, right-click it and choose **Animate Property** where available.

## Choose the target

| Selection | What you can animate |
|---|---|
| Object in the Hierarchy | Supported Transform and component properties of that object. A Line follows its gameplay or waypoint path. A Follow Camera’s Rotation changes its orbit. |
| Material in Assets | Material inputs and exposed shader properties. The change is visible on every object using that material. |
| Nothing selected (**Edit → Deselect All**) | Level properties, including fog, lighting and individual post-processing effects. |

The **Add Node** menu lists the properties and special nodes available for this target. Use the search box to narrow the list. A diamond beside an Inspector field indicates animation. See [Animation properties](properties.md) for the property names, types and restrictions.

## Tracks

**Add Track** offers two starting conditions. The track header shows the condition, the broadcast name if applicable and the end behavior. Use the track menu to change these settings later.

| Setting or command | Meaning |
|---|---|
| Trigger → Game Start | Time zero is the start of the level. The track has a fixed position on the music Timeline. |
| Trigger → Broadcast | Waits for a matching [broadcast](triggers.md). Time zero for this track is the most recent matching send. Sending the same message again restarts the track. |
| Broadcast ID | The channel to listen to. It must match the sender’s spelling and capitalization. Several tracks can listen to the same ID. |
| End Behavior → Hold | Keeps the final contribution after the track finishes. This is the default. |
| End Behavior → Restore | Releases the track’s contribution as soon as it finishes. An earlier track can become visible again. If no other track controls that property, you’ll see the original value. |
| Move Up / Move Down | Changes the order of the tracks. This matters when two tracks affect the same property. |
| Chevron | Shows or hides the nodes. Folding a track has no effect on playback. |

**Preview** evaluates timed animation at the playhead. A Broadcast track normally needs a player or script event. Check its sender in **Window → Broadcasts**, or use **Broadcast at** to inspect a [Keyframe clip](keyframes.md) at a chosen time.

Returning to a Crown rewinds the level clock. Broadcasts after the restored point are discarded. An earlier send can become the active start again. See [Crown rewind](checkpoints.md#check-a-crown-rewind).

## Read a property node

Click a node title to expand its fields. You can keep several entries open. The duration beside a node is the length of its change. Its delay adds to the time the node occupies.

| Field | Meaning |
|---|---|
| Delay | Seconds to wait before starting. In a sequence, count from the end of the preceding node. For the first node, count from the start of its track or container. Inside Parallel, every child counts from the same start. |
| Duration | Seconds the change takes after Delay. Zero makes the change instantaneous. A Boolean changes as soon as its delay ends and has no Duration field. |
| Interpolation | How far the value has progressed at each moment. Choose an **Ease** or draw a **Curve**. See [Easing and curves](curves.md). |
| Property name | The field the node writes to. Click to choose another supported property. Changing the property loads that field’s starting value and clears Use Delta. Check Duration again when switching from a Boolean. |
| Value | Destination for a number, vector or color, or the state to apply for a checkbox. A vector writes its components together. Colors use the channels available to the selected field. |
| Use Delta | For supported numbers and vectors, adds an offset to the value supplied by earlier nodes and tracks at the current time. The offset can follow a moving value. With the option off, Value is the destination itself. Color and Boolean nodes take absolute values. |

Position, Rotation and Scale are relative to the parent. For an object at local Y = 5, a Position node with Y = 2 ends at Y = 2 in absolute mode or Y = 7 with **Use Delta**. The other components are part of that same edit. Use a zero delta for any component you want to leave alone.

![Wall Game Start track with the Transform Position node open.](/media/first-light/animation.png)

*Here the wall slides sideways to (4, 1, 32). In [Animating Objects](Beginner/Animation.md#move-the-wall) we changed Y to lift it. Both movements use the same property.*

## Special nodes

A **container** holds other nodes. Use **+ Add Node** inside the container to add a child. The button outside the container adds a sibling. The container’s own Delay runs before its children. Its duration comes from the children, so it has no separate Duration or Interpolation field.

| Node | Fields and behavior |
|---|---|
| Sequence | Runs children in order, including each child’s Delay. Use it for a series of changes that should run together as one branch of a Parallel node. The top level of a track already works this way. |
| Parallel | Starts all child delays together. The next node outside Parallel waits for the longest branch, including its delays. |
| Loop | **Iterations** sets the total number of passes, from 1 to 1,000. Each pass runs the children in sequence. The container’s delay runs once. A child’s delay runs on every pass. Relative changes can accumulate. |
| Transform | Changes **Position**, **Rotation** and **Scale** over one Duration with the same Interpolation. **Use Delta** applies to all three. Scale deltas are added, so a zero scale delta preserves the current scale. Available on targets that accept the full transform. |
| Keyframe | Holds several property rows on a common local clock. **Delay** offsets the clip. **Duration** must include all existing keys. **Edit Keyframes** opens the [Keyframes window](keyframes.md). |
| Camera Shake | Adds a temporary offset to either type of camera. The fields below replace the ordinary property and interpolation controls. |

A Loop with only an upward Position delta raises the object a little farther on every pass. To return to the same starting height, include the downward change in the loop as well.

### Camera Shake

| Field | Meaning |
|---|---|
| Delay / Duration | Wait before shaking and length of the shake, in seconds. The offset ends when Duration expires, even on a track set to Hold. |
| Position | Strength of the displacement along the camera’s local X, Y and Z axes, in level units. |
| Rotation | Angular strength around each local axis in degrees. |
| Frequency (Hz) | How rapidly the offset varies. Range 0–120. Zero or a zero Duration produces no shake. |
| Fade Out | Reduces the strength toward zero over the duration. With it off, the shake keeps its strength until it ends. |

## Resolve overlapping changes

The editor evaluates the tracks in list order. When several active tracks write the same property, the later track takes priority. Within Parallel, a later branch can also cover an earlier change. Two Position nodes both write the entire vector, even if you only changed X on one and Y on the other.

**Hold** can keep a finished animation in control. **Restore** lets earlier changes show through. An instantaneous node at the very end of a Restore track has no time to remain visible. Disable Preview to inspect the authored starting value.

**Enabled** can hide an object and reveal it again. Its tracks continue to receive broadcasts while it’s disabled.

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

# Keyframe Animations

A **Keyframe** node gives several properties a common clock. Each property has a row in the **Keyframes** window. A diamond in that row stores the property's value at a particular time. We call it a *key*.

Choose **Add Node → Keyframe** in [Animation](animation.md) to open a new, empty one-second clip. To return to it, double-click the node or choose **Edit Keyframes**. On desktop, **Window → Keyframes** also opens the window.

Objects, materials and the scene can all have keyframes. The **Follow Camera** is an exception. It uses individual property nodes. To key a camera's Transform, use a [Keyframe Camera](cameras.md).

## Clip and playback

**Local** measures seconds from the start of the clip. The main Timeline measures seconds from the start of the level. For instance, if this clip starts 12 seconds into the level, its key at 1.25 seconds plays at 13.25 seconds. Changing the node's **Delay** moves the entire clip without changing any of its key times.

| Toolbar control | What it does |
|---|---|
| Clip picker | Identifies the target, track and Keyframe node. Choose another clip on the target here. |
| Lock | Keeps this clip open when you select something else. Select its original target again to record. |
| Record | Writes eligible edits to keys at the playhead. See [Record edits](#record-edits). |
| Previous and next key | Visit the nearest earlier or later key time across all rows. If there isn't one, the playhead goes to the beginning or end of the clip. |
| Frame | Fits the selected keys in the window. With no keys selected, it fits the entire clip. The shortcut is **F**. |
| Local | Shows or sets the playhead's time in this clip. The number beside it is the clip's duration. |
| Pass | Appears when the clip repeats in a Loop. Choose which occurrence to preview. Editing a key changes every pass. |
| Broadcast at | Appears on a Broadcast track. Enter the level time at which you want to preview the signal. This sends no gameplay event. Hiding the sheet ends the temporary preview. |

Drag the local ruler or the playhead on the music Timeline to scrub. The Timeline shades the active clip. On desktop, scroll over the ruler or rows to zoom around the pointer and drag with the middle mouse button to pan. You can zoom out to 16 clip lengths. The hatched region beyond **Duration** is read-only. Drag the divider to give the names and values more room.

## Properties and keys

**+ Add Property** lists the [properties](properties.md) available on this target that aren't already in the clip. It inserts the property's first key at local time zero and takes the playhead there. A vector has one row and one key for all its components. A clip can hold up to 256 property rows. Key times are rounded to six decimal places.

| Sheet control | What it does |
|---|---|
| Select All Keyframes | Selects every key in this clip. With the sheet focused, **Ctrl+A** does the same. |
| Pose | Each diamond represents all the keys that share that time. Click one to select the entire group. A property without a key at that time stays out of the selection. |
| Property name | Selects the row. The value beside it shows the property at the playhead. Click a key to select its row and that key. |
| Diamond-plus | Sets a key at the playhead for this row (**K**). The button on **Pose** sets a key for every listed property (**Shift+K**). A filled diamond indicates an existing key. |
| Empty space | A single click clears the selection. Double-click one spot in a property row to insert a key there. |
| Trash can on a row | Removes the property and all its keys. The clip still takes up time even when empty. Remove the node in Animation to remove that time. |

Ctrl-click or Shift-click to toggle individual keys. Drag a box around a group to select it. Dragging selected keys moves them together. Within six screen units of a key in another row, a gold outline on **Pose** marks the time the keys will share when you release the mouse. Hold **Alt** to ignore snapping. Two keys on the same property cannot share a time.

### With no keys selected

| Field | What it changes |
|---|---|
| Duration | Length of the clip in seconds. It must be positive. By default the keys stay at their original times, so you can't shorten the clip past its last key. |
| Scale Keys | Turn this on before editing Duration to move all keys proportionally. A key halfway through the clip stays halfway through it. |
| Fit to Last Key | Ends the clip at its last key. Available when that key is after zero and the duration would change. |

### With keys selected

| Field | What it changes |
|---|---|
| Key Time | Time in seconds within the clip. Shown for one selected key. |
| Value | Value at this key. Shown for one selected key. Select the **Value** label to copy a whole vector or color, or an axis label to copy just one component. |
| Outgoing | Interpolation from this key to the next key on the same row. Choose a built-in [ease or a curve](curves.md). New continuous keys use **In Out Sine**. **Hold** keeps the current value until the next key. Boolean keys always hold. |
| Delete Selected Keys | The trash can at the bottom removes the selected keys and keeps their property rows. **Delete** and **Backspace** do the same. |

With several keys selected you see their count. Changing **Outgoing** applies to all selected continuous keys. A final key has no following segment to shape. Its value holds through the rest of the clip. Before the first key, the row leaves the property alone. The track's [end behavior](animation.md#tracks) determines what happens when the track finishes.

Rotation uses the Euler angles you enter, including extra turns. Going from 350° to 370° turns forward 20°. Going from 350° to 10° turns back 340°.

### Context menus and clipboard

| Where you right-click | Commands |
|---|---|
| Property name | **Set Key** uses the playhead. **Copy All Keys** copies the entire row. **Change Property** moves it to an unused property that accepts every key, preserving timing and interpolation. **Remove Property** deletes the row and its keys. |
| Key | **Copy Selected Keys** and **Cut Selected Keys** use the selection. **Delete Selected Keys** removes it. |
| Empty time in a row | **Set Key** uses that time. On the Pose row, **Set Pose** keys all listed properties. |
| Paste destination | **Paste Selected Keys** places the earliest copied key at the chosen time and preserves the gaps between keys. On a property name the destination time is the playhead. |

With the sheet focused, use **Ctrl+C**, **Ctrl+X** and **Ctrl+V**. Pasting at the playhead starts with the selected destination property. Several copied rows fill consecutive rows in sheet order. When no row is selected or the selection spans several rows, **Ctrl+V** uses the original property paths. To choose a starting row explicitly, right-click its name or an empty spot on it. If a value is incompatible, out of range, outside the clip or overlaps another key on its row, the entire paste is refused.

**Outside clip** means the playhead is outside this clip. Bring it back into the clip before setting a key. **Overridden** means the value on this row differs from the final Preview. Another track or branch may be writing to the property, or a track set to Restore may have ended.

## Record edits

**Record** pauses playback, turns on Preview and moves to the clip if necessary. While it's on, editing an eligible field in the Inspector or Level Settings writes a key at the current time. You can also use the viewport gizmo. If the property wasn't listed and you're partway through the clip, the editor stores its starting value at zero as well. Another edit at the same time changes the existing key.

| Indicator beside a field | What happens when you click it |
|---|---|
| List with a plus | Adds this property to the clip and keys it. |
| Diamond with a plus | Inserts the property's current sampled value at the playhead. |
| Filled diamond | Selects the key already at the playhead. |

Outside Record, a diamond only indicates that a property is animated. Fields that can't be recorded still edit the base value. Each completed edit can be undone separately.

Turning off Preview, moving outside the clip, hiding the sheet, changing targets or clips, starting playback or entering Playtest turns off Record. Returning to the clip leaves it off.

## Move the camera independently

These controls appear for a **Keyframe Camera**. The camera inherits its parent's Transform. **Scale** affects its children. **Field Of View** changes how much of the scene fits in the picture.

| Control | What it does |
|---|---|
| Capture View | Copies the editor viewport's position and rotation into camera keys at the playhead. Preserves scale. |
| FOV | Includes the viewport's field of view in **Capture View**. |
| Path | Displays the sampled camera path in the viewport. Click a square to visit that position key. Drag the square parallel to the screen to adjust its position. Press **Esc** during a drag to cancel. |

Check the result in **Camera Preview**. If another camera covers the shot, check the two cameras' [depth and visibility](cameras.md).

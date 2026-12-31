# Keyframe Animations

With an ordinary Position node, you specify where the object should be by the time the animation finishes. What if you also want to specify its position at several points along the way?

A **keyframe** (or **key**) stores a property's value at a particular time. A single property can have several keys. The editor calculates the values between adjacent keys according to the **Outgoing** setting of the earlier key.

A **Keyframe** node contains a **clip**. Each property you add to the clip occupies one row in the **Keyframes** window. All rows in the clip share the same duration, but there's no need to add a key to every row at the same time.

Choose **Add Node → Keyframe** in [Animation](animation.md) to open a new, empty one-second clip. To return to it, double-click the node or choose **Edit Keyframes**. On desktop, **Window → Keyframes** also opens the window.

Objects, materials and the scene can all have keyframes. The **Follow Camera** is an exception. It uses individual property nodes. To key a camera's Transform, use a [Keyframe Camera](cameras.md).

<!-- Screenshot
ID: keyframes-window
Subject: Keyframes window with a Keyframe Camera selected
Show: Position, Rotation and Field of View with keys at different times and at least one time shared by two properties. Select one key to show its settings.
Annotations: A — Clip picker, B — Local time, C — Pose, D — Property rows, E — Selected key
-->

## Clip and playback

The time displayed in **Local** can be quite different from the time displayed in the Timeline.

- The Timeline measures seconds from the start of the level.
- The Keyframes window measures seconds from the start of the selected clip.

For example, if a clip starts 12 seconds into the level, a key at 1.25 seconds in the clip plays at 13.25 seconds in the level. If we want to play this animation a second later, we can simply increase the node's **Delay** by 1 second. All the key times stay the same.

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

> **Broadcast at** lets you inspect a Broadcast track's clip while editing. You still need a Playtest to check whether the broadcast is sent at the right time.

### Navigate the clip

Drag either the local ruler or the Timeline playhead to scrub. The shaded part of the Timeline indicates how much time the selected clip occupies.

On desktop, use the scroll wheel over the ruler or property rows to zoom in and out about the pointer. Middle-drag to pan. Drag the divider to adjust the width of the property names and values.

You can zoom out to see up to 16 times the length of the clip. The hatched region beyond **Duration** is read-only.

## Properties and keys

**+ Add Property** lists the [properties](properties.md) available on the selected object, material or scene. Properties already in the clip are omitted. Adding a property inserts its first key at local time zero and moves the playhead there.

> A vector occupies one row. Each key stores all of its components. A clip can have up to 256 property rows. Key times are rounded to six decimal places.

| Sheet control | What it does |
|---|---|
| Select All Keyframes | Selects every key in this clip. With the sheet focused, **Ctrl+A** does the same. |
| Pose | Each diamond represents all the keys that share that time. Click one to select the entire group. A property without a key at that time stays out of the selection. |
| Property name | Selects the row. The value beside it shows the property at the playhead. Click a key to select its row and that key. |
| Diamond-plus | Sets a key at the playhead for this row (**K**). The button on **Pose** sets a key for every listed property (**Shift+K**). A filled diamond indicates an existing key. |
| Empty space | A single click clears the selection. Double-click one spot in a property row to insert a key there. |
| Trash can on a row | Removes the property and all its keys. The clip still takes up time even when empty. Remove the node in Animation to remove that time. |

### Selecting and moving keys

Ctrl-click or Shift-click to toggle individual keys, or drag a box around several keys to select them together. Dragging one of the selected keys moves the whole selection.

When a key comes within six screen units of a key on another row, a gold outline appears on **Pose**. Release the mouse button to give these keys exactly the same time. Hold **Alt** while dragging to ignore snapping. Two keys on the same row can't have the same time.

<!-- Screenshot
ID: keyframes-snap
Subject: Snapping key times
Show: A Position key being dragged toward the time of a Rotation key, with the gold outline on Pose.
-->

The controls at the bottom of the window depend on what you have selected.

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

With several keys selected, the editor displays their count. Changing **Outgoing** changes the interpolation for every selected key that supports it.

> **Outgoing** affects the interval between this key and the next key on the same property. Changing it on the last key has no visible effect until you add a later key.
>
> Before the first key, the clip leaves the property alone. After the last key, the property keeps its last value for the rest of the clip. Once the entire track finishes, its [end behavior](animation.md#end-behavior) takes effect.

Rotation uses the Euler angles you enter, including extra turns. Going from 350° to 370° turns forward 20°. Going from 350° to 10° turns back 340°.

### Context menus and clipboard

| Where you right-click | Commands |
|---|---|
| Property name | **Set Key** uses the playhead. **Copy All Keys** copies the entire row. **Change Property** moves it to an unused property that accepts every key, preserving timing and interpolation. **Remove Property** deletes the row and its keys. |
| Key | **Copy Selected Keys** and **Cut Selected Keys** use the selection. **Delete Selected Keys** removes it. |
| Empty time in a row | **Set Key** uses that time. On the Pose row, **Set Pose** keys all listed properties. |
| Paste destination | **Paste Selected Keys** places the earliest copied key at the chosen time and preserves the gaps between keys. On a property name the destination time is the playhead. |

Use **Ctrl+C**, **Ctrl+X** and **Ctrl+V** while the sheet has focus. Which properties receive the pasted keys?

- If one property is selected, pasting starts on this row. Several copied rows fill consecutive properties in sheet order.
- If no property is selected, or your selection spans several rows, **Ctrl+V** uses the original property paths.
- To specify the first destination row yourself, right-click the property name or an empty spot on the row.

The editor checks every destination. If any value is incompatible or out of range, or a key would fall outside the clip or overlap another key on its row, the whole paste is refused.

## Record edits

Normally, when **Preview** is on, you can't change the value of an animated property in the Inspector. What if you want to position the object yourself and have the editor save this position as a key?

Turn on **Record** in the Keyframes window. The editor pauses playback, turns on Preview and moves the playhead into the clip if necessary. You can now scrub to the time you want and edit the property in the Inspector or Level Settings. For Transform properties you can also drag the gizmo in the Viewport.

If you edit a property that isn't in the clip yet, the editor adds it to the clip. When the playhead is past the beginning of the clip, you also get a key at time zero with the property's starting value. If you edit a property several times at the same time, you keep changing the same key.

<!-- Screenshot
ID: keyframes-record-indicators
Subject: Transform in the Inspector with Record on
Show: Three rows at the same playhead time. Position has a key, Rotation is between keys and Scale is not in the clip yet.
Annotations: A — Existing key, B — Set a key, C — Add the property
-->

| Indicator beside a field | What happens when you click it |
|---|---|
| List with a plus | Adds this property to the clip and keys it. |
| Diamond with a plus | Inserts the property's current sampled value at the playhead. |
| Filled diamond | Selects the key already at the playhead. |

Outside Record, a diamond only indicates that a property is animated. Fields that can't be recorded still edit the base value. Each completed edit can be undone separately.

Turning off Preview, moving outside the clip, hiding the sheet, changing targets or clips, starting playback or entering Playtest turns off Record. Returning to the clip leaves it off.

### Outside clip and Overridden

- **Outside clip** means the playhead is outside the clip. Bring it back into the clip before setting a key.
- **Overridden** means the row's value differs from the final result in Preview. Another track or branch may be changing the same property, or a track set to Restore may have finished.

## Move the camera independently

With a **Keyframe Camera**, you can use the Viewport to compose your shot and record it with **Capture View**. Once you've captured the shot, moving the editor camera has no effect on the key you just created.

| Control | What it does |
|---|---|
| Capture View | Copies the editor viewport's position and rotation into camera keys at the playhead. Preserves scale. |
| FOV | Includes the viewport's field of view in **Capture View**. |
| Path | Displays the sampled camera path in the viewport. Click a square to visit that position key. Drag the square parallel to the screen to adjust its position. Press **Esc** during a drag to cancel. |

The camera inherits its parent's Transform. **Scale** affects the camera's children. To change how much you see through the lens, adjust **Field Of View**.

Check the result in **Camera Preview**. If another camera covers the shot, check the two cameras' [depth and visibility](cameras.md).

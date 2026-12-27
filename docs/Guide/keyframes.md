# Keyframes and cameras

Use a **Keyframe Camera** for a shot you can position independently of the Line. A **Follow Camera** stays with a Line and uses individual property nodes. You can also add keyframe clips to other eligible objects, materials and scene settings.

## Make a four-second camera move

Choose **Create → Keyframe Camera**. In **Animation**, add a **Game Start** track and choose **Add Node → Keyframe**. This creates an empty one-second clip and opens **Keyframes** above the music Timeline. Set **Duration** to `4` and choose **+ Add Property → Camera / Field of View**. A property starts with a key at zero.

| Local time | Field of view | Y rotation |
|---|---:|---:|
| 0 s | 60° | 350° |
| 1.25 s | 54° sampled | 356.25° sampled |
| 2.5 s | 48° | 362.5° sampled |
| 4 s | 48° held | 370° |

1. Click the first field-of-view diamond. In the footer enter `60` and choose **Smooth Step** under **Outgoing**.
2. Double-click the same row near 2.5 seconds. In the footer set **Key Time** to `2.5` and its value to `48`. The first key controls interpolation to this one.
3. Choose **+ Add Property → Transform / Rotation**. Set the first key's Y component to `350` and change **Outgoing** to **Linear**. Seek to `4`, click the diamond beside Rotation and set Y to `370`. Entering `10` instead would rotate back 340°. Euler angles retain extra turns.
4. Scrub through the move in **Camera Preview**. A clip starting at 12 seconds reaches its lens midpoint at 13.25 seconds.

The track controls time relative to Game Start or the latest matching broadcast. Each key time is relative to its own clip. The clock in the main toolbar shows level time. Adding a delay or moving a clip retains all local key times.

### Move the camera independently

To add movement to this shot, choose **+ Add Property → Transform / Position**. Seek to 4 seconds, turn on **Record** and move the camera with the viewport gizmo. Turn Record off and scrub through the result. The camera follows its path even as the Line turns.

For a new shot, frame the view in the editor viewport and click **Capture View** at the start and end. Each capture keys position and rotation together, plus field of view if **FOV** is checked. It preserves scale. Turn **Path** on to see the sampled motion in the viewport. Click a square to jump to its position key or drag it parallel to the screen to adjust that key. Press Esc during a drag to cancel. Use Camera Preview to check the final composition.

The camera inherits its parent transform. Scale affects its hierarchy. Use field of view to zoom. Both camera types support Camera Shake and share the same depth order. If another camera covers the shot, disable it or increase the new camera's depth. Camera Follow trigger actions only target Follow Cameras.

A **Follow Camera** uses individual property nodes for orbit rotation, field of view, follow distance, pivot offset and smooth time. For keyframe clips, choose **Keyframe Camera**. Any clips already saved on a Follow Camera appear as **Unavailable**. Use the trash button to remove them.

### Edit several keys

Double-click a **Keyframe** node or choose **Edit Keyframes**. You can also use **Window → Keyframes**. Dock or float it separately from Timeline. The top picker switches clips on the selected target. The toolbar padlock toggles **Lock**, which keeps the clip visible when you select another object. Select its original target again to record.

| Goal | Control |
|---|---|
| Seek | Drag the local ruler or the shared playhead on the music Timeline. In Touch you can also double-tap the waveform. Timeline shades the active clip. The previous and next buttons visit key times across all rows. |
| Navigate | Scroll the wheel over the ruler or lanes to zoom at the pointer. Middle-drag to pan. Click the toolbar **Frame** icon or press **F** to fit the selection, or the whole clip when no keys are selected. Drag the column divider to resize property names. |
| View the clip end | Zoom out to see up to 16 clip lengths. The hatched region past the end is read-only. Scrubbing there stops at the end. Change **Duration** to make more time editable. |
| Insert | Double-click one empty spot on a lane, or click the diamond-plus beside the property to key the playhead. **K** keys the active property. **Shift+K** or the diamond-plus in the **Pose** row keys all listed properties. |
| Select | Click a property name, a key or a **Pose** diamond. Pose selects every key at that time. Ctrl-click or Shift-click toggles keys. Drag a box to select a group. Click **Select All Keyframes** or press Ctrl+A with the sheet focused to select every key in this clip. A blank click clears the selection. |
| Move | Drag keys together. Within six screen units of another property's key, a gold outline on Pose shows the exact time where the keys will align. Hold **Alt** to bypass snapping. Keys in one property cannot overlap. |
| Adjust | Edit **Key Time** or **Value** below the sheet. Click **Value** to copy or paste a whole vector or color. Click an axis to work on that number. New continuous keys use **In Out Sine**. Multi-select to set **Outgoing** for several keys. **Hold** steps to the next value. |
| Change property | Right-click a property name and choose **Change Property**. The menu offers unused properties that accept every key. Times and easing stay the same. |
| Copy | Right-click a property for **Copy All Keys**. Right-click a key for **Copy Selected Keys** or **Cut Selected Keys**. Use Ctrl+C or Ctrl+X with the sheet focused. |
| Paste | Select a destination property and press Ctrl+V, or right-click a blank spot and choose **Paste Selected Keys**. The earliest key lands at the playhead or clicked time. Several copied rows fill consecutive properties from the destination, in sheet order. With no row selected, Ctrl+V uses the original paths. A type, range, duration or overlap conflict cancels the entire paste. |
| Retime | Click an empty row area to reveal **Duration**. Check **Scale Keys** before editing it to stretch all times proportionally. Otherwise every key stays in place. **Fit to Last Key** trims empty time. Duration must stay positive. |
| Delete | Delete removes selected keys. The row’s trash button removes the property and its keys. The clip remains even when empty. Remove its node in Animation to remove its time from the track. |
| Work inside a loop | Choose a **Pass**. All passes share the same keys. |
| Preview a broadcast | Set **Broadcast at** to a hypothetical level time. Hiding the sheet removes that preview start. No gameplay event is sent. |

### Record edits

**Record** pauses playback, enables Preview and seeks to the clip start if needed. Drag either ruler, then edit an eligible value in the Inspector, Level Settings or the selected material. You can also move, rotate or scale an eligible object with the viewport gizmo. The first edit of an unlisted property after time zero seeds its starting value at zero. Subsequent edits at the same time update one key. Each completed edit can be undone separately.

While recording, click the **list-plus** beside a field to add that property to this clip and key it. The **diamond-plus** inserts the current sampled value on an existing property. A **filled diamond** selects the existing key at this time. Outside recording the marker only indicates animation.

Turning off Preview, leaving the clip, hiding the sheet, switching targets or clips, starting playback or entering playtest disarms Record. Returning to the clip leaves recording off. Only animatable fields participate. Edits to other fields still change the base object.

A channel leaves earlier writers alone before its first key. It holds its last value until another writer takes over. **Restore** releases the track at its end. **Hold** keeps its final contribution. Boolean channels use stepped changes. If a change is hidden, check later tracks and parallel branches that write the same property.

See [easing and curves](curves.md) to shape the motion, or [animation properties](properties.md) to check what you can record.

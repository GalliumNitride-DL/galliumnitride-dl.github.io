# Desktop controls

For the touch workspace, see [Touch controls](touch.md).

> If you are currently editing a field, your keyboard input may be intercepted by that field instead of the editor.

<span id="navigate-and-edit-faster"></span>

## Navigate the Viewport Camera

Internally, the Viewport camera focuses on a point called the **pivot**. The camera always looks at the pivot directly.

| Input | Result |
|---|---|
| **F** or **Edit → Frame Selected** or double-click a name in the Hierarchy | Fits the selection in the Viewport and centers the pivot on it. |
| **Shift+F** | Lock / unlock the selected object in view. If toggled, updates the pivot whenever the object moves or selection changes. |
| **Alt + left-drag** | Orbits the view around the current pivot. |
| Middle-click on a surface | Moves the pivot to the point under the pointer and centers the view on it. |
| Middle-drag | Pans the camera and the pivot. |
| Scroll wheel | Zooms toward the surface under the pointer. Over empty space the camera moves along the view direction. Pivot is updated accordingly. |
| Hold the right mouse button and move the mouse | Looks around in flythrough mode. Pivot is updated accordingly. |

### Flythrough

Holding the right mouse button enters flythrough mode. Use **W**, **A**, **S** and **D** to move around. **Q** moves down and **E** moves up. Hold **Shift** to fly faster. The wheel changes your flying speed. The editor remembers the speed the next time you hold the right mouse button in the same session.

<span id="transform-objects"></span>

## Transform Gizmos

Red is X, green is Y and blue is Z. Drag a handle to change the corresponding Transform.

| Tool | Shortcut | Handles |
|---|---|---|
| Move | **W** | The arrow moves along one axis. The plane moves along two axes and the center moves parallel to the screen. |
| Rotate | **E** | A ring for each of the axes. The center of rotation depends on the Center / Pivot setting. |
| Scale | **R** | An axis changes one scale component. The center scales uniformly. Select a single object to scale it. |

The position and orientation of the gizmo depend on the **Global / Local** setting and the **Center / Pivot** setting.

| Toolbar setting | Meaning |
|---|---|
| Global | Aligns the Move and Rotate handles with the global-coordinate axes. |
| Local | Aligns them with the active object’s local-space axes. |
| Center | Places the gizmo at the center of the selection’s bounds. |
| Pivot | Places it at the active object’s origin (transform position). |

The scale handles are always aligned with the local axes of the active object.

Hold **Ctrl** during a drag to snap to the increment set in [Preferences → General](interface.md#general).

## Preview timing

<!-- Screenshot
ID: timeline-markings
Subject: Timeline
Show: Show the selected Line’s recorded path with Game Start tracks and the waveform.
Annotations: A — Ruler, B — Playhead, C — Tracks, D — Waveform, E — Scrollbar.
-->

The **Timeline** measures seconds from the start of the level. Click or drag on the ruler or waveform to move the playhead. To see a shorter interval in more detail, scroll over it. Dragging the bottom scrollbar changes the part you can see without changing the time.

The lanes over the waveform show the selected target’s **Game Start** tracks. If they don't all fit, hold **Shift** and scroll to see the others. Selecting a Line also shows its [waypoints and teleports](line.md). When you're editing a [Keyframe node](keyframes.md), the shaded interval marks the duration of the clip.

> To see the animated pose as you scrub, turn on **Preview**. To check what the level cameras see, open **Camera Preview**. See [Editor States](controls.md).

## See farther in the viewport

If distant scenery disappears while editing, increase **Preferences → General → Editor Camera Far Clip**. If it disappears only in Camera Preview, check the [level camera’s clipping settings](cameras.md). Moving the editor’s far plane won’t change that camera.

## Adjust a number

| Input | Effect |
|---|---|
| Click the number | Enters a precise value. Press **Enter** to commit or **Tab** to advance to the next field. |
| Drag a numeric label | Changes the value without opening the text input. Hold **Shift** for finer changes or **Alt** for larger ones. |
| Drag a slider | Adjusts a value with a limited range. One drag takes one Undo. On a narrow panel the number can remain available when the slider is hidden. |
| Right-click → Reset Property | Restores a field’s default where available. Use the vector label for all components or an axis label for one component. |

## Compare and copy items

You can expand several entries at once. Clicking a title selects that entry even when the same click closes its details. A container’s chevron controls its children separately. Use **Expand All** and **Collapse All** from a collection’s menu where available.

A field highlight tells you what a copy command will act on. The objects selected in the Hierarchy stay selected. See [Selection and History](selection.md) for field types, reference assignment and Undo.

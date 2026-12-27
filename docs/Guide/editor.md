# Desktop controls

The shortcuts below apply while you’re working in the Viewport. A focused text field, picker or specialized editor can use the same keys for its own commands. For the touch workspace, see [Touch controls](touch.md).

## Navigate and edit faster

The Viewport camera looks toward a point called the **pivot**. Framing an object moves the pivot to that object. Orbiting then lets you see it from the other side. This pivot belongs to the editor camera and is independent of the transform tool’s **Pivot** setting.

| Input | Result |
|---|---|
| **F** or **Edit → Frame Selected** | Fits the selection in the Viewport and centers the orbit pivot on it. Double-clicking a Hierarchy row frames that object. |
| **Shift+F** | Toggles a view lock. The camera follows the moving selection while keeping its offset. |
| **Alt + left-drag** | Orbits the view around the current pivot. |
| Middle-click on a surface | Centers the view on the point under the pointer. |
| Middle-drag | Pans the camera and its pivot together. |
| Scroll wheel | Zooms toward the surface under the pointer. Over empty space the camera moves along the view direction. |
| Hold the right mouse button and move the mouse | Looks around in flythrough mode. Release the button or press **Esc** to return to ordinary editing. |

### Flythrough

While you hold the right mouse button, **W**, **A**, **S** and **D** move forward, left, back and right. **Q** moves down and **E** moves up. Hold **Shift** to fly faster. The wheel changes the flying speed for the session. The on-screen speed is in world units per second.

The tool shortcuts resume when you leave flythrough. **Preferences → General → Camera Smoothing (s)** controls how quickly the view settles after a framing operation.

## Transform objects

A **gizmo** is the set of colored handles on the selection. Red is X, green is Y and blue is Z. Drag a handle to change the corresponding [Transform](transforms.md). Release to commit one edit or press **Esc** during the drag to cancel.

| Tool | Shortcut | Handles |
|---|---|---|
| Move | **W** | An arrow moves along one axis. A plane moves along two axes. The center moves parallel to the screen. |
| Rotate | **E** | A ring rotates around its axis. The center of rotation depends on the Center / Pivot setting. |
| Scale | **R** | An axis changes one scale component. The center scales uniformly. Select a single object to scale it. |

| Toolbar setting | Meaning |
|---|---|
| Global | Aligns the Move and Rotate handles with the scene axes. |
| Local | Aligns them with the active object. Scale always uses local axes. |
| Center | Places the gizmo at the center of the selection’s bounds. |
| Pivot | Places it at the active object’s origin. A door with its origin at the hinge swings from that hinge. |

Changing these settings leaves the stored Inspector coordinates relative to the parent. Hold **Ctrl** during a drag to snap. You can press or release it partway through. [General preferences](interface.md) set the three increments and the handle size.

If the handles are missing, check the active tool, the number of objects selected and whether Preview is driving that transform. A selected waypoint has its own Move handle. Press **Esc** to leave waypoint editing.

## Preview timing

The **Timeline** measures seconds from the start of the level. With a song loaded, the waveform helps you line up changes with the music. The playhead shows the current time. The toolbar percentage compares this time with the length of the song.

| Control or marking | Meaning |
|---|---|
| Ruler or waveform | Click or drag to seek. Scroll to zoom around the time under the pointer. |
| Bottom scrollbar | Drag to move the visible interval without moving the playhead. The thumb represents the visible fraction. |
| Track lanes | Show the selected target’s Game Start tracks over the waveform. **Shift + wheel** scrolls through lanes if they don’t all fit. Broadcast tracks depend on a signal and have no fixed start here. |
| Waypoint and teleport marks | Show the selected Line’s [recorded path](line.md) in time. |
| Shaded clip interval | Shows where the current [Keyframe clip](keyframes.md) falls on the level clock. Keys themselves use local clip time. |
| Play / Pause, Stop, Step | Advance or pause time, return to zero, or move ahead by one level frame. **Space** toggles playback outside Playtest. |
| Speed | Changes how fast you hear the music and see the motion. At **0.5×**, a key at 4 seconds is still at 4 seconds on the ruler. You reach it after 8 seconds of playback from zero. |

Enable **Preview** to see the [animated pose](animation.md) at the playhead. Use **Camera Preview** to check what the player will see. Use **Playtest** to check interactions such as collisions and broadcasts.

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

# Desktop controls

For the touch workspace, see [Touch controls](touch.md).

> If you are currently editing a field, your keyboard input may be intercepted by that field instead of the editor.

## Navigate the Viewport Camera

Internally, the Viewport camera focuses on a point called the **pivot**. The camera always looks at the pivot directly.

| Input | Result |
|---|---|
| **F** or **Edit → Frame Selected** or Double-click in Inspector | Fits the selection in the Viewport and centers the orbit pivot on it/them. |
| **Shift+F** | Lock / unlock the selected object in view. If toggled, updates the pivot whenever the object moves or selection changes. |
| **Alt + left-drag** | Orbits the view around the current pivot. |
| Middle-click on a surface | Move the pivot to the point under the pointer and centers the view on it. |
| Middle-drag | Pans the camera and the pivot. |
| Scroll wheel | Zooms toward the surface under the pointer. Over empty space the camera moves along the view direction. Pivot is updated accordingly. |
| Hold the right mouse button and move the mouse | Looks around in flythrough mode. Pivot is updated accordingly. |

### Flythrough

Holding the right mouse button enters flythrough mode. Use **W**, **A**, **S** and **D** to move around. **Q** moves down and **E** moves up. Hold **Shift** to fly faster. The wheel changes the flying speed for the session (to be confirmed).

## Transform Gizmos

Red is X, green is Y and blue is Z. Drag a handle to change the corresponding Transform.

| Tool | Shortcut | Handles |
|---|---|---|
| Move | **W** | The arrow moves along one axis. The plane moves along two axes and the center moves parallel to the screen. |
| Rotate | **E** | A ring for each of the axes. The center of rotation depends on the Center / Pivot setting. |
| Scale | **R** | An axis changes one scale component. The center scales uniformly. Select a single object to scale it. |

The position and orientation of the gizmo depends on the **Global / Local** setting and the **Center / Pivot** setting.

| Toolbar setting | Meaning |
|---|---|
| Global | Aligns the Move and Rotate handles with the global-coordinate axes. |
| Local | Aligns them with the active object’s local-space axes. |
| Center | Places the gizmo at the center of the selection’s bounds. |
| Pivot | Places it at the active object’s origin (transform position). |

The scale handles are always aligned with the local axes of the active object.

Hold **Ctrl** during a drag to snap to the increment set in [Preferences](interface.md#general).

## Preview timing

[Screenshot of a Timeline with the ruler, waveform, playhead]

The **Timeline** measures seconds from the start of the level. You can scrub to seek to a specific time.

The Timeline window also displays the selected target’s Game Start tracks and the Line’s recorded path in time.

Enable **Preview** to see the [animated pose](animation.md) at the timeline playhead. You can also use **Camera Preview** to check from the perspective of the level camera along with preview features.


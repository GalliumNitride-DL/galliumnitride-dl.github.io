# Desktop controls

Start with the [editor interface](interface.md) for a map of the default layout. For gestures and the landscape workspace, see [Touch controls](touch.md).

## Navigate and edit faster

The Viewport orbits around a point called the pivot. Frame an object to move that pivot to the selection, then orbit to inspect the other side.

| Input over the Viewport | Result |
|---|---|
| **F** or double-click a Hierarchy row | Frame the selection or the clicked object |
| **Shift+F** | Toggle follow view so the editor camera tracks a moving selection |
| **Alt + left-drag** | Orbit around the current pivot |
| Middle-click a surface | Center the view on the point under the cursor |
| Middle-drag | Pan the camera and pivot together |
| Scroll wheel | Zoom toward the surface under the cursor or straight ahead over empty space |
| Hold the right mouse button and move the mouse | Look around in flythrough |
| **W**, **A**, **S**, **D** while flying | Fly forward, left, back and right |
| **Q** or **E** while flying | Fly down or up |
| Hold **Shift** or scroll while flying | Temporarily triple speed or adjust the session’s fly speed |
| Release the right button or press **Esc** | Leave flythrough and restore tool shortcuts |

Under **Preferences → General**, set **Camera Smoothing (s)** to zero for immediate focus and framing.

## Transform objects

Select an object, choose a tool and drag a colored handle. Release to commit one edit or press **Esc** during the drag to cancel it.

| Tool | Shortcut | What to drag |
|---|---|---|
| Move | **W** | An arrow for one axis, a plane for two axes or the center to move parallel to the screen |
| Rotate | **E** | A ring around the desired axis |
| Scale | **R** | An axis or the center for uniform scale. Select one object to scale it. |

Use **Global** for the scene axes or **Local** for the active object's axes. Scaling always uses local axes. **Center** places the tool at the center of the selection’s bounds. **Pivot** places it at the active object's origin. Try rotating a group of doors with **Pivot** at a hinge.

Set move, rotation and scale increments under **Preferences → General**. Hold **Ctrl** during a drag to snap. Increase **Gizmo Size** if a handle is difficult to grab.

## Preview timing

Click or drag across the Timeline to seek. Scroll over a detail to zoom in, then drag the scrollbar to pan. **Shift + wheel** scrolls between visible Game Start tracks if they overflow. Broadcast tracks have no fixed start on the song.

- **Space** plays or pauses the clock outside Playtest. During Playtest it controls the Line.
- **Step** advances one level frame (1/60 second). Use **Stop** to return to the beginning.
- **0.5×**, **1×** and **2×** change the speed and pitch of playback and playtest. A key at level second 4 stays at second 4, even if you hear it after eight seconds at half speed.

Enable **Preview** to see the [animation](animation.md) pose at the playhead. Use **Camera Preview** to see the level cameras. The toolbar **Fog** switch affects the editing view only.

## See farther in the viewport

If distant scenery disappears while editing, increase **Preferences → General → Editor Camera Far Clip**. The distance defaults to 1,000 world units and accepts values from 1 to 100,000. It applies across projects. Camera Preview and Playtest use each [level camera’s own clipping settings](cameras.md).

## Adjust a number

Drag the slider beside a bounded value such as **Field Of View** or **Smoothness**. One drag takes one Undo. In narrow panes, drag the numeric caption or enter the number directly. Hold **Shift** while dragging the caption for finer changes or **Alt** for larger ones. Right-click **Reset Property** where available. Reset the whole vector from its caption or one axis from its label.

## Compare and copy items

You can keep several waypoints, trigger actions, script attachments or animation nodes open at once. Clicking a title selects it even when you close the row. Clicking a field moves the highlight to that field alone. Your Hierarchy selection stays intact. A container’s chevron shows or hides its children separately. Right-click a collection header or open a track menu for **Expand All** and **Collapse All**.

For object copies, field values and reference assignment, see [Selection and History](selection.md).

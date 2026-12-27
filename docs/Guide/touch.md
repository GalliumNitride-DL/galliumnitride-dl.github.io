# Touch controls

The **Touch** workspace uses landscape orientation. The panels are the same ones you’ll find in the desktop editor. They open over the scene, so you can dismiss a panel and keep working on the same selection.

Mobile devices start in this workspace. On desktop, choose **Preferences → Appearance → Workspace → Touch** to try it. Switching back to **Desktop** restores your dock layout.

## Find a panel

| Location | Control | Effect |
|---|---|---|
| Upper left | Main menu | Opens File, Edit, Camera Preview, History, Broadcasts, Preferences and Help. |
| Upper left | Undo | Undoes one change. Open History to navigate more than one step. |
| Upper left | Hierarchy | Opens the object tree on the left. Picking another object here updates an open Inspector. If it’s closed, it stays closed. |
| Upper left | Assets | Opens the asset browser. Selecting an asset shows its Inspector. Materials also have animation tracks. |
| Upper left | Level Settings | Clears the object selection and shows scene settings and scene Animation. |
| Upper right | Transform tool | Shows the current tool. Tap to choose Move, Rotate or Scale. |
| Upper right | Orientation and handle position | Choose Global or Local and Center or Pivot. See [transform tools](editor.md). |
| Upper right | Playtest, Preview and Fog | Start or stop a run, preview the animated pose, or change the visibility of fog in the Viewport. |
| Lower right | **+** | Opens the object creation menu. |
| Beside **+** | Sliders | Opens the Inspector and Animation tabs for the selected object. Selecting another object directly in the Viewport closes these tabs until you reopen them. |
| Bottom center | Waveform | Expands the Timeline. Play / Pause, Stop, Step, playback speed and the time readout appear here. The downward chevron folds it away. |

The left and right panels can stay open together. **×** closes the corresponding panel without clearing the selection.

## Edit by touch

| Control | Gesture |
|---|---|
| Field or section header | Tap to edit or expand. Swipe vertically to scroll the panel, even if your finger starts over a field. |
| Number or slider | Tap the number to type. Drag a numeric caption or slider horizontally to adjust it. |
| Text or search box | Tap to give the field focus and bring up the keyboard. Opening a picker leaves its search field idle. |
| Reference name | Opens the relevant drawer and briefly marks the referenced object or asset. |
| Ring beside a reference | Opens the picker to change the assignment. |
| Reorder handle | Drag the dotted handle on a supported entry to change its order. A waypoint’s order comes from its time. |

Use **Preferences → General → Gizmo Size** to enlarge the handles and their touch targets. **Appearance → UI Scale** changes the interface size. **Pane Opacity** changes how much of the scene shows through the panels. See [Preferences](interface.md) for the ranges.

## Gestures

| Gesture | Result |
|---|---|
| Tap an object or empty space | Selects that object or clears the selection. |
| Hold an object for about half a second and release | Toggles its membership in the selection. |
| Drag a transform handle | Edits the selection along the handle’s axis or plane. |
| Drag elsewhere in the Viewport | Orbits the view. |
| Move two fingers together or pinch | Pans or zooms the view. |
| Swipe the waveform horizontally | Pans along the song without changing the current time. |
| Double-tap the waveform or drag the playhead | Seeks to that time. |
| Pinch the waveform | Zooms the visible time range. |
| Drag empty space in Shader Graph | Pans the graph. |
| Pinch in Shader Graph | Zooms around the midpoint of the fingers and pans as that midpoint moves. |
| Tap the game image in Playtest | Starts, continues or requests a turn. |

### Full-screen editors

Open **Shader Graph** or **Script** from an asset’s Inspector. Open **Keyframes** from its node in Animation. Each editor fills the workspace above the foldable Timeline.

In Keyframes, **View** shows the scene while keeping the clip available. **Record** takes you there automatically. Tap **Keyframes** to return. Closing the editor with **×** finishes the edit and stops recording.

A Line with waypoints follows its recorded path in Preview. Select a waypoint marker to adjust that point. Turn Preview off to change the starting Transform. The recorded positions stay in world space.

Some context menus and keyboard shortcuts require a mouse or keyboard. Use the reference picker on touch devices for assignments you would make by dragging an asset on desktop.

## Android storage

**Save Level As** creates a folder inside the app’s Levels directory. **Open Level** reopens that folder. **Save as Bundle** keeps an editable `.dlfclevel` file in app storage.

For music, asset imports and **Open Bundle**, **Device Files** lets you choose a file from Android. Opening a device bundle creates a local copy. If a copy already exists, the editor gives the new one a numbered name. **Save Level** updates the local copy.

Use [Export Bundle](files.md) to put an updated file somewhere outside the app, especially before uninstalling or clearing app data.

# Touch controls

If you're using the editor on a phone or tablet, you'll see the **Touch** workspace by default. Hold your device horizontally. The Viewport takes up the whole screen and the other windows open over it as you need them.

> You can also try this layout on your computer. Choose **Preferences → Appearance → Workspace → Touch**. Switching back to **Desktop** restores your previous window layout.

## Floating buttons {#find-a-panel}

<!-- Screenshot
ID: touch-workspace
Subject: Touch workspace with a Mesh selected
Show: The floating buttons around the Viewport with both side panels closed and the Timeline folded.
Annotations: A — Main menu and left panels, B — Transform and playback controls, C — Create and Inspector, D — Timeline
-->

Most of the buttons you'd find in the [desktop toolbar](interface.md) are also available here. The playback controls are in the Timeline.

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

### Hierarchy and Inspector

You can keep the Hierarchy open on the left while the Inspector is open on the right. This is useful when you want to inspect several objects in succession. Selecting an object in the Hierarchy updates the Inspector. Selecting one directly in the Viewport closes it to give you room to work on the object.

You can dismiss either window with **×**. The object stays selected.

<!-- Screenshot
ID: touch-hierarchy-inspector
Subject: Hierarchy and Inspector in the Touch workspace
Show: The same object highlighted in the Hierarchy on the left and shown in the Inspector on the right. Keep the Inspector and Animation tab names visible.
-->

## Editing fields {#edit-by-touch}

To scroll through the Inspector, swipe up or down. You can start the swipe on a field, even a slider. Dragging a slider horizontally adjusts its value.

| Control | Gesture |
|---|---|
| Field or section header | Tap to edit or expand. Swipe vertically to scroll the panel, even if your finger starts over a field. |
| Number or slider | Tap the number to type. Drag a numeric caption or slider horizontally to adjust it. |
| Text or search box | Tap to give the field focus and bring up the keyboard. Opening a picker leaves its search field idle. |
| Reference name | Opens the relevant drawer and briefly marks the referenced object or asset. |
| Ring beside a reference | Opens the picker to change the assignment. |
| Reorder handle | Drag the dotted handle on a supported entry to change its order. A waypoint’s order comes from its time. |

> If you have trouble grabbing the handles in the Viewport, increase **Preferences → General → Gizmo Size**. To enlarge the buttons and text as well, adjust **Appearance → UI Scale**. **Pane Opacity** determines how much of the scene you can see through a window. See [Preferences](interface.md).

## Gestures

### Viewport

| Gesture | Result |
|---|---|
| Tap an object or empty space | Selects that object or clears the selection. |
| Hold an object for about half a second and release | Toggles its membership in the selection. |
| Drag a transform handle | Edits the selection along the handle’s axis or plane. |
| Drag elsewhere in the Viewport | Orbits the view. |
| Drag two fingers in the same direction | Pans the view. |
| Pinch or spread two fingers | Zooms the view. |
| Tap the game image in Playtest | Starts the run, continues after a respawn or requests a turn. |

When [Preview](controls.md) is on, a Line with waypoints follows its recorded path. Select a waypoint marker to edit that point. To edit the Line's starting Transform, turn Preview off. Moving the Line leaves the waypoints where they are in world space.

### Timeline

Tap the waveform button at the bottom of the screen to open the Timeline. You can move along the waveform without changing the current playback time.

| Gesture | Result |
|---|---|
| Swipe the waveform horizontally | Scrolls through the song. |
| Double-tap the waveform or drag the playhead | Seeks to that time. |
| Pinch the waveform | Zooms the visible time range. |

### Full-screen editors

Open **Shader Graph** or **Script** from the corresponding asset's Inspector. Open **Keyframes** from a Keyframe node in Animation. Each of these windows fills the screen above the Timeline. You can still expand or collapse the Timeline.

In Shader Graph, drag an empty part of the canvas to pan. Pinch to zoom around the midpoint of your fingers. Moving both fingers at the same time also pans the graph.

In Keyframes, **View** shows the scene while keeping the clip available. **Record** takes you there automatically. Tap **Keyframes** to return. Closing the editor with **×** finishes the edit and stops recording.

> Some context menus and shortcuts require a mouse or keyboard. For instance, to assign a material on a phone, tap the circle beside the Material field and choose the material from the list.

## Android storage

**Save Level As** creates a folder inside the app’s Levels directory. **Open Level** reopens that folder. **Save as Bundle** keeps an editable `.dlfclevel` file in app storage.

For music, imported assets and **Open Bundle**, tap **Device Files** to choose a file outside the app. When you open a bundle this way, the editor copies it into the app. If a copy already exists, the new copy gets a number after its name.

> **Save Level** updates the copy inside the app. To get the edited level back into your device's shared storage, use [Export Bundle](files.md). Remember to export any levels you want to keep before clearing app data or uninstalling the editor.

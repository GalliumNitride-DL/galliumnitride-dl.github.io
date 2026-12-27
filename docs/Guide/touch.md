# Touch controls

Choose **Preferences → Appearance → Workspace → Touch** on desktop to try the landscape workspace. Mobile devices start in this mode. Auto scale fits the usable screen area.

## Edit by touch

- Drag **Preferences → General → Gizmo Size** (75–200%) or **Appearance → Pane Opacity** (50–100%). Enter a whole percentage for precision. Handle size and hit area scale together. Touch adds 20% for finger input.
- Tap a field to edit it. Swipe vertically over a field or section header to scroll without opening it. Drag a numeric caption or slider horizontally to adjust it. Tap a search box when you want the keyboard.
- Tap a reference name to locate it in Assets or Hierarchy. An amber outline briefly marks the item while your selection stays put. Touch opens the drawer for you. Desktop only reveals items in an already visible pane. Use the small ring button on the right to change the reference.

## Find a panel

- The upper left holds the project menu, Undo, Hierarchy, Assets and Level Settings. Use the project menu for files, Camera Preview, History, Broadcasts and Preferences. Switching back to **Desktop** restores your dock layout.
- The upper right holds the transform tool, orientation and pivot choices, Playtest, Preview and Fog. Stop stays in reach during playtest.
- Tap **+** to create an object. Select an object and tap the sliders beside **+** to open Inspector and Animation. Selecting a different object in the viewport closes details. Selecting one in Hierarchy updates an open panel and leaves a closed one closed.
- Selecting an asset opens Inspector. Materials also have Animation. Opening Level Settings clears the selection and opens scene Animation.
- Tap the waveform at the bottom to reveal the timeline, playback, speed and time. Tap the down arrow to tuck it away.
- Open a script or graph from Inspector and a keyframe clip from Animation. These editors fill the screen above the timeline. Use **View** to work in the scene while keeping a clip open. **Record** takes you there automatically. Tap **Keyframes** to return. Closing the editor with **×** finishes the edit and stops recording.

## Gestures

| Gesture | Result |
|---|---|
| Tap in the viewport | Select the object or clear selection on empty space |
| Hold an object for half a second and release | Toggle it in the selection |
| Drag a transform handle | Edit the selection |
| Drag elsewhere in the view | Orbit |
| Move two fingers together or pinch | Pan or zoom the view |
| Swipe the waveform horizontally | Pan the visible range, keeping playback time unchanged |
| Double-tap the waveform or drag the playhead | Seek to that time |
| Pinch the waveform | Zoom the time range |
| Drag empty space in Shader Graph | Pan the graph |
| Pinch in Shader Graph | Pan and zoom around the midpoint between your fingers |
| Tap the game image in playtest | Start, continue or turn |

Each drawer closes independently with **×** and keeps the selection. Some specialized operations and context menus still require a mouse or keyboard.

**Moving a Line during Preview** — With even one waypoint, the path controls the Line's position and heading. Click a waypoint marker and drag its Move handle to edit the path. To edit the Line's starting transform, press Esc to release the waypoint and turn off **Preview**. The waypoints stay in world space.

## Android storage

**Save Level As** creates a project folder in the app’s **Levels** directory. Use **Open** and choose that folder to resume. **Save as Bundle** keeps a single editable `.dlfclevel` file in app storage.

For music, asset imports, or **Open Bundle**, tap **Device Files…** to choose a file from Android. Opening a device bundle creates a local copy. If a copy already exists, the editor gives the new one a numbered name. **Save** updates the local copy. Use **Export Bundle** to choose a destination outside the app, including before uninstalling or clearing app data.

See [saving and sharing](files.md) for the differences between the file commands.

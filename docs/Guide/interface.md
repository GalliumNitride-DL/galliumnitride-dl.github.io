# Editor interface (Desktop)

## Arrange the workspace

You can drag, drop, resize and float the windows to suit your workflow. The Viewport is the one exception. It always stays docked.

**Window → Pane Window** switches a panel between a floating window inside the editor and a docked tab. **Window → Reset Layout** restores the default arrangement.

On a phone or tablet, see [Touch controls](touch.md) for the equivalent drawers and full-screen editors.

<span id="toolbar-a"></span>

## Toolbar

<!-- Screenshot
ID: desktop-toolbar
Subject: Desktop toolbar
Show: Show the entire toolbar with an object selected.
Annotations: A — Move, Rotate, Scale, B — Global / Local, C — Center / Pivot, D — Playtest, E — Play / Pause, F — Stop and Step, G — Playback speed, H — Time and progress, I — Preview, J — Fog.
-->

| Control | Effect |
|---|---|
| **(A) Move, Rotate, Scale** | Changes the [handle](editor.md#transform-gizmos) on the selection in the viewport. Keyboard shortcuts are **W**, **E** and **R**. |
| **(B) Global / Local Switch** | Uses the axes in global coordinates or the active object’s local-space axes for movement and rotation. |
| **(C) Center / Pivot Switch** | Places the handle at the selection’s bounds center or the active object’s origin (transform position). |
| **(D) Playtest** | Enters or exits [Playtest](controls.md). |
| **(E) Play / Pause** | Starts or pauses Timeline playback (Unavailable in Playtest). **Space** is the keyboard shortcut. |
| **(F) Stop, Step** | Stop returns the playhead to the beginning. Step advances it by 1/60 of a second. |
| **(G) Playback speed** | Changes playback speed for preview and Playtest. |
| **(H) Time and progress** | Shows the current time in seconds and progress relative to the music clip. |
| **(I) Preview** | Toggles the preview mode. See [editor modes](controls.md). |
| **(J) Fog** | Shows or hides fog in the Viewport window. The level keeps its [fog settings](settings.md#environment). |

## Windows

Choose a window from the **Window** menu to bring it to the front or reopen its tab. A checkmark means the window is open, even if another tab covers it.

### Animation

The [Animation window](animation.md) shows the animation tracks and nodes of the selected object or material. Deselect everything to work on scene animations.

### Assets

The [Asset Browser](assets.md) lists the assets in your level, including built-in resources. You can also create and import assets here.

### Broadcasts

Look up a [broadcast channel](triggers.md#trace-a-broadcast) to see who sends and receives it. **Activity** shows what happened in the latest Playtest.

### Camera Preview

Shows the combined picture from enabled [level cameras](cameras.md). During a Playtest you can control the Line from this window.

### Hierarchy

The tree view of the objects in your level. Click a name to select the object. Double-click to frame it in the Viewport. **Ctrl+click** and **Shift+click** let you [select several objects](selection.md#select-and-arrange-objects).

### History

Shows the [undo and redo history](selection.md#undo) since you opened the level. You can select an earlier edit to go back to it.

### Inspector

Shows the properties of the [selected objects](objects.md) or [asset](assets.md). See [Selection and History](selection.md) for the controls shared by different Inspectors.

### Keyframes

The [Keyframes window](keyframes.md) lets you edit the properties and keys in one Keyframe node. Its clock measures time from the beginning of that node.

### Level Settings

[Level Settings](settings.md) contains the music, environment, lighting, effects and scripts for the whole level. It also shows the level statistics and checks.

### Script

The [Script window](../Scripting.md) contains the Lua source, properties and diagnostics of the selected script.

### Shader Graph

The [Shader Graph window](../ShaderGraph/Examples.md) lets you edit the nodes and connections of a custom shader or screen filter.

### Timeline

Shows the level time, the music waveform and the selected target’s Game Start tracks. You can [scrub the playhead](editor.md#preview-timing) to check an animation against the music.

### Viewport

The 3D view where you select and manipulate objects. The [Viewport camera](editor.md) is an invisible editor camera. Moving it has no effect on the cameras in your level.

## Preferences

These settings apply to your editor. Someone opening your level will have their own preferences. **Reset to Defaults** resets the page you're on.

### General

| Field | Effect |
|---|---|
| Language | Changes the interface language. |
| Editor Camera Far Clip | Farthest visible distance in the Viewport (the editor camera) in world units. Default 1,000, range 1–100,000. |
| Camera Smoothing (s) | Controls the smoothing applied to editor camera movement such as framing a selection, in seconds. |
| Gizmo Size (%) | Scales the transform handles and their hit areas together. Default 100%, range 75–200%. |
| Move Snap | Movement increment in world units while holding **Ctrl**. Default 0.25, range 0.001–10,000. |
| Rotate Snap (°) | Rotation increment in degrees. Default 15, range 0.01–360. |
| Scale Snap | Increment in local scale. Default 0.1, range 0.001–100. |

The three snap settings are only available in the desktop interface.

### Appearance

| Field | Effect |
|---|---|
| UI Scale | Scales the user interface. |
| Workspace | Switch between the Desktop and [Touch](touch.md) layouts. |
| Color Theme | Changes the editor palette. |
| Pane Opacity (%) | Background opacity of the panels. |

### Asset Browser

| Field | Effect |
|---|---|
| Default View | Opens the browser as a Grid of thumbnails or a List of assets. |
| Thumbnail Size | Sets the thumbnail size of the assets. |

### MCP

| Control | Effect |
|---|---|
| Port | Local port for the [MCP client connection](../MCP/Connection.md). Default is 47119. Stop the server before changing it. |
| Start Server / Stop Server | Opens or closes the local connection. |
| Copy Client Configuration | Copies the active server address in client configuration format. |

See [Connecting an agent](../MCP/Connection.md) for the client settings and how to check the connection.

# Editor interface (Desktop)

## Arrange the workspace

You can drag, drop, resize and float the windows to suit your workflow. Except for the Viewport, which stays docked all the time.

**Window → Pane Window** switches a panel between a floating window inside the editor and a docked tab. **Window → Reset Layout** restores the default arrangement.

On a phone or tablet, see [Touch controls](touch.md) for the equivalent drawers and full-screen editors.

## Toolbar

[Toolbar Screenshot with Move, Rotate, Scale marked A, Global/Local marked B, Center/Pivot marked C, Playtest marked D, Play/Pause marked E, Stop/Step marked F, Playback speed marked G, Time and progress marked H, Preview marked I, Fog marked J]

| Control | Effect |
|---|---|
| **(A) Move, Rotate, Scale** | Changes the [handle](editor.md#transform-gizmos) on the selection in the viewport. Keyboard shortcuts are **W**, **E** and **R**. |
| **(B) Global / Local Switch** | Uses the axes in global coordinates or the active object’s local-space axes for movement and rotation. |
| **(C) Center / Pivot Switch** | Places the handle at the selection’s bounds center or the active object’s origin (transform position). |
| **(D) Playtest** | Enters or exits [Playtest](controls.md). |
| **(E) Play / Pause** | Starts or pauses Timeline playback (Unavailable in Playtest). **Space** is the keyboard shortcut. |
| **(F) Stop, Step** | Stop stops the current playback and rewinds to the beginning. Step advances the playback by 1/60 second. |
| **(G) Playback speed** | Changes playback speed for preview and Playtest. |
| **(H) Time and progress** | Shows the current time in seconds and progress relative to the music clip. |
| **(I) Preview** | Toggles the preview mode. See [editor modes](controls.md). |
| **(J) Fog** | Shows or hides fog in the Viewport window. The level keeps its [fog settings](settings.md#environment). |

## Windows

<!--> Rearrange them in Alphabetical order </!-->

We briefly introduce the windows here. See the linked pages for details.

### Hierarchy

The tree-view of objects in the level. Click a row to select that object. Double-click to frame it in the Viewport.

You can use Ctrl+click or Shift+click to select multiple objects.

### Viewport

The 3D scene view where you select and manipulate objects. The Viewport shows the view from an invisible editor camera, which has nothing to do with the level cameras.

You can navigate the Viewport with the [related controls](editor.md#navigate-the-viewport-camera).

### Inspector

The Inspector shows the properties of the selected object(s) or asset. 

Choose **Window** to bring a window to the front or reopen a closed tab. The checkmark means the window is open, even if another tab covers it.

### Timeline

The Timeline shows the current level simulation time, the music waveform and the Game Start tracks for the selected object (if any). You can scrub the playhead to evaluate the animation at a specific time.

### Camera Preview

Shows the combined image from enabled level cameras. Also serves as the view for controlling the Line during a Playtest.

### Assets

The Asset Browser shows the level’s assets, including built-in resources. See [Asset System](assets.md) for details.

### Animation

The Animation window shows Animation tracks and nodes for the current object, material or scene. See [Animation System](animation.md) for details.

### Keyframes

Keyframe-based animation editor for properties and keys of the current Keyframe animation node. See [Keyframe Animations](keyframes.md).

### Level Settings

Contains the level’s music, environment, lighting, effects and level scripts. See [Level Settings](settings.md).

### History

Maintains the undo-redo stack since the level was opened.

### Broadcasts

Visualization of the level’s broadcast channels, their senders and receivers, and activity during the latest playtest. See [Trace a broadcast](triggers.md#trace-a-broadcast).

### Shader Graph

Graph editor for custom shaders and screen filters. See [Creating Custom Shaders and Screen Filters](../ShaderGraph/Examples.md).

### Script

Simple script editor for Lua source, properties and output diagnostics of the selected script. See [Scripting](../Scripting.md).

## Preferences

These are editor-wide settings that affect the interface.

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
| Workspace | Switch between Desktop and Touch layouts. Use at your own risk. |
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

See [Connect to DLFC](../MCP/Connection.md) for details on connecting your agent to DLFC Level Editor via the MCP protocol.

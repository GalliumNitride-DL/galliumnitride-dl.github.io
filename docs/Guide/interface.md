# Editor interface

The same level can look quite different in the Viewport and in Camera Preview. Moving the editor camera changes your view of the scene. Moving a camera object changes the shot in the level.

![The default editor workspace with the toolbar, Hierarchy, Viewport, Inspector and Timeline labeled A through E.](/media/reference/editor/EditorWorkspaceAnnotated.png)

*The Inspector on the right belongs to the Sun selected in the Hierarchy on the left.*

## Windows

Choose **Window** to bring a window to the front or reopen a closed tab. The checkmark means the window is open, even if another tab covers it.

| Window | Contents |
|---|---|
| Hierarchy (B) | Objects in the level, arranged under their parents. **Search** filters the tree. See [Selection and History](selection.md). |
| Viewport (C) | The editable scene, selection outlines, handles, and guides such as Trigger boundaries. |
| Inspector (D) | Properties of the selected [objects](objects.md) or [asset](assets.md). Fields shared by several selected objects can be edited together. |
| Timeline (E) | Level time, music waveform and timed tracks. See [Preview timing](editor.md#preview-timing). |
| Camera Preview | The combined image from enabled level cameras. **Aspect Ratio** fits a 16:9, 4:3 or 21:9 image inside the window. **Free Aspect** uses the available area. A message appears if there is no enabled camera. |
| Assets | The level’s [assets](assets.md), including built-in resources. |
| Animation | [Tracks and nodes](animation.md) for the current object, material or scene. |
| Keyframes | Properties and keys in the [current clip](keyframes.md). Its ruler measures time within that clip. |
| Level Settings | [Music, environment, lighting, effects, scripts and level checks](settings.md). |
| History | [Undo and redo](selection.md#return-to-an-earlier-edit) across multiple changes. |
| Broadcasts | Named channels, their senders and receivers, and [activity during the latest run](triggers.md#trace-a-broadcast). |
| Shader Graph | The [graph canvas and sidebar](../ShaderGraph/Examples.md) for materials and screen filters. |
| Script | The [Lua source, properties and diagnostics](../Scripting.md) of the selected script. |

## Arrange the workspace

Drag a tab onto a tab strip to group windows. Drop it along an edge to split the area. The preview shows where it will land. Drag the divider to resize the two adjacent areas. Once one reaches its minimum size, the next area can take up the difference.

**Window → Pane Window** switches a panel between a floating window inside the editor and a docked tab. Drag the title to move a floating window and its edges or corners to resize it. The Viewport stays docked. **×** closes a tab without deleting its contents. **Window → Reset Layout** restores the default arrangement.

On a phone or tablet, see [Touch controls](touch.md) for the equivalent drawers and full-screen editors.

## Toolbar (A)

| Control | Effect |
|---|---|
| Move, Rotate, Scale | Changes the [handle](editor.md#transform-objects) on the selection. Shortcuts are **W**, **E** and **R**. |
| Global / Local | Uses the scene axes or the active object’s axes for movement and rotation. |
| Center / Pivot | Places the handle at the selection’s bounds center or the active object’s origin. |
| Playtest | Enters or exits [gameplay](controls.md). The ordinary playback controls are unavailable during the run. |
| Play / Pause | Starts or pauses Timeline playback at the current time. **Space** does the same outside Playtest when a text field isn’t using the key. |
| Stop, Step | Stop returns to zero. Step advances one level frame (1/60 second). |
| Playback speed | **0.5×**, **1×** or **2×** changes playback speed and music pitch for preview and testing. Authored times stay the same. |
| Time and progress | Shows the current time in seconds and progress along the track. |
| Preview | Applies animation and waypoint data at the playhead. See [editor modes](controls.md). |
| Fog | Shows or hides fog in the editing view. The level keeps its [fog settings](settings.md#environment). |

The bottom status bar shows the level name and selection count. An asterisk beside the name indicates unsaved changes.

## Preferences

Preferences belong to your editor. Someone opening your level uses their own preferences. **Reset to Defaults** resets the current settings page. **Close** returns to the workspace.

### General

| Field | Effect |
|---|---|
| Language | Changes the interface language. Object names, file names and identifiers remain as you entered them. |
| Editor Camera Far Clip | Farthest visible distance in the Viewport in world units. Default 1,000, range 1–100,000. Each level camera has its own clip settings. |
| Camera Smoothing (s) | Smooths editor camera movement such as framing a selection. Range 0–0.5 seconds, default 0.18. Zero makes the change immediate. |
| Gizmo Size (%) | Scales the transform handles and their hit areas together. Range 75–200%, default 100%. Touch adds extra room for your finger. |
| Move Snap | Movement increment in world units while holding **Ctrl**. Default 0.25, range 0.001–10,000. |
| Rotate Snap (°) | Rotation increment in degrees. Default 15, range 0.01–360. |
| Scale Snap | Increment in local scale. Default 0.1, range 0.001–100. |

The three snap settings appear in the desktop workspace.

### Appearance

| Field | Effect |
|---|---|
| UI Scale | **Auto** fits the interface to the screen. Fixed choices are 85%, 100%, 115%, 130% and 150%. The available space can limit the effective scale. |
| Workspace | **Desktop** uses docked tabs. **Touch** uses floating controls and drawers. You can try either layout on a desktop. |
| Color Theme | **Slate** or **Neutral Dark** changes the editor palette. |
| Pane Opacity (%) | Background opacity of the panels. Range 50–100%, default 95%. |

### Asset Browser

| Field | Effect |
|---|---|
| Default View | Opens the browser as a **Grid** of thumbnails or a **List** with a row per asset. |
| Thumbnail Size | Sets the thumbnail size to 48, 64, 96 or 128 pixels. The default is 64. |

### MCP

| Control | Effect |
|---|---|
| Port | Local port for an [agent connection](../MCP/Connection.md). Default 47119, range 1024–65535. Stop the server before changing it. |
| Start Server / Stop Server | Opens or closes the local connection. The status shows the endpoint and request count, or the reason startup failed. |
| Copy Client Configuration | Copies the active server address in client configuration format. Available while the server is running. |

Only run the server when you intend to let a local client work with the open level.

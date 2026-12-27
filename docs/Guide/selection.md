# Selection and History

The objects you select determine what appears in the Inspector. Within the Inspector you can select a single field, a vector or an entry in a list. This second selection tells the editor what you want to edit or copy.

## Select and arrange objects

| Control | Effect |
|---|---|
| Click an object in the Viewport | Selects it. Repeated clicks in the same spot cycle through overlapping objects. Click empty space to clear the selection. |
| Ctrl-click / Shift-click | Ctrl toggles an object in the selection. Shift extends a range in the Hierarchy or adds an object in the Viewport. |
| **Edit → Select All** / **Ctrl+A** | Selects the objects in the level when the scene has focus. A text editor or keyframe sheet uses its own selection. |
| **Edit → Deselect All** | Clears the target. Open **Animation** with nothing selected to edit scene tracks. |
| **Search** / **Ctrl+F** | Filters the Hierarchy. Filtering can hide a selected object while its properties remain in the Inspector. Clear the search to rearrange objects. |
| Hierarchy chevron | Shows or hides children. A dimmed name indicates a disabled object. |
| Drag an object’s name | Drop on the highlighted parent to reparent it, on an insertion line to reorder it, or in empty space to make it a root object. See [Transforms](transforms.md). |
| Double-click an object’s name | Frames it in the Viewport. |

Selecting several objects shows their common editable properties. A mixed value means the objects disagree. Editing that field applies your new value across the selection. Changing just **X** leaves each object’s **Y** and **Z** alone.

## Inspector fields

| Field | How to read or change it |
|---|---|
| Label | Click to select a value without toggling it or starting text input. Right-click for available commands. |
| Text or number | Click the value to type. A unit in the caption applies to that field. See [number controls](editor.md#adjust-a-number) for dragging and snapping. |
| Vector | The main label selects the whole vector. An axis label selects just that component. |
| Checkbox | Checked means on. A disabled checkbox can indicate a value controlled by another setting. |
| Dropdown | Choose one of the predefined options. Other fields can appear or disappear with the choice. |
| Color swatch and hex value | Two ways to edit the same color. Click the swatch for the picker or edit the code directly. |
| Reference | Points to an object or asset in this level. The name locates it and the ring opens the picker. |
| Diamond beside a property | Indicates animation. While [recording](keyframes.md#record-edits), the icon can add a property or key, or select an existing key. |
| Curve or gradient | Opens the [curve editor](curves.md) or [particle gradient controls](particles.md). |
| Expandable entry | The title selects and opens or closes the entry. Drag the dotted handle where reordering is allowed. The trash icon removes that entry. |

## Color picker

| Control | Meaning |
|---|---|
| Color square | Left to right sets saturation. Bottom to top sets brightness. The upper right gives the brightest fully saturated color for the current hue. |
| Hue | Selects the underlying hue. If the color looks gray, move right in the square to increase saturation. |
| R, G, B | Red, green and blue channels. Ordinary color values range from 0 to 1. HDR fields can exceed 1. |
| Alpha strip / A | Shown on fields that accept alpha. 0 is transparent and 1 is opaque. The material’s [rendering mode](materials.md) determines how it uses alpha. |
| HEX | Accepts three or six hexadecimal color digits, or eight with alpha last. The leading `#` is optional. An invalid entry reverts to the current color. |
| Exposure (EV) | Appears on HDR colors. Each additional EV doubles the color intensity. The control accepts −16 to 16. Alpha is independent of exposure. The hex code alone cannot represent HDR intensity. |

Click outside the picker or use **×** to finish. While the picker is open, **Ctrl+Z** undoes individual adjustments. After closing it, one Undo returns to the color from before you opened it.

## Assign or locate a reference

A reference points to an object or asset elsewhere in the same level. Changing the Material field on one wall changes which material it uses. Editing the material itself can change every wall using it.

| Control | Effect |
|---|---|
| Name or thumbnail | Briefly marks the referenced item in a visible Hierarchy or Assets window. The touch workspace opens the relevant drawer. |
| Ring button | Opens a picker containing compatible choices. **Search** narrows the results by name, type or parent path. Combine terms with spaces. |
| Result and preview | Select a candidate to inspect it. **Choose** assigns it. **Cancel** or **×** keeps the existing reference. |
| None | Available for optional references. Read the accompanying text. A camera’s **None (first line)** still allows it to follow a Line. |
| Drag from Assets or a Hierarchy icon | Desktop only. Drop when the field shows a cyan outline. Press **Esc** to cancel. Dragging the Hierarchy name rearranges the tree instead. |
| Show in Hierarchy / Show in Assets | Locates the assigned item from a populated field’s context menu. |
| Clear Reference | Removes an optional assignment without deleting its target. |

### Find References

On desktop, right-click an object, asset or populated reference field and choose **Find References**. Search by owner or field. Select a result to inspect its owner or double-click an object to frame it.

Results show direct assignments. To trace a texture to a wall, find the materials using the texture, then check which objects reference those materials. Inferred defaults and names inside Lua source are excluded.

## Reuse a value or object

| Command | Effect |
|---|---|
| **Edit → Cut** / **Ctrl+X** | Copies the selected objects and removes them from the scene. |
| **Edit → Copy Object** / **Ctrl+C** | Copies the Hierarchy selection. With a field or entry focused, use its context menu to see the type that will be copied. |
| **Edit → Paste Object** / **Ctrl+V** | Places a copied object. A field accepts a compatible typed value. Copying a field, node, track, key selection or script attachment replaces the previous copy. |
| **Edit → Duplicate** / **Ctrl+D** | Creates a copy. Move it and duplicate again to repeat the translation. With a group, move all the copies together. Rotation, scaling, an unrelated edit, Undo or a new selection ends this sequence. |
| **Edit → Delete** / **Delete** | Removes the selected objects when the scene has focus. The trash icon on a list entry removes only that entry. |

To copy a vector, use its main label. To copy one number, use its axis label. Typed references keep pointing to the same asset or object. Use the appropriate editor’s commands for [tracks and nodes](animation.md#reuse-an-animation), [keys](keyframes.md) or [scripts](../Scripting.md).

## Return to an earlier edit

**Ctrl+Z** undoes the last change and **Ctrl+Y** redoes it. **Window → History** lists the most recent actions first.

| History control | Meaning |
|---|---|
| Undo / Redo | Moves one edit backward or forward. The counts show how many steps are available in each direction. |
| Action row | Select the last change you want to keep. Select a newer row to reapply changes. Making a new edit at an earlier point discards the redo branch. |
| Initial State | Returns to the start of this history. |
| Saved | Marks the most recently saved position in the history. |

Close a reference picker or importer before using global shortcuts. A [curve picker](curves.md#tangents-and-undo) has its own history while open. Stop Playtest to navigate level history.

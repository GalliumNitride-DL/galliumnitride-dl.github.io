# Selection and History

Suppose you've selected a Mesh and then clicked on its Position field in the Inspector. What does **Ctrl+C** copy? The Mesh or its position?

In this case, it copies the position. The Mesh is still selected in the Hierarchy. Selecting a field tells the editor which part of the Mesh you want to work with.

## Select and arrange objects

Click an object in the Viewport or its name in the Hierarchy to select it. Repeated clicks in the same spot in the Viewport cycle through overlapping objects. Click empty space to deselect them.

| Control | Effect |
|---|---|
| Ctrl+click | Adds an object to the selection or removes it. |
| Shift+click | Selects a range in the Hierarchy or adds an object in the Viewport. |
| Edit → Select All (**Ctrl+A**) | Selects all the objects in the level when the scene has focus. |
| Edit → Deselect All | Clears the selection. The Animation window now shows scene tracks. |
| Search (**Ctrl+F**) | Filters the Hierarchy. A selected object can remain in the Inspector even if the search hides it. |

To rearrange objects, clear the search and drag an object's name in the Hierarchy. Drop it on a highlighted object to make it a child, on the line between objects to reorder them, or in empty space to make it a root object. See [Parents and pivots](transforms.md#build-a-hinged-door).

## Inspector Fields and Selection

<!-- Screenshot
ID: inspector-fields
Subject: Inspector fields
Show: Show an object with a text field, checkbox, vector, number, dropdown and asset reference. Include the field labels.
-->

Most fields have a label and a value. Clicking either selects the field. Clicking the label is particularly useful if you want to select a field without editing it. You can even select a checkbox this way without checking it.

<!-- Screenshot
ID: inspector-animation-indicator
Subject: Animated fields
Show: Compare an animated vector with Preview off and on. Show the diamond to the right of its label and the disabled inputs.
-->

An animated field has a diamond beside its label. With **Preview** on, the Game Start track can take control of the field. See [Record edits](keyframes.md#record-edits) for what the different diamonds mean when recording.

<!-- Screenshot
ID: inspector-component-selection
Subject: Selecting a vector
Show: Show Position with the entire vector selected, then with just X selected. Keep the object and the values the same.
-->

When you select several objects, the Inspector shows the fields they have in common. A mixed value means the objects have different values for that field. Change **X** alone and each object keeps its own **Y** and **Z**.

<span id="inspector-fields"></span>
<span id="reuse-a-value-or-object"></span>

### Copying a field

With a field selected, **Ctrl+C** copies its value to the editor's internal clipboard. The right-click menu tells you which type of value you're copying. **Ctrl+V** pastes it into a field of the same type.

You can't paste a Float into a Vector3 field. You can, however, paste it into the **X** component of that field. Click the **Position** label to copy the whole vector, or the **X** label to copy just that number.

> While you're typing in a number or text field, **Ctrl+C** and **Ctrl+V** use the system clipboard. You can paste text from another application this way.

For entering numbers, dragging labels and using sliders, see [Adjust a number](editor.md#adjust-a-number).

## Color picker

Click the swatch to open the picker. If you already know the color code, you can enter it beside the swatch.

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

<!-- Screenshot
ID: reference-choices
Subject: Reference picker
Show: Show a Material field, the picker button, compatible choices, search and the selected material preview.
-->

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

On desktop, right-click an object, asset or populated reference field and choose **Find References**. The window lists the objects and assets that *directly* reference the selected item. Select a result to inspect it.

For instance, if you're looking for the wall that uses a particular texture, you may only find a material. Use **Find References** on the material to find the wall.

## Object Copy / Paste Commands

With no field selected, **Ctrl+C** copies the objects selected in the Hierarchy.

| Command | Effect |
|---|---|
| **Edit → Cut** / **Ctrl+X** | Copies the selected objects and removes them from the scene. |
| **Edit → Copy Object** / **Ctrl+C** | Copies the Hierarchy selection. |
| **Edit → Paste Object** / **Ctrl+V** | Places a copied object. |
| **Edit → Duplicate** / **Ctrl+D** | Creates a copy. |
| **Edit → Delete** / **Delete** | Removes the selected object(s). |

> Here's a small catch. The commands under **Edit** always act on objects, even when a field is selected. Use the keyboard shortcuts or the field’s own right-click menu for field values.

<span id="return-to-an-earlier-edit"></span>

## Undo

**Ctrl+Z** undoes the last change. **Ctrl+Y** redoes it. **Window → History** lists your edits since you opened the level, most recent first.

<!-- Screenshot
ID: history-cursor
Subject: History window
Show: Show an edit that has been undone, the current position and the Saved marker.
-->

Select the last change you want to keep. **Initial State** takes you back to the beginning of the list. You can still select a newer entry to redo the changes until you make another edit. **Saved** marks the point at which you last saved the level.

The color picker, gradient picker and [curve editor](curves.md) each keep their own undo history while open. You can undo a single adjustment without leaving the picker. Once you close it, all the adjustments you kept count as one edit in the main history.

Close a reference picker or importer before using the main history. Undo and redo are unavailable during Playtest.

# Selection and History

Within the DLFC Level Editor, object and field selection works intertwined. We are working hard to make selection and undo as intuitive as possible.

> Generally, a field selection overtakes an object selection. This means if a field is selected, the keyboard shortcuts, etc will act on the field instead of the object.


## Inspector Fields and Selection

[Figure indicating every single field type in the Inspector]

[Figure indicating animation diamond, and disabled when Preview is on]

In the Inspector, all fields typically have a label and a value. For animated fields, a diamond appears to the right of the label.

Fields animated by a Game Start animation track are disabled while Preview is on.

[Figure indicating selection highlight (e.g. normal vector3 field, animated vector3 field, selected vector3 field, vector3 field with one component selected)]

Clicking on the label or field highlights the field and selects it. With a field selected (and typically not editing), Ctrl+C copies the typed field value to the internal clipboard of the editor. You can use the right-click menu to see the type of value that will be copied.

> If there is no highlighted / selected field, Ctrl+C copies the selected object(s) instead.

> Note:
> - When editing a numeric or string field, copy-paste keyboard shortcuts Ctrl+C and Ctrl+V are handled by the operating system and do not go through the editor.
> - Only fields of the same type can be pasted into each other. For example, you cannot paste a float into a Vector3 field. However, you can paste the float into a single component of a Vector3 field, which is treated as a float.

### Find References

[Screenshot of a reference picker]

On desktop, right-click an object, asset or populated reference field and choose **Find References**. This brings up a reference tracker window showing all objects and assets that *directly* reference the selected item.

## Object Copy / Paste Commands

These take effect when an object instead of a field is selected.

| Command | Effect |
|---|---|
| **Edit → Cut** / **Ctrl+X** | Copies the selected objects and removes them from the scene. |
| **Edit → Copy Object** / **Ctrl+C** | Copies the Hierarchy selection. |
| **Edit → Paste Object** / **Ctrl+V** | Places a copied object. |
| **Edit → Duplicate** / **Ctrl+D** | Creates a copy. |
| **Edit → Delete** / **Delete** | Removes the selected object(s). |

These commands under **Edit** only act on objects and not on fields, even when a field is selected (yeah this sucks, but it's how it is for now).

## Undo

**Ctrl+Z** and **Ctrl+Y** are the undo and redo keyboard shortcuts.

**Window → History** shows the undo stack since the opening of the level (disabled in Playtest). You can batch undo or redo by selecting the entries.

The color picker / gradient picker / curve editor maintain their own undo stacks independently of the main editor undo stack. When you close the picker, its undo stack is cleared and the change to the field is committed as a single action to the main editor undo stack.
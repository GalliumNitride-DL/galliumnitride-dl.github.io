# Selection and History

Selection determines which object appears in the Inspector. A highlighted value inside that Inspector can be copied or edited independently of the object.

## Select and arrange objects

- Click a visible object in the Viewport. Click again in the same spot to cycle through overlapping objects. Click empty space to clear the selection.
- In **Hierarchy**, Ctrl-click to toggle an item or Shift-click to extend a range. Edit a common field in the Inspector to apply it to all selected objects. A mixed field indicates that values differ.
- Press **Ctrl+F** to search the Hierarchy. Clear the search before rearranging objects. Drag the **name** onto another row to make it a child. Drop at an insertion line to reorder siblings.
- Choose **Edit → Deselect All** to edit scene animations. You can select a material in Assets to switch to its own tracks.

## Assign or locate a reference

A reference points to an object or asset elsewhere in the same level. For example, the Material field on a Mesh points to a shared material asset.

| Gesture | Result |
|---|---|
| Click the value | Briefly outline the referenced item in a visible Hierarchy or Assets pane |
| Click the small ring at the right | Open the picker. Search by name, type or parent path. Select a result and choose **Choose**. |
| Drag an asset tile or a Hierarchy **icon** onto the value | A cyan outline marks a compatible destination. Release to assign or press **Esc** to cancel. |
| Right-click a populated field | Choose **Show in Hierarchy** or **Show in Assets**. Use **Clear Reference** if the field accepts an empty value. |

On desktop, right-click an object, asset or populated field and choose **Find References**. Search by owner or field. Click a result to inspect its owner or double-click an object to frame it.

Results show direct links. To trace a texture to a wall, search the texture to find the material, then search the material to find the wall. Inferred defaults and names inside Lua source are excluded.

## Reuse a value or object

**Edit → Copy Object** copies the Hierarchy selection. **Paste Object** accepts an object copy. Copying a field, node, track, key selection or script attachment replaces that copy. To copy an entire vector, use its label. To copy one number, use the axis label. Right-click a node in Animation for **Copy Node**.

Press **Ctrl+D**, move the copy, then press **Ctrl+D** again to repeat the translation. This is useful for evenly spaced posts. Changing selection, rotating, scaling, undoing or making an unrelated edit ends the sequence. For several selected posts, move the group together.

Use the trash button on a shader or script property row to remove it. Shader properties ask for confirmation. Clear script property overrides before removing their definition.

## Return to an earlier edit

Press **Ctrl+Z** to undo and **Ctrl+Y** to redo. Open **Window → History** to jump several edits at once. Newest actions appear at the top. **Saved** marks the most recent saved state. **Initial State** returns to the beginning of this history. Choose the row for the last change you want to keep. Choose a more recent row to reapply changes. A new edit at an earlier point discards the redo branch.

Inside a [color or curve picker](curves.md#tangents-and-undo), Undo steps through individual changes. Close the picker and those changes become one level edit. Close a reference picker or importer before using global shortcuts. Stop Playtest to navigate level history.
